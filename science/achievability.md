# Recovering the pairs and the sharp rate laws

## Partial pair identifiers: an explicit construction

Alice and Bob agree in advance to retain the first $`k`$ of Alice's addressed quantum slots. For each batch, Charlie sends the ordered list

```math
(\pi(1),\pi(2),\ldots,\pi(k)).
```

The entries are distinct because the matching is a permutation. There are at most

```math
(n)_k^{\mathrm{fall}}=n(n-1)\cdots(n-k+1)=\frac{n!}{(n-k)!}
```

such lists, including one empty list when $`k=0`$. A fixed enumeration of these injective lists gives an alphabet of that size, no implicit matching information or timing signal. The exact communication cost is $`\log_2 (n)_k^{\mathrm{fall}}`$ in the hard-alphabet convention (or its ceiling for a fixed-length binary message). It is at most $`k\log_2 n`$.

Bob locally selects the listed slots in the stated order and Alice keeps the designated slots. They discard the remaining systems. Conditional on *any* matching consistent with the flag, the retained output is exactly $`|\Phi_d\rangle^{\otimes k}`$ with the same ordering. Averaging over the unspecified part of the matching does not change this pure state. No readout on the retained pairs, helper adaptivity or success conditioning is necessary.

This protocol explicitly establishes, for every allowed $`k`$,

```math
D_n(b)\geq k\log_2 d
\quad \text{if}\quad
\log_2 (n)_k^{\mathrm{fall}}\leq b.
```

For $`B`$ batches its product construction uses alphabet size $`[(n)_k^{\mathrm{fall}}]^B`$ and produces $`|\Phi_{d^{kB}}\rangle`$ exactly. The local operations needed for this part are selections and relabelings (or swaps if fixed output slots are required); the classical identifier can be encoded and decoded by enumeration of partial permutations. The result measures communication information, not a claim that one implementation minimizes classical processing, local gates or wire delays.

For example, with $`n=8`$ and $`k=2`$, Charlie need distinguish only $`8\cdot7=56`$ ordered choices. A six-bit flag suffices. Alice and Bob retain two exact qudit Bell pairs independent of the other six assignments. If $`b\geq\log_2(n!)`$, they may of course recover all $`n`$ links.

## Macroscopic entanglement fraction

Fix $`d\geq2`$ independently of $`n`$. Consider budgets $`b_n\geq0`$ satisfying

```math
\frac{b_n}{n\log_2 n}\longrightarrow\alpha,
\qquad 0\leq\alpha\leq1.
```

**Theorem.** The optimal recoverable entanglement fraction has the exact limit

```math
\boxed{\lim_{n\to\infty}\frac{D_n(b_n)}{n\log_2 d}=\alpha.}
```

For sufficiently large $`n\geq d^2`$, take the auxiliary parameter $`z=n`$ in the [finite converse](converse.md). The cycle product at this integer is

```math
C_n(n)=\binom{2n-1}{n}<4^n.
```

Hence for every $`B`$ and every joint flag budget $`\log_2 K_B\leq Bb_n`$,

```math
F^*\leq \min\left\{1,\frac{d^{B(b_n+2n)/\log_2 n}}{L}\right\}.
```

The resulting entanglement-rate bound is

```math
\frac{D_n(b_n)}{n\log_2 d}
\leq \min\left\{1,\frac{b_n+2n}{n\log_2 n}\right\}.
```

On the other hand, choose $`k=\min\{n,\lfloor b_n/\log_2 n\rfloor\}`$ for $`n\geq2`$, which fits the budget by the partial-identifier construction. The recovered fraction is at least $`k/n`$, tending to $`\alpha`$. The limiting lower and upper bounds match.

There is also a macroscopic **strong converse**. If target dimensions $`L=L_{n,B}`$ satisfy $`\log_2 L_{n,B}\geq\beta nB\log_2 d`$ for fixed $`\beta>\alpha`$, then uniformly in the choice of positive integer $`B`$,

```math
F^*\leq d^{-nB[\beta-b_n/(n\log_2 n)-2/\log_2 n]}.
```

The coefficient in square brackets tends to $`\beta-\alpha>0`$. Requesting any larger fixed entanglement fraction has exponentially small all-trial fidelity, even when the independent batches are decoded jointly. Conversely, all fractions strictly below $`\alpha`$ are achievable exactly for large enough $`n`$ by revealing an explicit portion of the matching. At the boundary this determines the limiting fraction, not every subleading finite-size correction.

## Refinement: a linear number of classical bits

The macroscopic theorem already says that a linear metadata budget recovers a vanishing fraction of the supplied entanglement. One can be substantially more precise. For fixed $`c>0`$ and

```math
b_n=cn+o(n),
```

the leading recoverable number of ebits is

```math
\boxed{D_n(b_n)=(c+o(1))\frac{n\log_2 d}{\log_2 n}.}
```

The explicit partial-identifier protocol gives the lower bound with $`k=\lfloor b_n/\log_2 n\rfloor`$; this is less than $`n`$ eventually. For the upper bound, take the integer

```math
z_n=\left\lfloor\frac{n}{\log_2 n}\right\rfloor.
```

Eventually $`z_n\geq d^2`$ and $`\log_2 z_n=(1+o(1))\log_2 n`$. Since $`z_n`$ is an integer,

```math
\begin{aligned}
\log_2 C_n(z_n)
&=\log_2\binom{n+z_n-1}{z_n-1}\\
&\leq (z_n-1)\log_2\left(\frac{e(n+z_n-1)}{z_n-1}\right)\\
&=O\left(\frac{n\log_2\log_2 n}{\log_2 n}\right)=o(n).
\end{aligned}
```

Here $`e`$ is the base of the natural logarithm. The inequality follows, for example, from the elementary binomial bound $`\binom{N}{j}\leq(eN/j)^j`$. Substitution into the finite converse gives

```math
D_n(b_n)\leq
\frac{\log_2 d}{\log_2 z_n}\left[b_n+\log_2 C_n(z_n)\right]
=(c+o(1))\frac{n\log_2 d}{\log_2 n}.
```

This matches the construction. Moreover, if a target demands $`(c+\delta)nB\log_2 d/\log_2 n`$ ebits for fixed $`\delta>0`$, the same finite fidelity inequality yields, uniformly over $`B\geq1`$,

```math
F^*\leq d^{-(\delta-o(1))nB/\log_2 n}.
```

Thus the linear-budget refinement is a sharp leading law and a corresponding fidelity strong converse, rather than just an order-of-growth upper bound. It requires **fixed positive** $`c`$ and fixed $`d`$; extending the relative-error formula down to $`b_n=o(n)`$, including $`b_n=0`$, would require a different argument. The finite converse and explicit construction remain valid there, without an assertion of exact optimality at every finite budget.

## The established zero-metadata endpoint

Eisert, Felbinger, Papadopoulos, Plenio and Wilkens, [*Classical Information and Distillable Entanglement*, Phys. Rev. Lett. 84, 1611 (2000)](https://doi.org/10.1103/PhysRevLett.84.1611), analyzed the fully lost ordering record and exactly computed the distillable entanglement for even numbers of qubit pairs, including the maximally entangled case. Their result is the zero-flag comparison, not a newly claimed result here.

For context, the corresponding formula for maximally entangled qudit supplies follows directly from Schur–Weyl decomposition. Write Alice's and Bob's local tensor powers as

```math
(\mathbb{C}^d)^{\otimes n}=\bigoplus_\lambda V_\lambda\otimes W_\lambda,
\qquad f_\lambda=\dim V_\lambda,\quad m_\lambda=\dim W_\lambda,
```

where permutations act irreducibly on $`V_\lambda`$ and trivially on the multiplicity space $`W_\lambda`$. The allowed partitions $`\lambda`$ of $`n`$ have at most $`d`$ rows. The fully averaged permutation state is a locally distinguishable direct sum of blocks

```math
\overline{\rho}=\bigoplus_\lambda p_\lambda
\left(\frac{I_{V_{\lambda,A}}}{f_\lambda}\otimes
\frac{I_{V_{\lambda,B}}}{f_\lambda}\otimes\Phi_{m_\lambda}\right),
\qquad p_\lambda=\frac{f_\lambda m_\lambda}{d^n}.
```

Here $`\Phi_{m_\lambda}`$ denotes the normalized maximally entangled projector on the two multiplicity spaces. The formula follows by using conjugate Schur bases for a maximally entangled input, then twirling Bob's representation space: Schur's lemma removes inter-irrep coherences and replaces the entangled irrep factor by a product of maximally mixed factors. The multiplicity entanglement is untouched.

The two endpoints can measure the common local block label, discard the irrep part and retain the maximally entangled multiplicity state. For independent batches, typical block sequences yield asymptotic rate $`\sum_\lambda p_\lambda\log_2 m_\lambda`$. Matching optimality follows from the relative entropy of entanglement: in each locally orthogonal block replace $`\Phi_{m_\lambda}`$ by its dephased product-basis correlation; the resulting separable state has relative entropy distance exactly $`\sum_\lambda p_\lambda\log_2 m_\lambda`$. Applying this bound to products also bounds regularized LOCC distillation. Thus

```math
D_n(0)=\sum_\lambda p_\lambda\log_2 m_\lambda.
```

For $`d=2`$, $`m_\lambda=2j+1`$ in spin-$`j`$ notation, recovering the earlier qubit formula. For fixed $`d`$, the multiplicities have at most polynomial growth by the Weyl dimension formula, giving $`D_n(0)=O(\log n)`$. This formula explains why entanglement need not be *entirely* lost when the matching record is erased. The new resource question does not replace that conclusion: it interpolates between the zero-record case and exact recovery by quantifying what arbitrary bounded-size matching metadata can accomplish.

## Interpretation

At fixed local dimension, a constant number of classical identifier bits per supplied pair cannot yield a constant fraction of usable entanglement when the association is independently scrambled over a growing block of pairs. A linear number of ebits requires the helper to communicate on the scale of $`n\log_2 n`$ bits, with the recovered fraction determined by the leading fraction of that budget. The simple partial-label recovery method attains this law, despite the converse granting the decoder unbounded collective quantum processing and two-way LOCC. The result therefore isolates the association record as a physically meaningful resource rather than blaming the loss on a restricted recovery algorithm.
