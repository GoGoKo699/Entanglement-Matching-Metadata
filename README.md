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

## When only a few noisy pairs can be identified

Take unencoded qubit pairs, independent phase flips at $`1/8`$, unflagged maximally mixed replacements at $`1/5`$ and a fresh uniform matching. Give the helper a **separate** alphabet of $`K`$ messages per batch before any processing, without feedback. The [noisy matching theorem](science/noisy.md) gives optimal yield of order $`(K-1)/n`$ for $`2\le K\le n`$, even with stochastic messages and collective two-way distillation.

With $`\lfloor\sqrt n\rfloor`$ messages, occasional exact addresses attain order $`1/\sqrt n`$. [Anonymous Bell Distillation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation) proves that [balanced bins of one address and no message](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/30cf9121023893fef1c1e2da1fcd3bffef18e7c2/science/addresses.md) both give exponentially small yield. We use that residual bound and control how much any partition of the matching can add.

## When the same pairing persists

Can one bit from each memory slot tell a helper which links are worth labeling? In the [repeated-delivery experiment](science/repeated-links.md), a uniform pairing lasts for several copies of a known pure state per slot. The parties measure the counts of Schmidt symbols within each slot. Alice requests the mates of selected slots by a binary mask. The helper sends back their addresses.

For nonuniform positive Schmidt weights of entropy $H$, take the number of deliveries nearest to $\log_2 n/(2H)$ and a total budget of $n\log_2 n/2$ bits per batch. **Even after paying for the mask**, the gain over the best helper who sends a message before endpoint processing is

```math
\left(\frac{\sqrt{V/(2H)}}{2\sqrt{2\pi}}+o(1)\right)
n\sqrt{\log_2 n}\quad\text{ebits per batch}.
```

Here $V$ is the variance of the Schmidt self-information in bits squared. The pairing is redrawn between batches. The proof handles joint encoders across batches. The feedback comparison covers requests based on measured types. General interactive assistance remains open.

## Sister result: advice before delayed routing

The [joint finite study](science/delayed-advice.md) with [Delayed-Entanglement-Routing](https://github.com/GoGoKo699/Delayed-Entanglement-Routing) prices a different classical message: one bit of a *future matching request*, delivered before a hub compresses six labeled links. The entire request is revealed later. With one retained qubit, an edge-test bit achieves whole-product squared fidelity approximately 0.711294492; the achieved value is exactly optimal for binary projective late readout and individual endpoint Pauli corrections. The unrestricted upper bound is 0.730589305 (rounded upwards), leaving a finite gap. Without a retained qubit, one-bit fidelity is exactly 5/8. These are single-instance routing results, not hidden-association distillation rates.

## Explore

- [Scientific account](science/README.md): model, theorem, proof, construction and limits.
- [Reproducibility](verification/README.md): deterministic checks and how to run them.
- [Related work](references/RELATED_WORK.md): established endpoints and the new question.
- [Learning route](learning/README.md): textbook bridge and thirty milestones.

Run the [finite checks](verification/README.md) from the repository root with NumPy installed. Run `python3 verification/verify_noisy.py` for noisy messages and `python3 verification/verify_repeated.py` for persistent links.

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
