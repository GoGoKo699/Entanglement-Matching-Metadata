# Finite, sparse and entropy metadata budgets

All logarithms are base two unless written as $`\ln`$. Consider the same ideal, uniformly random hidden matching of $`n`$ qudit Bell pairs and the same pre-LOCC helper as in the main theorem. Use $`D_n(b)`$ for the asymptotic entanglement rate per block defined in [the model](model.md), with $`d`$ suppressed in the notation. Output singlet fidelity tends to one; all input blocks and trials are counted. Local dimension $`d\geq 2`$ is fixed in large-$`n`$ statements.

## Optimizing the finite bound

For real $`z\geq d^2`$, define the uniform cycle moment

```math
C_n(z)=\frac{z(z+1)\cdots(z+n-1)}{n!}
       =\prod_{j=1}^{n}\left(1+\frac{z-1}{j}\right).
```

The main converse gives the following explicit bound, including for joint metadata encoding across independent blocks:

```math
D_n(b)\leq
\min\left\{n\log_2 d,\;\inf_{z\geq d^2}
\frac{\log_2 d}{\log_2 z}\left(b+\log_2 C_n(z)\right)\right\}.
```

More precisely, if $`F`$ is the overlap of the $`B`$-block output with a rank-$`L`$ maximally entangled state and the joint alphabet has at most $`2^{Bb}`$ elements, then

```math
F\leq\min\left\{1,\frac{d^{Bn}}{L},\;
\inf_{z\geq d^2}\frac{2^{B(b+\log_2 C_n(z))\log_2 d/\log_2 z}}{L}\right\}.
```

There is no integer restriction on the moment parameter $`z`$. Two simple choices illustrate the complementary roles of the bounds:

- $`z=d^2`$ yields $`D_n(b)\leq b/2+(1/2)\log_2\binom{n+d^2-1}{d^2-1}`$. For fixed $`d`$ this is $`b/2+O_d(\log_2 n)`$, useful at small budgets.
- $`z=n`$ when $`n\geq d^2`$ yields $`D_n(b)\leq (b+2n)\log_2 d/\log_2 n`$, useful at extensive matching budgets.

The finite expressions are upper bounds, not a formula for the exact optimum at every $`n,b`$. A simple finite constructive lower bound is

```math
D_n(b)\geq k\log_2 d,
\qquad
k=\max\left\{j\in\{0,\ldots,n\}:\;
\frac{n!}{(n-j)!}\leq 2^b\right\}.
```

This follows by revealing the distinct mates of a fixed set of $`k`$ Alice slots; no estimate of the unrevealed pairing is used. At integer-bit budgets an enumerative code for this finite message alphabet can use a fixed-length binary representation. Under the alphabet-cost convention $`\log_2 K`$ the same counting is exact. For $`n\geq2`$, a simpler sufficient choice is $`k=\min\{n,\lfloor b/\log_2 n\rfloor\}`$.

The residual unmatched slots need not be discarded. Conditioned on the disclosed distinct mates and after local reordering of the leftovers, the unrevealed pairing is uniform on the remaining slots (a fixed partial bijection has precisely $`(n-k)!`$ completions). The identified Bell links factor from these leftovers. Disclosing the same fixed set of $`k`$ mates in each independent block therefore gives the improved bound

```math
D_n(b)\geq\max_{\substack{0\leq k\leq n\\ n!/(n-k)!\leq 2^b}}
\left[k\log_2 d+D_{n-k}(0)\right],
```

where $`D_0(0)=0`$. The remaining zero-flag state is decoded by the Schur protocol described below. This bound may be improved further by time sharing: a joint alphabet of $`B`$ blocks allows the helper to apply distinct fixed-disclosure budgets on predetermined fractions of blocks, provided their total logarithmic alphabet cost does not exceed $`Bb`$. All blocks, including those assigned zero tags, still enter the rate denominator.

## Budgets below the leading matching scale

The $`z=n`$ bound alone leaves an additive $`O(n/\log_2 n)`$ uncertainty in the ebit yield. The product form above removes that uncertainty for linear budgets and also controls a much larger range of subextensive budgets. Indeed,

```math
\log_2 C_n(z)
\leq\frac{z-1}{\ln 2}\sum_{j=1}^{n}\frac1j
\leq\frac{(z-1)(1+\ln n)}{\ln 2}.
```

Suppose $`w=w_n=b/\log_2 n\to\infty`$ and $`b\leq n\log_2 n`$. Use $`z=w/\log_2 w`$, which eventually exceeds the fixed $`d^2`$. Then

```math
\log_2 z=\log_2 w-\log_2\log_2 w=(1-o(1))\log_2 w,
\qquad
\log_2 C_n(z)=O\left(\frac{b}{\log_2 w}\right)=o(b).
```

Together with the explicit mate-label protocol, this establishes

```math
(1-o(1))\,\frac{b\log_2 d}{\log_2 n}
\leq D_n(b)
\leq(1+o(1))\,\frac{b\log_2 d}{\log_2 (b/\log_2 n)} .
```

In particular:

- **Sharp linear-bit-budget law.** If $`b=cn+o(n)`$ with fixed $`c\gt 0`$, both bounds coincide at leading order:

```math
D_n(b)=(c+o(1))\frac{n\log_2 d}{\log_2 n}.
```

- **Sharp near-extensive family.** More broadly, when $`\log_2 b/\log_2 n\to1`$ and $`b\leq n\log_2 n`$, the same argument gives $`D_n(b)=(1+o(1))b\log_2 d/\log_2 n`$. This includes budgets much smaller than $`n`$, such as $`n/(\log_2 n)^r`$ for any fixed positive $`r`$.
- **Polynomially sublinear budgets.** If $`b=n^{\gamma+o(1)}`$ for fixed $`0\lt \gamma\lt 1`$, then the preceding sandwich proves

```math
(1-o(1))\frac{b\log_2 d}{\log_2 n}
\leq D_n(b)
\leq\left(\frac1\gamma+o(1)\right)\frac{b\log_2 d}{\log_2 n}.
```

The order is sharp for each such $`\gamma`$; the leading coefficient is not settled by these arguments. An optimized bound is not itself an attaining protocol.

## The inherited zero-metadata baseline

Vanishing recovered fraction does not imply zero recoverable entanglement. The exact qubit zero-metadata answer predates the limited-message theorem: see Eisert, Felbinger, Papadopoulos, Plenio and Wilkens, [Classical Information and Distillable Entanglement](https://arxiv.org/abs/quant-ph/9907021), PRL **84**, 1611 (2000), Eq. (19).

One can see the general fixed-$`d`$ endpoint from the standard Schur-Weyl decomposition

```math
(\mathbb C^d)^{\otimes n}
=\bigoplus_{\lambda} V_{\lambda}\otimes W_{\lambda}.
```

Here $`v_{\lambda}=\dim V_{\lambda}`$ is the dimension of the corresponding unitary-group representation and $`w_{\lambda}=\dim W_{\lambda}`$ is the corresponding symmetric-group representation dimension. Choose conjugate local Schur bases on Alice and Bob, so that the maximally entangled vector decomposes with weights

```math
p_{\lambda}=\frac{v_{\lambda}w_{\lambda}}{d^n}.
```

Averaging Bob's permutations removes cross-sector coherences and completely depolarizes Bob's irreducible $`W_{\lambda}`$ factor. In the common local sector $`\lambda`$ the remaining state is a rank-$`v_{\lambda}`$ maximally entangled state on the two $`V_{\lambda}`$ factors, tensor the product of two maximally mixed $`W_{\lambda}`$ factors. The sector can be read locally without destroying the remaining entanglement.

Distilling the sector-labeled pure entanglement in many independent blocks gives an average rate $`\sum_{\lambda}p_{\lambda}\log_2 v_{\lambda}`$ with fidelity tending to one, by typical concentration of the logarithm of the product of the sector dimensions. Conversely, the explicit extension that stores the classical sector in a conditioning register gives the same upper bound by one half of the conditional mutual information, using the upper bound on distillable entanglement by squashed entanglement. Thus at zero tags the Schur decomposition yields

```math
D_n(0)=\sum_{\lambda}p_{\lambda}\log_2 v_{\lambda}.
```

For $`d=2`$, the irreducible spin sectors have $`v_j=2j+1`$ and

```math
p_j=\frac{(2j+1)^2}{2^n(n/2+j+1)}\binom{n}{n/2-j},
```

where $`j`$ runs from $`0`$ (even $`n`$) or $`1/2`$ (odd $`n`$) to $`n/2`$ in unit steps. These weights recover the known qubit result. For clarity, the asymptotic order follows by elementary bounds. The maximal binomial probability is $`O(n^{-1/2})`$, so for $`0\lt a\lt 1/2`$,

```math
\Pr(j\lt n^a)=O(n^{3a-3/2})=o(1).
```

The zero-tag entanglement is therefore at least $`(a-o(1))\log_2 n`$ for every such $`a`$. The maximally mixed Alice state has mean total spin squared $`\sum_j p_jj(j+1)=3n/4`$. Jensen's inequality gives

```math
\sum_jp_j\log_2(2j+1)\leq\tfrac12\log_2(3n+1).
```

Consequently $`D_n(0)=(1/2+o(1))\log_2 n`$.

For any fixed $`d\gt 2`$, a simple lower bound transfers the qubit order: on every local slot Alice and Bob measure whether its level lies in the same chosen two-dimensional subspace, retaining the accepted systems. On each underlying Bell pair the acceptance outcomes are equal, so the two reported accepted sets have the same size $`N'`$. Conditional on these sets, the accepted state is a uniformly hidden matching of $`N'`$ qubit Bell pairs. The permutation restricted to those sets is uniform by counting completions of a bijection. Each underlying pair accepts independently with probability $`2/d`$, hence $`N'`$ is binomial with mean $`2n/d`$. Typical accepted counts are proportional to $`n`$, giving an average asymptotic rate $`\Omega_d(\log_2 n)`$ without helper metadata. This uses endpoint LOCC, not new pair labels from the helper. The finite converse at $`z=d^2`$ gives the matching order $`O_d(\log_2 n)`$. Thus $`D_n(b)=\Theta_d(\log_2 n)`$ for $`b=O(\log_2 n)`$, including $`b=0`$. No exact $`d\gt 2`$ logarithmic coefficient is claimed here.

The region between logarithmic and polynomially sublinear budgets retains quantitative gaps. In particular, the finite cycle-moment bound and the explicit mate-label strategy do not imply that the optimal strategy must reveal individual mates.

## Expected metadata entropy instead of a hard alphabet

A bound on expected coding length is operationally different from a hard message alphabet. The entropy version gives an asymptotic rate bound; it cannot inherit the hard-cap fidelity exponent.

For $`B`$ independent uniform matchings, let $`M`$ be the entire shared helper flag with finite entropy $`H(M)`$ in bits. Let $`\omega`$ be the common-flag state of [the converse](converse.md), and use the corresponding conditional state $`\rho_m`$ with local dimension $`D=d^{nB}`$. Every marginal of $`\rho_m`$ is maximally mixed. Conditional mutual information with a copy of $`M`$ in the extension, together with the distillable-entanglement bound by [squashed entanglement](https://arxiv.org/abs/quant-ph/0308088), yields

```math
E_D(\omega)
\leq\frac12\sum_m p_m I(A:B)_{\rho_m}
=\frac12\sum_m p_m(2\log_2 D-S(\rho_m)).
```

For a state, $`S(\rho_m)\geq-\log_2\mathrm{Tr}(\rho_m^2)`$. Use the same conditional collision-moment inequality as the main hard-budget proof:

```math
D^2\mathrm{Tr}(\rho_m^2)
\leq\left(\frac{C_n(z)^B}{p_m}\right)^{\log_z(d^2)}.
```

The weighted logarithms convert the posterior penalty $`-\log_2 p_m`$ precisely into entropy:

```math
E_D(\omega)
\leq\frac{\log_2 d}{\log_2 z}\left[H(M)+B\log_2 C_n(z)\right].
```

This bounds asymptotic high-fidelity recovery even when the helper encodes across blocks. To make the limiting argument explicit, consider any fixed-rank $`L\geq2`$ output of fidelity $`F`$. The parties could subsequently twirl it by $`U\otimes\overline U`$, obtaining an isotropic state of unchanged fidelity and maximally mixed local marginals. The [hashing inequality](https://arxiv.org/abs/quant-ph/0306078) for its coherent information gives

```math
E_D(\omega)
\geq \log_2 L-h_2(F)-(1-F)\log_2(L^2-1)
\geq (2F-1)\log_2 L-h_2(F),
```

where $`h_2`$ is the binary entropy. Therefore for $`H(M)\leq Bb`$ and $`F\to1`$, the asymptotic rate $`(\log_2 L)/B`$ is bounded by the same optimized expression as for a hard alphabet. The expected length of a prefix-free binary code is at least $`H(M)`$, so an expected-length constraint also implies this rate ceiling. These arguments apply directly to finite alphabets; for a countable prefix-free code at finite expected length, one can truncate the rare long messages to a single overflow symbol and use a fixed default output on overflow. Coarsening does not increase entropy and the all-trial fidelity loss is at most the overflow probability, which can be made arbitrarily small.

**Why the strong converse must be qualified.** Let the helper flip a single coin with success probability $`q\in(0,1)`$. On success, send the full matching tuple for all $`B`$ blocks; otherwise send a distinguished null tag. The entropy is

```math
H(M)=h_2(q)+qB\log_2(n!).
```

The endpoints output all $`Bn`$ Bell links in the success case and an arbitrary fixed-rank fallback otherwise, so the unconditional fidelity for all $`Bn`$ links is at least $`q`$, independent of $`B`$ and $`n`$. Expected metadata can therefore allow a constant-probability large output. This does not contradict the high-fidelity rate bound, nor the hard-alphabet strong converse: the actual alphabet here includes every matching tuple.

## Nonuniform matching sources

A controlled departure from uniformity is visible directly in the proof. Suppose the prior $`P(\pi)`$ has a min-entropy deficit $`r\geq0`$ specified by

```math
\max_{\pi}P(\pi)\leq\frac{2^r}{n!}.
```

The posterior density domination becomes $`P(\pi\mid m)\leq2^r/(n!p_m)`$, as does the bound on the relative-permutation law. Hence every previous hard-budget bound holds with $`b`$ replaced by $`b+r`$ for a single block. With $`B`$ blocks, if their joint prior obeys

```math
\max_{\boldsymbol{\pi}}P(\boldsymbol{\pi})
\leq\frac{2^R}{(n!)^B},
```

the identical product-group argument holds with total budget penalty $`Bb+R`$. This includes independent nonuniform sources with $`R=Br`$ and does not require independence if the displayed joint bound is assumed. Likewise the entropy-budget upper bound replaces $`H(M)`$ by $`H(M)+R`$.

The usual uniform-rate converse is retained when $`R=o(Bn\log_2 n)`$; retaining the sharper linear-bit-budget coefficient needs $`R=o(Bn)`$ in that regime. These are converse extensions, not claims of an optimal rate for every nonuniform source. The result does not assume that each single-block marginal being uniform is sufficient for a multi-block converse: temporal correlation can carry a large joint min-entropy deficit.
