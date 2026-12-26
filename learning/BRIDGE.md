# From tensor permutations to a metadata cost law

Read the [educational anchor](ANCHOR.md) for the underlying concepts and the [model](../science/model.md), [converse](../science/converse.md), and [achievability](../science/achievability.md) for the complete theorem.

## 1. Four perfectly working links, but missing correspondence

Suppose Alice owns four qubits $`A_1,A_2,A_3,A_4`$, and Bob owns four $`B_1,B_2,B_3,B_4`$. The physical Bell links are perfect. A permutation $`\pi`$ specifies which Bob slot is paired with each Alice slot: $`A_i`$ is paired with $`B_{\pi(i)}`$.

If both endpoints know $`\pi`$, they can relabel their slots and consume any chosen link for ordinary quantum communication. With no knowledge of the matching, however, the two endpoints have a mixed state, because the delivered registers are consistent with every matching in the uniform ensemble. They cannot assume that correlations between equally numbered slots are those of a Bell state.

A helper knows $`\pi`$. Sending its entire matching uses an alphabet of $`4!=24`$ messages, or $`\log_2 24\simeq 4.585`$ bits in the logarithmic alphabet convention. A fixed-length binary encoding uses five ordinary bits. The helper can instead disclose just the mate of $`A_1`$. There are exactly four possible messages, so two bits suffice. Alice and Bob know one exact pair, without measuring or damaging it.

For $`k`$ selected Alice slots, the number of possible ordered lists of mates is

```math
(n)_k^{\mathrm{fall}}=n(n-1)\cdots(n-k+1).
```

Disclosure therefore costs at most $`k\log_2 n`$ metadata bits in the logarithmic alphabet convention. All trials count. No helper quantum channel, extra Bell pairs, or favorable postselection is involved. The unknown leftover pairs are simply not needed to guarantee the disclosed ones. Details: [achievability](../science/achievability.md).

## 2. Why the converse is not merely a routing argument

Could an unrestricted protocol use collective quantum operations on all the slots to outperform disclosure? We need a bound that remains valid without giving a special circuit form to the endpoint protocol.

Write $`D=d^n`$ for the dimension of each endpoint's block. The matched pure state can be represented as

```math
|\Psi_\pi\rangle=(I\otimes P_\pi)|\Phi_D\rangle,
\qquad
|\Phi_D\rangle=\frac{1}{\sqrt D}\sum_{j=1}^{D}|j\rangle|j\rangle.
```

Here $`P_\pi`$ permutes Bob's $`n`$ tensor factors. Two different matchings may produce nonorthogonal quantum states, even though the helper's classical matching labels are distinct. The overlap is determined by the cycle structure of their relative permutation $`g=\pi^{-1}\sigma`$:

```math
\langle\Psi_\pi|\Psi_\sigma\rangle
=d^{c(g)-n}.
```

To see why, use $`\langle\Phi_D|(I\otimes X)|\Phi_D\rangle=\mathrm{Tr}(X)/D`$. A computational basis string is fixed by a permutation exactly when its entries agree around each cycle. There are $`d^{c(g)}`$ such strings. For instance, with four qubits and a relative permutation exchanging only two slots, there are three cycles, counting fixed points. The overlap with the first matching is $`2^{3-4}=1/2`$, and its square is $`1/4`$.

This identity supplies the bridge from the matching uncertainty to the purity of the conditional quantum state.

## 3. A four-pair converse calculation

Let the helper send a message $`m`$ with probability $`p_m\gt 0`$. Conditional on that message, the matching has posterior distribution $`r_m(\pi)`$. The conditional quantum state is the mixture

```math
\rho_m=\sum_{\pi}r_m(\pi)|\Psi_\pi\rangle\langle\Psi_\pi|.
```

Draw two matchings independently from this posterior, and call the distribution of their relative permutation $`q_m`$. Uniformity of the original matching and Bayes' rule imply a pointwise bound

```math
q_m(g)\leq\frac{1}{n!p_m}.
```

Define $`C_n(z)`$ as the average of $`z^{c(g)}`$ over uniform permutations. Inserting a new slot either starts a new cycle or joins an existing one, giving

```math
C_n(z)=\frac{z(z+1)\cdots(z+n-1)}{n!}.
```

For this four-qubit-pair example, take $`z=d^2=4`$. Then $`C_4(4)=4\cdot5\cdot6\cdot7/24=35`$. The posterior purity identity and the bound just obtained yield

```math
D^2\mathrm{Tr}(\rho_m^2)\leq\frac{35}{p_m}.
```

Partial transpose on Bob preserves the Hilbert–Schmidt norm. Since the bipartite dimension is $`D^2=256`$, Cauchy–Schwarz bounds the trace norm of the partially transposed state by $`D\sqrt{\mathrm{Tr}(\rho_m^2)}`$. The message is a common classical record; write the combined flagged state as $`\omega`$. Its different values occupy orthogonal flag blocks, and summing the weighted trace norms across an alphabet of size at most $`K=4`$ gives an upper bound of $`\sqrt{4\cdot35}=\sqrt{140}`$.

Why use this trace norm? Under a deterministic LOCC transformation, partial transpose trace norm cannot increase. A maximally entangled target of local dimension $`L`$ has a partial transpose of operator norm $`1/L`$, so its squared fidelity with the actual output obeys

```math
F\leq\min\left\{1,\frac{\sqrt{140}}{L}\right\}.
```

If the target is four perfect labeled qubit Bell pairs, $`L=2^4=16`$. Thus with only four possible helper messages, every deterministic LOCC protocol has all-trial fidelity at most about $`0.740`$ for that target. The explicit disclosure in Section 1 guarantees one pair exactly. These statements are finite **bounds**, not a solution of the exact four-pair optimum. See the [proof](../science/converse.md) and [verification](../verification/README.md).

## 4. What changes when there are many pairs?

With fixed local dimension $`d\geq 2`$, the machinery above can use a moment parameter $`z\geq d^2`$ rather than only $`d^2`$. The exponent $`a=2\log_2 d/\log_2 z`$ lies in $`(0,1]`$, so Jensen's inequality turns the larger cycle moment into a bound at the physical dimension. The finite all-trial statement becomes

```math
F\leq\min\left\{1,\frac{(K C_n(z))^{\log_2 d/\log_2 z}}{L}\right\}.
```

Setting $`z=n`$ once $`n\geq d^2`$ and using $`C_n(n)=\binom{2n-1}{n}\lt 4^n`$ gives

```math
\log_2\Vert\omega^\Gamma\Vert_1
\leq\frac{\log_2 d}{\log_2 n}(b+2n),
\qquad b=\log_2 K.
```

If $`b/(n\log_2 n)`$ tends to $`\alpha\in[0,1]`$, the entropy-sized target $`\log_2 L\sim\beta n\log_2 d`$ with $`\beta\gt \alpha`$ has exponentially vanishing fidelity. Meanwhile, the partial-disclosure protocol can reveal about $`b/\log_2 n`$ pairs. The two bounds give the same leading recovered fraction.

The rate $`D_n(b)`$ is defined as the supremum of ebits per batch at asymptotically unit fidelity over independent batches under a per-batch hard alphabet budget. For $`B`$ batches this permits a joint helper flag of alphabet size $`K_B`$ with $`\log_2 K_B\leq Bb`$, and a collective LOCC decoder, not just independent single-block flags and decoders. The same proof gives the multi-block fidelity bound with $`K C_n(z)`$ replaced by $`K_B C_n(z)^B`$, so requesting an extensive fraction above the limiting value gives fidelity exponentially small in $`nB`$. This distinction matters when interpreting asymptotic distillation.

A budget linear in the number of pairs is not enough to recover a positive fraction. More precisely, for $`b=cn+o(n)`$ with fixed $`c\gt 0`$, an optimized moment parameter establishes

```math
D_n(b)=(c+o(1))\frac{n\log_2 d}{\log_2 n}.
```

The subleading behavior and finite error controls are developed in [refinements](../science/refinements.md). Do not read the asymptotic equality as an exact expression at four or any other fixed number of pairs.

## 5. What the law controls

The result quantifies one classical control-plane resource: a pre-LOCC metadata message about a freshly uniform hidden matching. The endpoints are free to use ideal local quantum operations and ordinary two-way classical communication. Its price is not counted here; information carried by a later interactive helper is not supplied. No storage time, optical loss, error correction, gate cost, or full network throughput estimate follows from the theorem.

If the same hidden matching persists across many prepared blocks, the endpoints can use sacrificial local measurements to infer the correspondence from correlated strings. Such an inference route is a different model. Likewise, if timing information or existing network labels already identify the pairs, the metadata price can be far smaller. The theorem does not imply that every physical network must spend $`n\log_2 n`$ bits. It explains the high cost in the defined case where label uncertainty is genuinely fresh.

The main transferable scientific lesson is that classical information specifying how a physical quantum state was distributed need not be a small bookkeeping correction. Even with perfect entangled links and unconstrained endpoint processing, the entropy-sized metadata cost can determine whether extensive usable entanglement is present.

## 6. Compare a future demand with a hidden past association

Consider the six permutations of three slots. A binary question about whether the last Alice slot has a specified Bob mate partitions them into two requests and four requests. In our original problem the corresponding Bell states are already physically supplied, so each cell defines a hidden-mixture state. In the sister problem the same vectors are future *targets*, and the hub can condition its compression on the bit. The whole request arrives only after the memory cut.

Compute the two conditional purities of the hidden input (5/8 and 25/64), then calculate the largest eigenvalue of each canonical target Gram matrix (3/2 and 9/4). Dividing the *sum* of those eigenvalues by six gives the exact delayed zero-qubit score, 5/8. The weighted hidden-input purity is instead 15/32. These different objective functions illustrate why the finite optimal routing fidelity is not a distillable-entanglement formula.

A one-qubit routing construction improves the score to about 0.711294492; exactness holds for binary projective readout and Pauli corrections, while a general-measurement and general-individual-unitary upper bound leaves a nonzero gap. Read the [comparison and linked routing proof](../science/delayed-advice.md) and run the finite geometry check from the [reproduction guide](../verification/README.md).

[Learning route](README.md) · [Milestones](MILESTONES.md) · [Interpretation](../science/interpretation.md)

## Which mates should Alice request?

Use the entropy and pure-state tools of Watrous, Chapters 5 and 6, and the permutation symmetry of Chapter 7. Suppose Alice receives three copies of the same two-level pure link in a slot. She counts ones without reading their positions. The count one preserves a superposition of 001, 010 and 100 with equal amplitudes. Bob obtains the same count on the unknown mate. If Alice and Bob each have several slots of this type, they still do not know the pairing. A count of zero, by contrast, leaves just 000 and no entanglement in that slot.

Imagine two candidate slots with those two outcomes. If the helper can label only one, Alice would prefer the three-dimensional link. A helper that knows only the permutation cannot see these outcomes. Alice can send one selection bit per slot, but that leaves fewer bits for the returning addresses.

For large slots the value of an address saturates. The [Schur decomposition](../science/refinements.md#the-inherited-zero-metadata-baseline) already recovers part of a high-dimensional anonymous link. To see the effect in the leading expression, take 256 slots and log ranks 2, 5 and 7 bits. Half the slot logarithm is 4. The three marginal gains are 2, 4 and 4 bits. The latter two tie because the anonymous yields differ. This illustrates the formula, without asserting exact finite yields.

Read [the repeated-link proof](../science/repeated-links.md) to see why the same ranking survives arbitrary joint helper encodings. The entropy of a randomly selected part of a permutation supplies the converse. The three-slot parity calculation there explains the correction required at finite size.

## One address in sixteen slots

Take sixteen noisy pairs and four possible messages. One rule tells Bob which group of four contains the first partner. Another names slots 1, 2 and 3 individually and uses its last message for every other slot. Both tell the truth. The first answer always narrows the search to four slots. The second provides an identified link in three batches out of sixteen on average.

Keep the whole list in mind. Bob could try to exploit correlations among all sixteen outputs, so counting identified links gives only a lower bound. Watrous Chapters 5 and 6 suggest a different test. Compare the true state to one where a label with the same frequency is independent of the noisy batch. Any protocol with high Bell overlap must distinguish those inputs unless the unannounced state already supplies comparable entanglement.

In [the proof](../science/noisy.md), the centered indicators of individual destinations all belong to the same permutation component. The two-link swap controls its information cost. For more complicated components, many orthogonal functions share a single eigenvalue. A bounded sum of squared eigenvalues then forces that eigenvalue to be small. This is where the symmetries of Chapter 7 enter. The rate comparison is asymptotic. It does not decide which rule is best at sixteen slots.
