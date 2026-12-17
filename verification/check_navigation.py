#!/usr/bin/env python3
"""Check repository-local Markdown link targets and heading/explicit anchors.

No network requests. External HTTP(S), mail and other URI schemes are outside
this check. GitHub Markdown rendering and external link health need separate
review. Link labels need not be unique; duplicate heading anchors are counted.
"""
from collections import defaultdict
import argparse
import html
from pathlib import Path
import re
import tempfile
import unicodedata
from urllib.parse import unquote, urlsplit

FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')
ATX = re.compile(r'^ {0,3}#{1,6}[ \t]+(.*?)\s*#*\s*$')
SETEXT = re.compile(r'^ {0,3}(?:=+|-+)\s*$')
CODE = re.compile(r'(?<!`)(`+)(.*?)(?<!`)\1(?!`)')
REFDEF = re.compile(r'^ {0,3}\[[^\]]+\]:\s*(<[^>]+>|\S+)')
HTML_LINK = re.compile(r'<[^>]+\b(?:href|src)\s*=\s*([\'"])(.*?)\1', re.I)
HTML_ANCHOR = re.compile(r'<(?:[aA]|[hH][1-6])\b[^>]*\b(?:id|name)\s*=\s*([\'"])(.*?)\1')
INLINE_LINK_START = re.compile(r'(?<!\\)\]\(')
LINE_ANCHOR = re.compile(r'^L(\d+)(?:-L(\d+))?$')
SKIP_DIRS = {'.git', 'node_modules', '__pycache__', '.venv', 'venv'}


def visible_lines(raw):
    """Return line-numbered Markdown content outside fenced code/comments."""
    # Preserve line numbers while removing multiline HTML comments.
    raw = re.sub(r'<!--.*?-->', lambda m: '\n' * m.group(0).count('\n'), raw, flags=re.S)
    fence_char, fence_len = None, 0
    for lineno, line in enumerate(raw.splitlines(), 1):
        match = FENCE.match(line)
        if match:
            token, rest = match.groups()
            if fence_char is None:
                fence_char, fence_len = token[0], len(token)
                continue
            if token[0] == fence_char and len(token) >= fence_len and not rest.strip():
                fence_char, fence_len = None, 0
                continue
        if fence_char is None:
            yield lineno, line


def slug(heading):
    """GitHub-style slug for the ordinary heading syntax used in this project."""
    heading = CODE.sub(lambda m: m.group(2), heading)
    heading = re.sub(r'!?(?<!\\)\[([^\]]+)\]\([^)]*\)', r'\1', heading)
    heading = re.sub(r'<[^>]+>', '', heading)
    # Remove emphasis delimiters but preserve literal interior underscores.
    heading = re.sub(r'(?<!\w)(__|_)(.+?)\1(?!\w)', r'\2', heading)
    heading = html.unescape(heading).strip().lower()
    return ''.join('-' if c.isspace() else c for c in heading
                   if c.isspace() or c in '-_' or unicodedata.category(c)[0] in 'LMN')


def anchors(raw):
    used = set()
    next_suffix = defaultdict(lambda: 1)
    previous = None
    for lineno, line in visible_lines(raw):
        for m in HTML_ANCHOR.finditer(line):
            used.add(html.unescape(m.group(2)))
        heading = ATX.match(line)
        heading_text = heading.group(1) if heading else None
        if heading_text is None and previous and previous[0] == lineno-1 and SETEXT.match(line):
            text = previous[1].strip()
            if text and not text.startswith(('#','- ','* ','>','|')) and not SETEXT.match(text):
                heading_text = text
        if heading_text is not None:
            base = slug(heading_text)
            if base:
                chosen = base
                while chosen in used:
                    chosen = f'{base}-{next_suffix[base]}'
                    next_suffix[base] += 1
                used.add(chosen)
        previous = (lineno, line)
    return used


def read_destination(line, start):
    """Read an inline Markdown destination, including balanced parentheses."""
    i = start
    while i < len(line) and line[i].isspace():
        i += 1
    if i < len(line) and line[i] == '<':
        j = line.find('>', i+1)
        return line[i+1:j] if j >= 0 else None
    depth = 0
    begin = i
    while i < len(line):
        c = line[i]
        if c == '\\' and i + 1 < len(line):
            i += 2
            continue
        if c == '(':
            depth += 1
        elif c == ')':
            if depth == 0:
                break
            depth -= 1
        elif c.isspace() and depth == 0:
            break  # Optional quoted title follows the destination.
        i += 1
    if depth != 0:
        return None
    return line[begin:i]


def links(raw):
    for lineno, original in visible_lines(raw):
        line = CODE.sub('', original)  # A code span is not a Markdown link.
        for m in INLINE_LINK_START.finditer(line):
            target = read_destination(line, m.end())
            if target:
                yield lineno, target
        m = REFDEF.match(line)
        if m:
            yield lineno, m.group(1).strip('<>')
        for m in HTML_LINK.finditer(line):
            yield lineno, m.group(2)


def local_destination(target):
    target = html.unescape(re.sub(r'\\([\\()\[\]# ])', r'\1', target))
    if target.startswith('//'):
        return None
    try:
        url = urlsplit(target)
    except ValueError:
        return None  # A malformed external URI is outside the local checker.
    if url.scheme or url.netloc:
        return None
    return unquote(url.path), unquote(url.fragment)


def repository_documents(root):
    paths = [p for p in root.rglob('*') if p.is_file()
             and p.suffix.lower() in {'.md', '.markdown'}
             and not any(part in SKIP_DIRS for part in p.relative_to(root).parts)]
    if (root / 'llms.txt').is_file():
        paths.append(root / 'llms.txt')
    return sorted(set(paths))


def validate(root):
    root = root.resolve()
    documents = repository_documents(root)
    texts = {}
    anchor_cache = {}
    errors = []
    count = 0
    for source in documents:
        raw = source.read_text(encoding='utf-8')
        texts[source] = raw
        for lineno, link in links(raw):
            dest = local_destination(link)
            if dest is None:
                continue
            count += 1
            path, fragment = dest
            target = ((root / path.lstrip('/')) if path.startswith('/') else
                      (source.parent / path if path else source)).resolve()
            location = f'{source.relative_to(root)}:{lineno}'
            if not target.is_relative_to(root):
                errors.append(f'{location}: target escapes repository: {link}')
                continue
            if not target.exists():
                errors.append(f'{location}: missing target: {link}')
                continue
            if not fragment:
                continue
            if target.is_dir():
                target = target / 'README.md'
            if not target.is_file():
                errors.append(f'{location}: no anchor-bearing file: {link}')
                continue
            if target not in texts:
                try:
                    texts[target] = target.read_text(encoding='utf-8')
                except (UnicodeError, OSError):
                    errors.append(f'{location}: cannot inspect anchor in {link}')
                    continue
            line_range = LINE_ANCHOR.match(fragment)
            if line_range:
                start, end = (int(g) if g else None for g in line_range.groups())
                if 1 <= start <= (end or start) <= len(texts[target].splitlines()):
                    continue
            if target not in anchor_cache:
                anchor_cache[target] = anchors(texts[target])
            if fragment not in anchor_cache[target]:
                errors.append(f'{location}: missing anchor: {link}')
    return len(documents), count, errors


def self_test():
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        raw = '''# A title
## Two (parts)
## Two (parts)
### `foo` & Bar
<a id="exact-anchor"></a>
Setext heading
--------------
[space file](some%20file.md#with-spaces)
[nested](with(parens).md "Optional title")
[duplicate](#two-parts-1)
[explicit](#exact-anchor)
[setext](#setext-heading)
[code heading](#foo--bar)
[ref-link]: some%20file.md#with-spaces
`[ignored code](missing.md)`
```` markdown
[ignored fence](no-such-file.md)
```
````
<!-- [ignored comment](none.md) -->
'''
        (root/'README.md').write_text(raw, encoding='utf-8')
        (root/'some file.md').write_text('# With spaces\n', encoding='utf-8')
        (root/'with(parens).md').write_text('# Here\n', encoding='utf-8')
        docs, count, errors = validate(root)
        assert docs == 3 and count == 7 and not errors, (docs, count, errors)
        (root/'README.md').write_text(raw+'\n[bad](#no-heading)\n[bad](gone.md)\n', encoding='utf-8')
        assert len(validate(root)[2]) == 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    self_test()
    docs, count, errors = validate(args.root)
    if not docs:
        raise SystemExit('FAIL: no Markdown documents found')
    for error in errors:
        print(error)
    print(f'Navigation: {docs} documents, {count} repository-local destinations, {len(errors)} errors')
    if errors:
        raise SystemExit(1)
    print('PASS: local paths and anchors (not hosted rendering or external URLs)')


if __name__ == '__main__':
    main()
