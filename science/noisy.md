# A separate message for each noisy matching

A short message can be valuable because it occasionally identifies one mate exactly. Can a more complicated partition of the permutation group recover a larger order of entanglement?

## The alphabet law

Start with $`n`$ unencoded qubit Bell pairs. Independently on Bob apply $`Z`$ with probability $`1/8`$, then replace by $`I/2`$ with probability $`1/5`$. No errors are flagged. A fresh uniform $`\pi\in S_n`$ sends partner $`i`$ to Bob slot $`\pi(i)`$. The helper sees only this permutation. A stochastic message with at most $`K`$ values is available before processing each batch. There is no feedback or transfer of information or budget between helper uses. Two-way endpoint LOCC can act jointly on all batches, without other entanglement.

Use the [unconditional overlap convention](model.md#operational-output) with every batch charged. Write $`Y_n(K)`$ for optimal ebits per batch as the number of batches tends to infinity first. This differs from the [ideal-link law](converse.md), where the helper can encode many batches jointly.

```math
\begin{aligned}
Y_n(1)&=\exp[-\Theta(n)],\\
r\,\frac{K-1}{n}\ \le\ Y_n(K)
&\le C\,\frac{K-1}{n}+e^{-cn}
\quad(2\le K\le n).
\end{aligned}
```

Here $`c,C`$ are positive constants for all sufficiently large $`n`$ and $`r=0.0443829081\ldots`$. Thus $`K=\lfloor\sqrt n\rfloor`$ gives order $`n^{-1/2}`$. The optimal prefactor remains open.

[Anonymous Bell Distillation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/30cf9121023893fef1c1e2da1fcd3bffef18e7c2/science/addresses.md) proves the following physical inputs.

* Announce the exact value of $`\pi(1)`$ on $`K-1`$ preselected destinations, sending a miss otherwise. The hit probability is $`(K-1)/n`$. A bilateral Hadamard, one recurrence round on pairs of hits and hashing yield $`r`$ per hit.
* The unannounced state $`\tau`$ has $`\nu=\|\tau^\Gamma\|_1\le 1+e^{-\Omega(n)}`$. In a typical spin sector, replacements on paired spectator qubits supply enough mixed slots to hide each active qubit in an independent group of eight. The resulting channel has positive partial transpose. A rare projection onto the constant strings gives a nonzero exponential lower bound.
* Reporting only the bin of that address for a fixed partition whose smallest bin grows also yields $`\exp[-\Theta(n)]`$. The proof keeps all quantum registers. It reserves mixed slots and compares the rare placements with too few of them in the reported bin to neighboring placements with a positive transpose margin.

The rest of this page establishes the converse for **every** stochastic message. A message may depend on all $`n!`$ possibilities without ever trying to name a slot.

## Separate the residual entanglement from the message

Let $`\rho_\pi`$ be the noisy state given the permutation, $`\tau=\mathbb E_\pi\rho_\pi`$, $`q_m(\pi)=\Pr(M=m\mid\pi)`$, $`p_m=\mathbb E q_m`$ and $`\rho_m=\mathbb E[q_m\rho_\pi]/p_m`$ for occupied labels. Write $`D`$ for quantum relative entropy in bits. Define

```math
\chi=\sum_m p_m D(\rho_m\Vert\tau).
```

Compare the flagged state to one with the same public label but quantum state $`\tau`$ independent of it. Their relative entropy is $`\chi`$. For $`B`$ batches take the product comparison, allowing different rules. On this comparison the Bell test of rank $`L`$ succeeds with probability at most $`\nu^B/L`$ by the partial transpose bound, even after collective LOCC. Data processing to this binary test gives, for actual overlap $`F`$,

```math
F(\log_2 L-B\log_2\nu)
\le \sum_{b=1}^B\chi_b+h_2(F).
```

Indeed binary relative entropy against success probability $`u`$ is at least $`F\log_2(1/u)-h_2(F)`$. Independent external randomness shared across uses can be exposed in both states and the bound averaged conditional on it. This comparison charges the unannounced entanglement once. Assuming the mean state PPT would give a false bound at $`K=1`$.

## The cost of a stochastic partition

Use the uniform probability inner product on functions on $`S_n`$. Put $`f_m=q_m/p_m-1`$ and $`T f=\mathbb E_\pi f(\pi)\rho_\pi`$. Then $`\rho_m-\tau=T f_m`$, and

```math
\sum_m p_m\|f_m\|_2^2
=\sum_m\frac{\mathbb E q_m^2}{p_m}-1
\le K-1 .
```

This is the only alphabet charge. It follows from $`0\le q_m\le1`$ and includes arbitrarily rare messages.

Let $`d_*=4^n`$ be the dimension of **both** lists together. Smooth the reference by

```math
\sigma=\frac{n\tau+I/d_*}{n+1},\qquad
Q(X)=\mathrm{Tr}(X^\dagger\sigma^{-1} X).
```

For any state $`\omega`$, $`D(\omega\Vert\sigma)\le\log_2 Q(\omega)`$. In the eigenbases of the two states apply scalar Jensen to the ratio of eigenvalues, weighted by the first eigenvalue times the squared basis overlap. Also $`Q(\tau)\le1+1/n`$ by inverse order. Expanding the average quadratic and canceling the centered terms gives

```math
\begin{aligned}
\chi+D(\tau\Vert\sigma)
&=\sum_m p_mD(\rho_m\Vert\sigma)\\
&\le\frac{1/n+\sum_m p_m Q(T f_m)}{\ln 2}.
\end{aligned}
```

We prove $`Q(Tf)\le (C_0/n)\|f\|_2^2`$ for mean-zero functions. Together these estimates prove the theorem, absorbing $`1/n`$ for $`K\ge2`$. For one message use $`\chi=0`$ directly.

## Why a single address controls a whole component

Consider the two Gram operators of $`T`$, using $`Q`$ and the unweighted quadratic $`Q_0(X)=d_*\,\mathrm{Tr}(X^\dagger X)`$. For instance the former has kernel $`\mathrm{Tr}(\rho_g\sigma^{-1}\rho_h)`$ integrated against **uniform probability** on $`h`$. Relabeling Alice and Bob sends $`g`$ to $`bga^{-1}`$ and fixes $`\tau,\sigma`$. Both positive Gram operators commute with left and right translations. By the regular representation decomposition they are scalar on each matrix-coefficient space of an irreducible representation of dimension $`d_\lambda`$. Each space has dimension $`d_\lambda^2`$. Thus distinct components are orthogonal for both quadratics.

The constant component is absent after centering. For the standard representation use

```math
f(\pi)=n\,\mathbf 1_{\{\pi(1)=1\}}-1,\qquad
\|f\|_2^2=n-1 .
```

It is a coefficient of the permutation representation with its constant part removed. Here $`Tf=A_1-\tau`$, where $`A_i`$ conditions the state on $`\pi(1)=i`$. The noisy pair has eigenvalues $`(15,3,1,1)/20`$. Swapping Bob slots one and $`i`$ bijects the two conditioned ensembles. In matched terms only two links change. Their four-qubit states both lie between $`(1/20)^2I`$ and $`(15/20)^2I`$. Consequently $`A_1\le225 A_i`$ and $`A_1\le225\tau`$. Hence

```math
\begin{aligned}
Q(A_1-\tau)
&\le(1+1/n)
 \left[\mathrm{Tr}(A_1\tau^{-1} A_1)-1\right]\\
&\le224(1+1/n).
\end{aligned}
```

In the last step $`A_1^{1/2}\tau^{-1}A_1^{1/2}\le225 I`$ by inverse order. Dividing by $`n-1`$ bounds the eigenvalue on the entire standard component, including every linear combination of centered address indicators.

## Why more complicated functions cannot do better

The [ideal cycle count](converse.md) becomes a product over **cycle lengths**. With $`g`$ a relative permutation and $`e`$ the identity, the unweighted kernel is

```math
\begin{aligned}
k(g)&=d_*\,\mathrm{Tr}(\rho_e\rho_g)
     =\prod_{C\text{ cycle of }g} b_{|C|},\\
b_l&=1+2(9/25)^l+(16/25)^l .
\end{aligned}
```

The single-pair coefficients in the Pauli expansion, with a common factor $`1/4`$ removed, are $`1,3/5,-3/5,4/5`$ on $`II,XX,YY,ZZ`$. Orthogonality requires equal Pauli labels around each cycle and squares the coefficients. The Hilbert–Schmidt norm squared of the unweighted Gram operator is $`\mathbb E_g k(g)^2`$. Counting permutations by cycle lengths yields

```math
\begin{aligned}
\mathbb E_g k(g)^2
&=[z^n]\frac{1}{1-z}
 \exp\left(\sum_{l\ge1}\frac{(b_l^2-1)z^l}{l}\right)\\
&\le\exp\left(\sum_{l\ge1}\frac{b_l^2-1}{l}\right)=M^2\lt\infty .
\end{aligned}
```

Indeed $`c_l`$ cycles of length $`l`$ contribute denominator $`l^{c_l}c_l!`$. After removing the geometric series the coefficients are nonnegative and the exponent converges at one. Since any eigenvalue on component $`\lambda`$ occurs at least $`d_\lambda^2`$ times, it is at most $`M/d_\lambda`$.

Only diagrams of at most four rows can occur. Under Bob permutations the operator space is a tensor power of the four-dimensional one-qubit operator space, with Alice a spectator. The map $`T`$ intertwines left translations with this action. Schur–Weyl duality excludes all other diagrams, including the one-dimensional sign representation for $`n\gt4`$.

For any remaining diagram besides the trivial and standard ones, its top row $`a\ge n/4`$ has at least two boxes below it. It contains shape $`(a,2)`$ or $`(a,1,1)`$, with respectively $`(a+2)(a-1)/2`$ or $`a(a+1)/2`$ standard tableaux. Each tableau extends by adding the remaining boxes in row order. The standard tableau dimension formula therefore gives $`d_\lambda=\Omega(n^2)`$. On these components the unweighted bound is $`O(n^{-2})`$. The floor in $`\sigma`$ gives $`Q\le(n+1)Q_0`$, which costs one power of $`n`$. This completes the mean-zero estimate.

## Scope of the comparison

Pooling would allow a different experiment. Over $`B`$ batches a joint alphabet of size $`K^B`$ can specify one exact address in each of $`\lfloor B\log K/\log n\rfloor`$ preselected batches. For the square-root alphabet this fraction tends to one half as the size grows. The resulting constant yield shows why the separate alphabet matters.

The information bound also need not describe a decoder. Four-link examples in the [checks](../verification/README.md) give a balanced bin and a singleton test with equal weighted quadratic cost. Neither this equality nor a larger Holevo information implies a larger distillation rate.

[Scientific guide](README.md) · [Background and attribution](../references/RELATED_WORK.md)
