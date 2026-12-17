#!/usr/bin/env python3
"""Deterministic finite checks of the mathematical identities and bounds.

The large-n section evaluates analytic bounds; it does not simulate large
networks, establish limits numerically, or optimize over all LOCC protocols.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial, floor, lgamma, log, log2, prod

import numpy as np

TOL = 2e-10
SEED = 20261217


def cycles(g):
    remaining = set(range(len(g)))
    count = 0
    while remaining:
        i = min(remaining)
        count += 1
        while i in remaining:
            remaining.remove(i)
            i = g[i]
    return count


def relative(pi, sigma):
    """pi^{-1} sigma, with maps written as tuples of images."""
    inv = [0] * len(pi)
    for i, j in enumerate(pi):
        inv[j] = i
    return tuple(inv[j] for j in sigma)


def rising_moment(n, z):
    """The uniform expectation of z^{number of cycles}, exactly if rational."""
    return prod(z + j for j in range(n)) / factorial(n)


def exact_cycle_checks():
    count = 0
    for n in range(1, 8):
        histogram = Counter(cycles(g) for g in permutations(range(n)))
        assert sum(histogram.values()) == factorial(n)
        for z in [Fraction(1), Fraction(2), Fraction(5, 2), Fraction(4), Fraction(n)]:
            direct = sum(m * z**c for c, m in histogram.items()) / factorial(n)
            assert direct == rising_moment(n, z)
            count += 1
        assert rising_moment(n, Fraction(n)) == comb(2 * n - 1, n)
    print(f"Exact rising-factorial cycle checks: {count}")


def product_group(n, blocks):
    """Embed S_n^blocks as permutations of n*blocks labeled slots."""
    one = list(permutations(range(n)))
    return [tuple(j + b * n for b, g in enumerate(gs) for j in g)
            for gs in product(one, repeat=blocks)]


def choi_columns(perms, d):
    """|Phi_pi> = D^-1/2 sum_x |x>|P_pi x>, one column per pi."""
    slots = len(perms[0])
    D = d**slots
    ind = np.array(list(np.ndindex(*(d,) * slots)))
    columns = np.zeros((D * D, len(perms)))
    for j, g in enumerate(perms):
        permuted = np.ravel_multi_index(ind[:, np.argsort(g)].T, (d,) * slots)
        columns[np.arange(D) * D + permuted, j] = 1 / np.sqrt(D)
    return columns


def check_flag_model(n, d, blocks, likelihood, z, label, prior=None):
    # Each column encodes P(M=m | pi). Probability-zero labels are legal.
    perms = product_group(n, blocks)
    f = factorial(n)**blocks
    assert len(perms) == f
    assert likelihood.shape[1] == f
    assert np.all(likelihood >= 0)
    assert np.allclose(likelihood.sum(axis=0), 1, rtol=0, atol=TOL)
    K = likelihood.shape[0]
    if prior is None:
        prior = np.full(f, 1 / f)
    assert np.all(prior >= 0) and abs(prior.sum()-1) <= TOL
    deficit_factor = f*np.max(prior)
    p = likelihood @ prior
    support = p > 0
    assert support.any()
    posteriors = (likelihood[support] * prior[None, :]) / p[support, None]
    idx = {g: i for i, g in enumerate(perms)}
    G = np.array([[idx[relative(pi, sigma)] for sigma in perms] for pi in perms])
    c = np.array([cycles(g) for g in perms])
    U = float(rising_moment(n, Fraction(z))**blocks)
    assert abs(float(z)**c @ np.full(f, 1 / f) - U) <= TOL * max(1, U)
    assert np.allclose(c[G], c[G].T, rtol=0, atol=0)
    assert z >= d*d
    a = log2(d*d) / log2(z)
    D = d**(n*blocks)
    V = choi_columns(perms, d)
    overlap = V.T @ V
    expected = float(d)**(c[G] - n*blocks)
    assert np.allclose(overlap, expected, rtol=0, atol=TOL)
    norm_av = 0
    info_av = 0
    for pm, r in zip(p[support], posteriors):
        assert abs(r.sum() - 1) <= TOL
        assert np.max(r) <= deficit_factor / (f * pm) + TOL
        q = np.bincount(G.ravel(), weights=(r[:, None] * r[None, :]).ravel(), minlength=f)
        # Independent implementation q(g)=sum_pi r(pi)r(pi g).
        q_direct = np.array([sum(r[i] * r[idx[tuple(pi[j] for j in g)]]
                                  for i, pi in enumerate(perms)) for g in perms])
        assert np.allclose(q, q_direct, rtol=0, atol=TOL)
        assert min(q) >= -TOL and abs(q.sum() - 1) <= TOL
        assert np.max(q) <= deficit_factor / (f * pm) + TOL
        z_moment = q @ (float(z)**c)
        moment = q @ (float(d)**(2*c))
        assert z_moment <= deficit_factor*U / pm + TOL * max(1, deficit_factor*U / pm)
        assert moment <= z_moment**a + TOL * max(1, moment)
        assert moment <= (deficit_factor*U / pm)**a + TOL * max(1, moment)
        rho = (V * r[None, :]) @ V.T
        purity = np.sum(rho*rho)
        assert abs(np.trace(rho) - 1) <= TOL
        assert abs(purity * D * D - moment) <= TOL * max(1, moment)
        # Both local marginals are maximally mixed regardless of posterior.
        rho4 = rho.reshape(D, D, D, D)
        assert np.allclose(np.trace(rho4, axis1=1, axis2=3), np.eye(D)/D, atol=TOL)
        assert np.allclose(np.trace(rho4, axis1=0, axis2=2), np.eye(D)/D, atol=TOL)
        pt = rho4.transpose(0, 3, 2, 1).reshape(D*D, D*D)
        assert abs(np.sum(pt*pt) - purity) <= TOL
        norm = np.sum(np.abs(np.linalg.eigvalsh(pt)))
        assert norm <= np.sqrt(moment) + TOL * max(1, D)
        assert norm <= D + TOL * max(1, D)
        norm_av += pm * norm
        # Entropy check for the optional expected-message-information bound.
        eigen = np.linalg.eigvalsh(rho)
        assert np.min(eigen) >= -TOL
        positive = eigen[eigen > TOL]
        entropy = -np.sum(positive * np.log2(positive))
        half_mutual_information = log2(D) - entropy / 2
        assert half_mutual_information <= 0.5 * log2(moment) + 1e-8
        info_av += pm * half_mutual_information
    bound = min(D, (deficit_factor*U*K)**(a/2))
    assert norm_av <= bound + TOL * max(1, bound)
    entropy_flag = -sum(pm*log2(pm) for pm in p[support])
    assert info_av <= (a/2) * (entropy_flag+log2(deficit_factor*U)) + 1e-8
    print(f"Flag {label:12s} n={n} d={d} B={blocks} K={K:2d} z={z:2d}: "
          f"PT norm {norm_av:.8f} <= {bound:.8f}")


def flag_checks():
    rng = np.random.default_rng(SEED)
    count = 0
    for n, d in [(2, 2), (3, 2), (4, 2), (2, 3)]:
        f = factorial(n)
        # Integer z>=d^2, with z>d^2 to exercise genuine concavity.
        for K, z in [(1, d*d), (2, d*d+3), (5, d*d+3)]:
            likelihood = rng.random((K, f))
            likelihood /= likelihood.sum(axis=0)
            check_flag_model(n, d, 1, likelihood, z, "stochastic")
            count += 1
        if n <= 3:
            # Deterministic full labels and a deliberately empty extra label.
            likelihood = np.vstack([np.eye(f), np.zeros((1, f))])
            check_flag_model(n, d, 1, likelihood, d*d, "full+empty")
            count += 1
    # Two independent uniform blocks with an arbitrary joint stochastic encoder,
    # not merely a product of per-block labels.
    n, d, B = 2, 2, 2
    f = factorial(n)**B
    for label, likelihood in [("joint-random", rng.random((3, f))),
                              ("joint-parity", np.array([[1,0,0,1],[0,1,1,0]], float))]:
        likelihood /= likelihood.sum(axis=0)
        check_flag_model(n, d, B, likelihood, 6, label)
        count += 1
    # Uniform single-block marginals do not imply an independent joint prior.
    correlated_prior = np.array([0.5, 0., 0., 0.5])
    likelihood = rng.random((3, f))
    likelihood /= likelihood.sum(axis=0)
    check_flag_model(n, d, B, likelihood, 6, "correlated", prior=correlated_prior)
    count += 1
    # Check block moments on an independently enumerated larger group as well.
    n, B = 3, 3
    for z in [Fraction(4), Fraction(9, 2)]:
        perms = product_group(n, B)
        direct = sum(z**cycles(g) for g in perms) / len(perms)
        assert direct == rising_moment(n, z)**B
    print(f"Flag/Choi models: {count}; additional exact block-product moments: 2")


def routing_checks():
    cases = 0
    records = 0
    for n in range(1, 8):
        perms = list(permutations(range(n)))
        for k in range(n+1):
            labels = Counter(pi[:k] for pi in perms)
            assert len(labels) == factorial(n) // factorial(n-k)
            assert set(labels.values()) == {factorial(n-k)}
            assert len(labels) <= n**k
            for pi in perms:
                chosen = pi[:k]
                remainder = sorted(set(range(n)) - set(chosen))
                # Bob's known local relabeling maps chosen mates in label order
                # to slots 0,...,k-1, and all others to the suffix.
                inv = {slot: j for j, slot in enumerate(chosen + tuple(remainder))}
                routed = tuple(inv[j] for j in pi)
                assert routed[:k] == tuple(range(k))
                assert sorted(routed[k:]) == list(range(k, n))
                records += 1
            cases += 1
    # Verify the actual state factorization for a nontrivial example.
    n, k, d = 3, 1, 2
    pi = (2, 0, 1)
    label = pi[:k]
    order = label + tuple(sorted(set(range(n)) - set(label)))
    routed = tuple(order.index(j) for j in pi)
    v = choi_columns([routed], d)[:, 0]
    # |Phi_routed> tensor axes: A0,A1,A2,B0,B1,B2. Bring A0,B0 first.
    regroup = v.reshape([d]*(2*n)).transpose(0, 3, 1, 2, 4, 5).reshape(-1)
    suffix = tuple(j-k for j in routed[k:])
    expected = np.kron(choi_columns([(0,)], d)[:,0], choi_columns([suffix], d)[:,0])
    assert np.allclose(regroup, expected, rtol=0, atol=TOL)
    print(f"Falling-factorial label/routing cases: {cases} ({records} permutation/prefix checks); state factorization: 1")


def log_moment(n, z):
    # Log rising factorial, evaluated without enormous factorials.
    return (lgamma(z+n)-lgamma(z)-lgamma(n+1))/log(2)


def log_falling(n, k):
    return (lgamma(n+1)-lgamma(n-k+1))/log(2)


def asymptotic_checks():
    # No simulation at these dimensions. Evaluate the finite analytical bounds
    # for two fixed budget scalings. Print ratios and the strong-converse bound
    # on log_2 fidelity per link instead of underflowing fidelity itself.
    alpha, beta, c_budget = 0.35, 0.70, 1.5
    prev_fraction_gap = prev_linear_gap = float('inf')
    print("Numerical evaluation of analytic bounds (d=2; n up to 10^8):")
    print("n          fraction lower/upper    linear coefficient lower/upper    log2 F/n upper")
    for n in [100, 10**4, 10**6, 10**8]:
        logn = log2(n)
        b = floor(alpha*n*logn)
        k = floor(b/logn)
        assert log_falling(n, k) <= b + 1e-5
        assert log_moment(n, n) < 2*n
        upper = min(1, (b+log_moment(n, n))/(n*logn))
        lower = k/n
        assert lower <= alpha <= upper
        assert upper <= alpha + 2/logn + TOL
        strong = min(0, (b+log_moment(n, n))/(n*logn)-beta)
        # Linear budget: normalize by n/log_2 n to exhibit the coefficient c.
        b_linear = floor(c_budget*n)
        k_linear = floor(b_linear/logn)
        z = n/logn
        assert z >= 4
        assert log_falling(n, k_linear) <= b_linear + 1e-5
        lm = log_moment(n,z)
        # For z>=1 the exact sum is bounded by the integral of log(1+(z-1)/x).
        a = z-1
        integ = ((n+a)*log(n+a)-n*log(n)-a*log(a))/log(2)
        assert lm <= integ + 1e-5
        lower_c = k_linear*logn/n
        upper_c = min(logn, logn*(b_linear+lm)/(n*log2(z)))
        assert lower_c <= c_budget <= upper_c
        assert upper-lower < prev_fraction_gap
        assert upper_c-lower_c < prev_linear_gap
        prev_fraction_gap, prev_linear_gap = upper-lower, upper_c-lower_c
        print(f"{n:9d}  {lower:.6f}/{upper:.6f}         "
              f"{lower_c:.6f}/{upper_c:.6f}                   {strong:.6f}")
    # The zero-flag z=d^2 bound at d=2 grows logarithmically; exact endpoint
    # performance is a different (known) result, not measured by this check.
    for n in [10,100,1000,10000]:
        closed = log2(comb(n+3, 3))
        assert abs(log_moment(n, 4)-closed) <= 1e-8
    print("Zero-flag closed-form moment checks: 4")
    # The known spin weights in the zero-flag endpoint normalize and satisfy
    # the total-spin identity for even as well as odd qubit block sizes.
    for n in range(1,51):
        weights = [(j2, Fraction(2*(j2+1)**2*comb(n,(n-j2)//2),
                                 2**n*(n+j2+2))) for j2 in range(n%2,n+1,2)]
        assert sum(p for j2,p in weights) == 1
        assert sum(p*Fraction(j2*(j2+2),4) for j2,p in weights) == Fraction(3*n,4)
        avg = sum(float(p)*log2(j2+1) for j2,p in weights)
        assert avg <= 0.5*log2(3*n+1) + TOL
    print("Zero-flag qubit spin normalization, moment and Jensen checks: 50")
    print("Subextensive bound evaluation (coefficient normalized by b/log2 n, d=2):")
    for n in [10**6, 10**8]:
        logn = log2(n)
        for label,b in [("near-extensive",floor(n/logn**2)),("polynomial",floor(n**.5))]:
            w = b/logn
            z = w/log2(w)
            assert z >= 4
            k = floor(w)
            lm = log_moment(n,z)
            assert lm <= (z-1)*(1+log(n))/log(2) + 1e-5
            lower = k/w
            upper = min(n,(b+lm)/log2(z))/w
            assert 0 < lower <= 1 <= upper
            print(f"n={n:9d} {label:14s} {lower:.6f}/{upper:.6f}")


def main():
    exact_cycle_checks()
    flag_checks()
    routing_checks()
    asymptotic_checks()
    print("PASS: all deterministic finite identities, inequalities, and bound evaluations")


if __name__ == '__main__':
    main()
