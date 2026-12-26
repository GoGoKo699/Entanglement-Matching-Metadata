#!/usr/bin/env python3
"""Finite tests of noisy permutation flags using the actual four-link states."""
from functools import cache
from itertools import permutations
from math import log, prod

import numpy as np

TOL = 2e-10


def close(a, b):
    np.testing.assert_allclose(a, b, atol=TOL, rtol=0)


def physical_states(group):
    """Flip the Bell phase, replace Bob with I/2 and route his tensor axes."""
    plus = np.array([1, 0, 0, 1]) / np.sqrt(2)
    minus = np.array([1, 0, 0, -1]) / np.sqrt(2)
    pair = (7*np.outer(plus, plus) + np.outer(minus, minus))/8
    pair = (4*pair + np.kron(np.eye(2)/2, np.eye(2)/2))/5
    close(np.linalg.eigvalsh(pair), [.05, .05, .15, .75])
    n = len(group[0])
    state = np.ones((1, 1))
    for _ in range(n):
        state = np.kron(state, pair)
    tensor = state.reshape([2]*(4*n))
    out = []
    for g in group:
        order = list(range(0, 2*n, 2)) + [2*g.index(j)+1 for j in range(n)]
        rho = tensor.transpose(order + [x+2*n for x in order]).reshape(state.shape)
        # Check the direction of the map even on non-involutions.
        for j in range(n):
            axes = [0, n+j] + [i for i in range(2*n) if i not in (0, n+j)]
            view = rho.reshape(tensor.shape).transpose(axes + [i+2*n for i in axes])
            d = 4**(n-1)
            marginal = view.reshape(4, d, 4, d).trace(axis1=1, axis2=3)
            close(marginal, pair if g[0] == j else np.eye(4)/4)
        out.append(rho)
    return np.array(out)


def cycle_type(g, h):
    relative = [g.index(j) for j in h]
    lengths = []
    seen = set()
    for i in range(len(g)):
        if i in seen:
            continue
        k = 0
        while i not in seen:
            seen.add(i)
            i = relative[i]
            k += 1
        lengths.append(k)
    return tuple(sorted(lengths))


def gram_checks(group, states, tau, inverse):
    """Test the cycle kernel, central eigenvalues and one-slot normalization."""
    size, dim, _ = states.shape
    n = len(group[0])
    rows = states.reshape(size, -1)
    raw = dim * (rows @ rows.T)
    weighted = (states @ inverse).reshape(size, -1) @ rows.T
    kinds = [(1,1,1,1), (1,1,2), (2,2), (1,3), (4,)]
    index = np.array([[kinds.index(cycle_type(g, h)) for h in group] for g in group])
    predicted = np.array([prod(1 + 2*.36**k + .64**k for k in lengths)
                          for lengths in kinds])
    close(raw, predicted[index])
    # Equal cycle counts do not suffice with noise (two swaps vs a 3-cycle).
    assert abs(raw[index == 2][0] - raw[index == 3][0]) > 1e-3

    # Project the regular representation of S4 using its character table.
    chars = [[1, 1, 1, 1, 1], [3, 1,-1, 0,-1], [2, 0, 2,-1, 0],
             [3,-1,-1, 0, 1], [1,-1, 1, 1,-1]]
    lambdas = []
    for row in chars:
        d = row[0]
        projector = d*np.array(row)[index]/size
        close(projector @ projector, projector)
        close(np.trace(projector), d*d)
        values = []
        for gram in (raw, weighted):
            projected = gram @ projector / size
            eigenvalue = np.trace(projected)/(d*d)
            close(projected, eigenvalue*projector)
            assert eigenvalue >= -TOL
            values.append(eigenvalue)
        assert values[0]*d <= np.sqrt(np.mean(raw**2)) + TOL
        assert values[1] <= (n+1)*values[0] + TOL
        lambdas.append(values[1])
    fixed = states[[g[0] == 0 for g in group]].mean(axis=0)
    assert np.linalg.eigvalsh(225*tau - fixed)[0] >= -TOL
    delta = fixed - tau
    close(np.trace(delta @ inverse @ delta), (n-1)*lambdas[1])
    return weighted, max(lambdas[1:])


def entropy(state):
    vals = np.linalg.eigvalsh(state)
    assert vals[0] > 0
    return -vals @ np.log2(vals)


def check_flags(group, states, tau, inverse, weighted, ceiling):
    """Include a rare random label and an unused label. The columns sum to one."""
    x = np.arange(1, len(group)+1, dtype=float)
    random = np.vstack([x**2, x[::-1], (1+x % 5)*1e-6, 0*x])
    random /= random.sum(axis=0)
    mate = np.array([g[0] for g in group])
    for name, q in [('none', np.ones((1, len(group)))),
                    ('singleton', np.array([mate == 0, mate != 0], float)),
                    ('bin', np.array([mate < 2, mate >= 2], float)),
                    ('stochastic', random)]:
        close(q.sum(axis=0), 1)
        probs = q.mean(axis=1)
        chi = entropy(tau)
        var = quadratic = 0.
        for row, p in zip(q, probs):
            if p == 0:
                continue
            f = row/p - 1
            rho = np.einsum('i,ijk->jk', row/row.sum(), states)
            delta = rho - tau
            cost = np.trace(delta @ inverse @ delta)
            close(cost, f @ weighted @ f / len(group)**2)
            var += p*np.mean(f**2)
            quadratic += p*cost
            chi -= p*entropy(rho)
        occupied = np.count_nonzero(probs)
        assert var <= occupied - 1 + TOL
        if name == 'stochastic':
            assert 0 < var < occupied - 1 - TOL
        else:
            close(var, occupied - 1)
        assert quadratic <= ceiling*var + TOL
        offset = np.trace(tau @ inverse @ tau) - 1
        assert offset <= 1/len(group[0]) + TOL
        assert -TOL <= chi <= (quadratic + offset)/log(2) + TOL
        print(f'{name:10s}  variance {var:.8f}  weighted cost {quadratic:.8f}  '
              f'Holevo bits {abs(chi):.8f}')


@cache
def tableaux(shape):
    """Count standard tableaux by removing the largest entry at a corner."""
    if not shape:
        return 1
    return sum(tableaux(tuple(t for t in shape[:i]+(a-1,)+shape[i+1:] if t))
               for i, a in enumerate(shape) if i+1 == len(shape) or a > shape[i+1])


def shapes(n, top, rows):
    if n == 0:
        yield ()
    elif rows:
        for a in range((n+rows-1)//rows, min(top, n)+1):
            for rest in shapes(n-a, a, rows-1):
                yield (a,)+rest


def dimension_checks():
    count = 0
    for n in range(5, 41):
        for shape in shapes(n, n, 4):
            a = shape[0]
            if a == n:
                assert tableaux(shape) == 1
            elif a == n-1:
                assert tableaux(shape) == n-1
            else:
                assert 4*a >= n
                assert tableaux(shape) >= (a+2)*(a-1)//2
                count += 1
    # The row restriction matters. The sign representation has dimension one.
    assert tableaux((1,)*8) == 1
    print(f'Checked {count} other shapes of at most four rows for n=5,...,40')


def main():
    group = list(permutations(range(4)))
    states = physical_states(group)
    tau = states.mean(axis=0)
    dim = len(tau)
    trial = (4*tau + np.eye(dim)/dim)/5
    inverse = np.linalg.inv(trial)
    weighted, ceiling = gram_checks(group, states, tau, inverse)
    check_flags(group, states, tau, inverse, weighted, ceiling)
    dimension_checks()
    print('PASS: finite noisy flag and representation checks')


if __name__ == '__main__':
    main()
