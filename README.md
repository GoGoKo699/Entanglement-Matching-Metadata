# Entanglement Matching Metadata

**How many classical bits are needed to turn anonymously matched Bell links into usable shared entanglement?**

A source delivers $`n`$ ideal $`d`$-level Bell pairs, but the two endpoints do not know the correspondence between their local memory slots. A helper knows that matching and has a hard $`b`$-bit message budget. The endpoints may carry out arbitrary collective local operations and classical communication (LOCC); a fresh independent, uniformly random matching is used per batch.

## Main result

With $`D_n(b)`$ the recoverable ebits per batch in the many-batch, vanishing-error limit, for fixed $`d\geq2`$ and $`b/(n\log_2 n)\to\alpha\in[0,1]`$,

```math
\frac{D_n(b)}{n\log_2 d}\longrightarrow\alpha.
```

In particular, when $`b=cn+o(n)`$ for fixed $`c\gt 0`$,

```math
D_n(b)=(c+o(1))\frac{n\log_2 d}{\log_2 n}.
```

This is an information-theoretic limitation, not an assumption that the endpoints must decode individual identifiers. A finite all-trial singlet-overlap converse holds for every stochastic helper encoder, unlimited endpoint LOCC, and joint processing across $`B`$ independently matched batches:

```math
\begin{aligned}
F&\leq\min\left\{1,\frac{[K_B C_n(z)^B]^{\log_z d}}{L}\right\},\\
C_n(z)&=\prod_{j=0}^{n-1}\frac{z+j}{j+1},\quad z\geq d^2.
\end{aligned}
```

Here $`K_B`$ is the maximum flag alphabet size and $`L`$ the output Schmidt dimension. The bound follows from relative-permutation cycle moments and partial-transpose norm monotonicity. Revealing only the mates of selected slots achieves the leading asymptotic rates. The zero-metadata Schur–Weyl endpoint is established prior work, not a novelty claim.

**Scope.** This isolates missing association records, not the total classical communication of a particular network. No timing, side labels, shared ancillary entanglement, persistent matching, or postselection loopholes are allowed. Fixed-dimension asymptotics do not imply that the exact finite-budget function is known.

## Sister result: advice before delayed routing

The [joint finite study](science/delayed-advice.md) with [Delayed-Entanglement-Routing](https://github.com/GoGoKo699/Delayed-Entanglement-Routing) prices a different classical message: one bit of a *future matching request*, delivered before a hub compresses six labeled links. The entire request is revealed later. With one retained qubit, an edge-test bit achieves whole-product squared fidelity approximately 0.711294492; the achieved value is exactly optimal for binary projective late readout and individual endpoint Pauli corrections. The unrestricted upper bound is 0.730589305 (rounded upwards), leaving a finite gap. Without a retained qubit, one-bit fidelity is exactly 5/8. These are single-instance routing results, not hidden-association distillation rates.

## Explore

- [Scientific account](science/README.md): model, theorem, proof, construction and limits.
- [Reproducibility](verification/README.md): deterministic checks and how to run them.
- [Related work](references/RELATED_WORK.md): established endpoints and the new question.
- [Learning route](learning/README.md): textbook bridge and thirty milestones.

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
