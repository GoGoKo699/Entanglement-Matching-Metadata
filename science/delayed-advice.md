# Sister result: one advice bit before a delayed matching demand

The [Delayed-Entanglement-Routing sister](https://github.com/GoGoKo699/Delayed-Entanglement-Routing) studies a different matching-resource problem. Our joint finite calculation asks how a *coarse early classical message* changes the amount of coherent memory a routing hub needs. The [construction, full proof and unrestricted converses](https://github.com/GoGoKo699/Delayed-Entanglement-Routing/blob/main/science/one-bit-advice.md) belong to that routing account. This note explains the matching-metadata ingredient and its relation to the present project.

## Two different resources

| | Hidden association (this project) | Delayed demand (sister project) |
| --- | --- | --- |
| Physical input | Already formed Alice–Bob Bell pairs, with a uniformly hidden association of addressed slots. | Six labeled hub–user Bell links, one at each of three A-users and three B-users. |
| Helper message | A hard-alphabet classical flag about the realized association, sent before endpoint LOCC. | One bit about a uniformly requested permutation, sent before hub compression. |
| Later information | The helper provides no further matching information. | The entire request is revealed after compression. |
| Quantum restriction | Arbitrary collective endpoint LOCC and local storage. | At most one coherent qubit retained by the hub per branch, unlimited classical records; later hub measurement and one-way broadcast, individual endpoint unitaries. |
| Objective | Distill fixed, usable shared entanglement; all-trial singlet overlap and many-block rates. | Single-instance, all-trial squared fidelity to the whole product of three requested Bell pairs. |

Both models use a matching label and a hard message alphabet, but they do not have the same feasible protocols or objective. In particular, full disclosure is free *after* the memory cut in the delayed model. The partial-transpose strong converse for [hidden association](converse.md) cannot simply be applied to this different communication chronology, quantum input or objective. Nor does a delayed one-qubit score imply a finite distillation rate for hidden association. Neither model permits postselection or supplies extra entangled resources.

## Six requests and one-bit advice partitions

Let the requested permutation $`\pi\in S_3`$ specify that A-user $`i`$ should share a Bell pair with B-user $`\pi(i)`$. Their ideal common target vectors are the same permutation-indexed Bell products as in our [model](model.md), now serving as *targets* rather than a supplied hidden ensemble. For the canonical targets,

```math
G_{\pi,\sigma}=\langle\Psi_\pi|\Psi_\sigma\rangle
=2^{c(\pi^{-1}\sigma)-3},
```

where $`c(\tau)`$ counts cycles, including fixed points. Diagonal entries are one; off-diagonal entries are one quarter for equal permutation parity (relative 3-cycle), and one half for opposite parity (relative transposition). The six labels therefore have a bipartite parity geometry.

As in our hard-budget accounting, one bit has two possible values even if their probabilities are unequal. With two *fixed* conditional protocols, an encoder can assign each request to whichever protocol gives its higher score. Randomized advice cannot increase that optimum. Thus in this task one need only optimize over a partition into two cells, allowing a constant encoder as well. Interchanging the two bit values changes no attainable score, leaving exactly $`2^5=32`$ partitions in total.

Write a cell by its number of even and odd permutations, $`(e,o)`$, and its complement by $`(3-e,3-o)`$. Independent A/B slot relabelings and exchanging the two sets of users preserve the task. The induced action on the six requests is the full automorphism group of the parity bipartite graph: left and right multiplication by $`S_3`$ give 36 actions, inversion doubles that number to 72, and all preserve equality or inequality of parity. With bit exchange the 32 partitions accordingly split into the following six classes.

| Cell and complement (even, odd) | Count | Exact zero-qubit fidelity | Raw one-qubit Gram upper bound | Refined unrestricted one-qubit upper bound |
| --- | ---: | ---: | ---: | ---: |
| (0,0) / (3,3) | 1 | 0.500000 | 0.638072 | 0.638072 |
| (0,1) / (3,2) | 6 | 0.601018 | 0.711897 | 0.710936 |
| (0,2) / (3,1) | 6 | 0.566898 | 0.663644 | 0.663644 |
| (0,3) / (3,0) | 1 | 0.500000 | 0.569036 | 0.569036 |
| (1,1) / (2,2) | 9 | 0.625000 | 0.745813 | 0.730590 |
| (1,2) / (2,1) | 9 | 0.614357 | 0.730761 | 0.709583 |

The displayed upper bounds in the last two columns are rounded upwards. The zero-qubit column is rounded to nearest. [Verification](../verification/README.md) independently constructs the six vectors and enumerates the entire partition space, checking its class counts, zero-qubit scores and unrefined operator bounds.

## The same Gram matrix in two different optimizations

For a cell $`C`$, conditional on an actual deterministic advice flag, the hidden-association state of our original model is the normalized mixture of the already formed pairing states indexed by that cell. Its purity is

```math
\operatorname{Tr}(\rho_C^2)
=\frac{1}{|C|^2}\sum_{\pi,\sigma\in C}|G_{\pi,\sigma}|^2.
```

This is the conditional cycle moment that enters the original [metadata converse](converse.md). In contrast, the delayed zero-qubit task can choose the state to steer conditionally on the flag. Its best conditional average target fidelity is the largest eigenvalue of the cell Gram matrix divided by its size. Consequently the exact all-trial optimum for the partition (with any empty cell omitted) is

```math
F_0(C)=\frac{\lambda_{\max}(G_C)+\lambda_{\max}(G_{C^c})}{6}.
```

The equality uses the overlap bound for all product Bell targets and a conditional state prepared by a Pauli-twirled hub instrument. Each flag branch must count; the uniform request probabilities give the denominator six, not a separate unweighted average of the cells. This spectral objective is not the purity of the hidden-state mixture, although both use the same overlaps.

For example, the binary test “is the mate of A3 equal to B3?” gives an opposite-parity pair and its mixed four-request complement. Their Gram Perron eigenvalues are respectively 3/2 and 9/4, giving exactly 5/8 when no qubit is held. In the hidden-association model, the purities of the two conditional input mixtures for that same partition are respectively 5/8 and 25/64; neither is a certificate for the same delayed objective. The average purity over both flags is 15/32, not 5/8.

## One retained qubit changes the finite task

One bit does not identify one arbitrary mate in a three-slot matching: that mate has three possible values. An edge-test bit instead asks a binary question about a fixed mate. Its affirmative cell leaves two requests; the negative cell leaves four.

The sister construction retains a qubit adapted to the advice cell. In the four-request cell for the test above it uses anticommuting logical Pauli operators $`X_{A_3}X_{B_1}`$ and $`Z_{A_3}Z_{B_2}`$ (acting on the remote-side logical decomposition, with the conjugate operation implemented at the hub). The eventual request selects the readout basis, and individual endpoint Pauli corrections implement the output correction. The two-request conditional fidelity is $`(1+1/\sqrt{2})/2`$ and the four-request conditional fidelity is $`(3+3/\sqrt{2})/8`$. Thus, with every trial counted,

```math
F_{\mathrm{ach}}=\frac{5(1+1/\sqrt{2})}{12}
=0.711294492161\ldots .
```

The sister analysis proves this is exactly optimal over all one-bit encoders, arbitrary early instruments with a one-qubit cap, binary projective late readout (including trivial readout), and endpoint Pauli corrections. The discrete Bell-label overlap geometry forces potentially enhanced opposite-parity overlaps to form a matching, leading to the sharp restricted spectral bound.

For arbitrary late qubit POVMs and arbitrary individual endpoint unitaries, one must not use that restriction as a converse. The raw one-qubit Gram upper bound over all partitions is $`(2+7\sqrt{2}/4)/6=0.745812289\ldots`$. The new frame and mixed-triple estimates eliminate all non-edge-test classes as improvements and tighten the full-model interval to

```math
\frac{5(1+1/\sqrt{2})}{12}\leq F^*
\leq\frac{2+3\sqrt{2}/4+\sqrt{7}/2}{6}.
```

Numerically the upper endpoint is $`0.730589305`$ (rounded upwards). The nine equivalent edge-tests are the only advice partitions that can attain or beat the known construction. The remaining question is joint optimization of the four-request branch under general qubit POVMs and continuous local-unitary targets. Numerical searches have not improved the lower bound; they are not a proof of unrestricted optimality.

In this comparison the classical-metadata insight is not that a bit fully reconstructs a label, nor that it increases the asymptotic distillable entanglement according to our original formula. The bit selects a coherent storage and decoding strategy while a larger request is still unavailable. The same permutation geometry thus controls a genuinely different finite resource tradeoff in a different ordering of information and operations.

[Scientific account](README.md) · [Learning bridge](../learning/BRIDGE.md) · [Reproduction guide](../verification/README.md) · [Sister proof](https://github.com/GoGoKo699/Delayed-Entanglement-Routing/blob/main/science/one-bit-advice.md)
