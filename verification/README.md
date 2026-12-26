# Reproduction guide

The analytical arguments in [science](../science/) prove the general statements. These finite checks independently evaluate algebraic identities and inequalities, not the unrestricted optimization over LOCC protocols or the asymptotic limits.

## Run locally

From the repository root, with Python 3.11 or later:

```bash
python -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python verification/verify.py
OPENBLAS_NUM_THREADS=1 python verification/verify_advice.py
OPENBLAS_NUM_THREADS=1 python verification/verify_repeated.py
python verification/check_navigation.py
```

The seeded suite uses NumPy and Python's exact rational arithmetic. The recorded run is [expected.txt](expected.txt); numerical values are printed to finite precision and the assertions use explicit floating-point tolerances. The navigation checker requires only the Python standard library.

## What the checks cover

| Check | Coverage |
|---|---|
| Cycle generating function | Exact enumeration for one through seven slots, at five rational moment parameters; verifies the normalized rising factorial and the binomial identity when the parameter equals the block size. |
| Posterior relative-permutation law | Eighteen finite flag models, with two to four slots per block, local dimension two or three, randomized stochastic tags, full labels and empty flag labels, including a correlated prior with uniform individual-block marginals. Computes collisions using two independent enumerations and checks normalization, domination and the moment inequalities. |
| Matching-state overlap and purity | Builds the actual Choi vectors in the computational basis; checks their cycle-dependent overlaps, both maximally mixed marginals and the exact purity identity for every occupied conditional flag. |
| Partial-transpose norm | Computes real symmetric eigenspectra of the explicit conditional mixtures, then compares each trace norm, the flagged average and the entropy expression with their respective analytical bounds. |
| Multiple independent blocks | Tests genuine joint random and joint parity flags across two independently matched blocks, using the explicit product-group state; separately checks factorization of two exact cycle moments across three blocks. |
| Disclosure and routing | Exhaustive distinct-label counts and relabeling checks for every permutation and prefix size at one through seven slots (46,232 permutation/prefix checks); verifies the actual tensor factorization in one three-link example. |
| Finite-size bound evaluation | Uses logarithms of rising/falling factorials rather than huge simulated quantum states at sizes from 100 to 100 million, and checks both integral and harmonic bounds on the cycle moment. Reports the achievable and converse estimates in the extensive, linear and two subextensive regimes, and a normalized log-fidelity upper bound for an excessive demand. |

For the last row, the extensive budget is the integer part of 0.35 times the leading matching-description scale, and the demanded recoverable fraction is 0.70. The linear budget is the integer part of 1.5 times the block size. The two displayed normalization conventions differ: in the extensive case the values are fractions of the original entanglement, in the linear case they are coefficients of the block size divided by its base-two logarithm (expressed for qubits). These are evaluations of proven finite estimates, not measured optimal rates. Their gaps can stay substantial at very large finite sizes. The known zero-flag qubit spin weights are additionally checked for normalization, the total-spin moment, and the Jensen upper bound for one through fifty slots (both odd and even sizes). These checks are not a rederivation of the known exact zero-metadata distillation formula.

The sister-specific [finite advice check](verify_advice.py) constructs all six three-slot Bell vectors, checks the parity-dependent Gram matrix, enumerates all 32 unordered binary advice partitions and compares exact zero-qubit spectral scores with the raw one-qubit operator-majorization bounds. For a specific edge test, it also calculates the conditional purity of the actual hidden-association input mixtures and their flag average. These checks distinguish two objectives using the same geometry; the refined one-qubit converses and attaining protocols are analytical, not certified by this enumeration. See [the comparison](../science/delayed-advice.md).

The [local navigation check](check_navigation.py) validates repository-relative Markdown destinations, heading and explicit anchors, common relative-path/fragment encodings, and source line-anchor ranges. It skips external URIs and fenced code. Its self-test intentionally checks duplicate headings, encoded spaces, nested parentheses, explicit anchors and missing targets. It is not a substitute for inspecting the final hosted GitHub rendering or external references.

## Repeated-link checks

[The repeated-link script](verify_repeated.py) enumerates three-slot parity and finds 0.84375 bit. It diagonalizes two-, three- and four-slot mixtures to test 36 Shannon bounds. It then sums binomial type probabilities for Schmidt weights 0.8 and 0.2. With the mask charged, the scaled difference of the leading formulas at 262144 deliveries is about 0.135861, near the limiting 0.132803. The 0.01 tolerance checks this illustration only. The [rate proof](../science/repeated-links.md) establishes the limits analytically.

## Noisy permutation messages

Run `OPENBLAS_NUM_THREADS=1 python3 -B verification/verify_noisy.py` with NumPy. The [script](verify_noisy.py) builds all 24 four-link states from physical errors and wire order. It checks both Gram operators on the five character spaces, all 576 cycle overlaps, one-address domination, stochastic posteriors with rare and unused labels, and tableau dimensions through size 40.

In this example a singleton test and a balanced binary bin both have weighted cost 0.45321658. Their Holevo informations differ, about 0.27917 and 0.30916 bits respectively. These are converse diagnostics. They do not measure the attainable rate. Two swaps and a three-cycle with a fixed point have the same number of cycles but different noisy overlaps. This detects the error of using only the ideal cycle count. See [the proof](../science/noisy.md) for the asymptotic bound.
