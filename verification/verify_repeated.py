"""Finite repeated-link checks. Run from the repository root."""
from collections import Counter
from itertools import permutations, product
from math import exp, fsum, lgamma, log, log2, pi, sqrt
import numpy as np


def entropy(weights):
    return -fsum(x * log2(x) for x in weights if x > 0)


def prefix_test():
    # Each selected position has weight 3 and each other position weight 1.
    hist = Counter()
    for images in permutations(range(3)):
        parity = sum(images[i] > images[j] for i in range(3)
                     for j in range(i+1, 3)) % 2
        for mask in product((0, 1), repeat=3):
            selected = tuple(images[i] for i in range(3) if mask[i])
            other = tuple(mask[images.index(i)] for i in range(3))
            hist[mask, other, selected, parity] += 3**sum(mask)

    def marginal(*positions):
        out = Counter()
        for row, weight in hist.items():
            out[tuple(row[j] for j in positions)] += weight
        return entropy(w/sum(out.values()) for w in out.values())

    bits = (marginal(0, 1, 2) + marginal(0, 1, 3)
            - marginal(0, 1) - marginal(0, 1, 2, 3))
    assert abs(bits - 27/32) < 1e-12
    print("three-slot prefix information", round(bits, 8))


def posterior_test():
    # Assemble actual bipartite vectors, without inferring their Gram matrix.
    for n in (2, 3, 4):
        size = 2**n
        vectors = []
        group = list(permutations(range(n)))
        for perm in group:
            v = np.zeros((size, size))
            for i in range(size):
                j = sum(((i >> k) & 1) << perm[k] for k in range(n))
                v[i, j] = 1 / sqrt(size)
            vectors.append(v.ravel())
        matrix = np.array(vectors)
        for power in (0, 1, 3, 10):
            p = np.arange(1, len(group)+1, dtype=float)**power
            p /= p.sum()
            rho = matrix.T @ (p[:, None] * matrix)
            spectrum = np.linalg.eigvalsh(rho)
            assert abs(spectrum.sum()-1) < 1e-11
            if n == 2 and power == 1:
                assert abs((spectrum[-1]-spectrum[-2])**2-1/3) < 1e-12
            for z in (4, 7, 32):
                moment = sum(log2((z+j)/(1+j)) for j in range(n))
                ceiling = (moment + log2(len(group)) - entropy(p))/log2(z)
                assert n - entropy(spectrum)/2 <= ceiling + 1e-11
    print("36 posterior bounds passed")


def mask_test():
    # Evaluate leading expressions. Exact finite rates are unknown.
    p = 0.2
    h = entropy([p, 1-p])
    var = p*(1-p)*log2((1-p)/p)**2
    limit = sqrt(var/(2*h))/(2*sqrt(2*pi))
    for t in (64, 1024, 16384, 262144):
        ell = round(2*t*h)
        rows = []
        for k in range(t+1):
            log_size = lgamma(t+1)-lgamma(k+1)-lgamma(t-k+1)
            mass = exp(log_size + k*log(p) + (t-k)*log(1-p))
            rows.append((min(ell/2, log_size/log(2)), mass))
        assert abs(fsum(m for _, m in rows)-1) < 2e-9
        blind = fsum(c*m for c, m in rows)/2
        remaining = 0.5 - 1/ell  # one bit per slot reserved for the mask
        paid = 0
        for value, mass in sorted(rows, reverse=True):
            take = min(mass, remaining)
            remaining -= take
            paid += take*value
            if remaining == 0:
                break
        gap = (paid-blind)/sqrt(ell)
        print(f"T={t}, scaled mask gain {gap:.6f}")
    print(f"Gaussian prediction {limit:.6f}")
    assert abs(gap-limit) < 0.01


if __name__ == "__main__":
    prefix_test()
    posterior_test()
    mask_test()
