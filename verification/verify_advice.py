#!/usr/bin/env python3
"""Finite geometry checks for the delayed matching-advice sister note.

Checks the canonical six target vectors, advice class enumeration, exact
zero-qubit spectral calculation, raw one-qubit Gram eigenvalue bounds, and
conditional hidden-input purities for one edge test. Does not optimize
arbitrary late measurements or certify the refined analytical converses.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import sqrt
import numpy as np

PERMS = list(permutations(range(3)))
PARITY = [sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3)) % 2
          for p in PERMS]
TOL = 1e-12

def canonical_vectors():
    # Integer indices encode three A-bits and three B-bits.
    vectors = np.zeros((len(PERMS), 64))
    for row, p in enumerate(PERMS):
        for a in range(8):
            b = sum(((a >> i) & 1) << p[i] for i in range(3))
            vectors[row, a + 8*b] = 1/sqrt(8)
    return vectors

def top(m):
    return np.linalg.eigvalsh(m)[-1] if len(m) else 0.0

def classify(cell):
    o = sum(PARITY[i] for i in cell)
    e = len(cell)-o
    return min((e, o), (o, e), (3-e, 3-o), (3-o, 3-e))

def main():
    vectors = canonical_vectors()
    gram = vectors @ vectors.T
    explicit = np.array([[1 if i == j else .5 if PARITY[i] != PARITY[j] else .25
                          for j in range(6)] for i in range(6)])
    assert np.allclose(gram, explicit, atol=TOL, rtol=0)

    count = Counter()
    cases = {}
    # Fix the final request in the complement; each unordered partition occurs once.
    for mask in range(32):
        cell = [i for i in range(5) if (mask >> i) & 1]
        other = [i for i in range(6) if i not in cell]
        kind = classify(cell)
        count[kind] += 1
        g1, g2 = (gram[np.ix_(s, s)] for s in (cell, other))
        score = (top(g1)+top(g2))/6
        upper = (top(np.minimum(1, sqrt(2)*g1))
                 +top(np.minimum(1, sqrt(2)*g2)))/6
        if kind in cases:
            assert np.allclose(cases[kind], (score, upper), atol=TOL, rtol=0)
        cases[kind] = (score, upper)

    assert count == Counter({(0,0):1,(0,1):6,(0,2):6,(0,3):1,(1,1):9,(1,2):9})
    assert abs(max(v[0] for v in cases.values())-5/8) < TOL
    assert abs(max(v[1] for v in cases.values())-(2+7*sqrt(2)/4)/6) < TOL

    # Edge advice: pi(3)=3 (using zero-based indices internally).
    yes = [i for i, p in enumerate(PERMS) if p[2] == 2]
    no = [i for i in range(6) if i not in yes]
    eigenvalues = [top(gram[np.ix_(s, s)]) for s in (yes,no)]
    assert np.allclose(eigenvalues,[3/2,9/4],atol=TOL,rtol=0)
    # Independently form actual hidden input mixtures and compare their purities.
    purities = []
    for s in (yes,no):
        rho = vectors[s].T @ vectors[s]/len(s)
        p1 = np.trace(rho @ rho)
        p2 = np.sum(gram[np.ix_(s,s)]**2)/len(s)**2
        assert abs(p1-p2) < TOL
        purities.append(p1)
    assert np.allclose(purities,[5/8,25/64],atol=TOL,rtol=0)
    average = sum(len(s)*p for s,p in zip((yes,no),purities))/6
    assert abs(average-15/32) < TOL

    print("Parity cell | partitions | exact zero-qubit | raw one-qubit upper")
    for kind in sorted(count):
        score, upper = cases[kind]
        print(f"{kind} | {count[kind]:2d} | {score:.12f} | {upper:.12f}")
    print("Edge-test hidden-association purities:",
          *(str(Fraction(p).limit_denominator()) for p in purities))
    print("Flag-averaged hidden-association purity:", Fraction(average).limit_denominator())
    print("PASS: finite advice geometry (not an unrestricted optimization)")

if __name__ == "__main__":
    main()
