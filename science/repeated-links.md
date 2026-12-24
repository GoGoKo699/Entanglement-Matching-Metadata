# When a hidden pairing lasts for several deliveries

If the same two memory slots remain paired for several transmissions, the parties can concentrate entanglement within each slot before they know its mate. Concentration produces a range of entanglement values. Can the parties tell the helper which mates are worth identifying?

Near the threshold at which some slots can yield entanglement without labels, a binary request per slot gives an extra order $`n\sqrt{\log_2 n}`$ ebits per batch. We price both directions and compare against every one-way encoding.

## Two experiments

All logarithms are base two. Use the [original endpoint resources and all-trial fidelity](model.md). Each batch contains $`n\ge 2`$ addressed slots per side. Draw one uniform permutation matching the two lists. Hold it fixed for $`T`$ deliveries, then redraw it independently for the next batch. The parties know the batch boundaries. Each delivery supplies one copy of the same pure state per matched pair, independently across links and uses. Its known Schmidt form is

```math
|\psi\rangle=\sum_{i=1}^d\sqrt{p_i}\,|i\rangle |i\rangle,
\qquad p_i\gt 0,\quad \sum_i p_i=1.
```

The alphabet and law are fixed. No local encoding precedes delivery. For $`B`$ batches the helper knows all the permutations. The total classical budget for communication with the helper is $`Bb`$ bits, counting log alphabet sizes. The endpoints have free two-way classical communication with each other and ideal local operations. There is no other record or preshared entanglement.

* **Blind.** The helper sends one common, possibly randomized message before any endpoint processing. It knows only the permutations and the preparation law.
* **Type feedback.** The endpoints first measure counts of Schmidt symbols in each slot across its deliveries, preserving superpositions of strings with equal counts. They exchange their lists freely. Alice can send one binary mask of length $`nB`$ derived from those lists. The helper then sends one common message. If they use the mask, its full length counts against the budget. They may omit it. No other interaction with the helper is allowed.

In the second experiment the measurements are compulsory. Its upper bound need not hold for general coherent interaction. In either experiment the rate is the largest asymptotic number of ebits per batch with unconditional singlet overlap tending to one as $`B\to\infty`$ at fixed $`n,T,b`$. Only then take the large-slot limit.

## Rate law

A random type $`J`$ has the multinomial law of $`T`$ draws from $`p`$. Define

```math
\begin{aligned}
L&=\log n,\qquad \alpha=\min\{1,b/(nL)\},\\
X&=\log\frac{T!}{\prod_i J_i!},\\
a&=(X-L/2)_+,\qquad c=\min(X,L/2).
\end{aligned}
```

Thus $`X=a+c`$. The first part is the approximate yield without labels. Knowing the mate adds the second part. Let $`U_\alpha(c)`$ be the integral of the highest fraction $`\alpha`$ of the values of $`c`$ under their actual law. Split ties as needed. Equivalently,

```math
U_\alpha(c)=\max_{0\le u(c)\le 1,\ \mathbb E u\le\alpha}
\mathbb E[uc].
```

**Theorem.** Uniformly in the budget, for $`T=O(L)`$, the two optimal rates satisfy

```math
\begin{aligned}
D_{\rm blind}&=n(\mathbb E a+\alpha\mathbb E c)+O_d(n\log(2+T)),\\
D_{\rm mask}&=n(\mathbb E a+U_\alpha(c))+O_d(n\log(2+T)).
\end{aligned}
```

These are additive errors. This result gives no fidelity exponent. For one delivery the [fixed-dimension bounds](refinements.md) give finer information. The comparison becomes sharp when the variation between slots outweighs the remainders.

If $`TH(p)/L\to\gamma`$ and the budget fraction tends to $`\alpha_0`$, both rates divided by $`nL`$ tend to

```math
(\gamma-1/2)_+ +\alpha_0\min(\gamma,1/2).
```

For example, when each slot receives qubit Bell pairs and no labels, a positive yield on the scale $`nL`$ requires more than half a logarithm of deliveries per slot at leading order. For unequal Schmidt weights the fluctuations at this boundary have an observable value.

### The price of asking for particular mates

Let $`H=H(p)\gt0`$ and $`V=\mathrm{Var}(-\log p_i)\gt0`$, with $`i`$ drawn from $`p`$. Put $`T`$ equal to the nearest integer to $`L/(2H)`$ and $`b=nL/2`$. Then

```math
\lim_{n\to\infty}\frac{D_{\rm mask}-D_{\rm blind}}{n\sqrt L}
=\frac{1}{2\sqrt{2\pi}}\sqrt{\frac{V}{2H}}.
```

For Schmidt probabilities 0.8 and 0.2 the limit is approximately 0.132803. The helper still has to encode the requested mates. The gain comes from spending that budget on slots whose association is more valuable.

For the two limits, write $`I_T`$ for the sum of the independent single-symbol self-informations. The probability of a type is its multiplicity times the probability of one member. Hence $`X=I_T+\log p_J(J)`$. The last term has mean absolute value $`H(J)\le\log K`$ for at most $`K\le(T+1)^d`$ types. Thus $`X/L`$ tends to $`\gamma`$ in mean absolute deviation, proving the common leading limit. At the specified boundary, $`(X-L/2)/\sqrt L`$ converges in distribution and first absolute moment to a centered Gaussian of standard deviation $`s=\sqrt{V/(2H)}`$. This follows from the central limit theorem, bounded second moments for the rescaled centered sum, and the vanishing rescaled type correction.

For the capped term, subtract $`L/2`$ and divide by $`\sqrt L`$. The limiting variable is the minimum of that Gaussian and zero. Its upper half contributes zero, while a blind half contributes $`-s/(2\sqrt{2\pi})`$. These expectations pass to the limit because convergence in distribution with convergence of first absolute moments implies convergence of quantiles in integral absolute distance. To see this directly, couple by one uniform quantile. Quantiles converge almost everywhere, and uniform integrability controls the two tails. The baseline cancels and the additive errors vanish on this scale. A flat Schmidt law gives no such positive coefficient.

## Recovering the entanglement

After measuring the two lists of types, each matched slot contains a maximally entangled state of rank $`2^X`$. Each of its Schmidt strings has the same amplitude. Conditional on the lists alone, every matching within the type classes is equally likely and the permutations of different classes and batches are independent.

For a class of $`m`$ still anonymous slots, the [Schur protocol](refinements.md#the-inherited-zero-metadata-baseline) gives the following expected log rank, with the unitary and permutation irrep dimensions denoted by $`v_\lambda,w_\lambda`$.

```math
\mathbb E\log v_\lambda
=mX-H(\lambda)-\mathbb E\log w_\lambda.
```

Indeed the sector weight is $`v_\lambda w_\lambda/2^{mX}`$. There are at most $`2^m`$ partitions and $`w_\lambda^2\le m!`$ by the regular representation. Using nonnegativity as well gives at least $`ma-m`$ ebits. A disclosed mate yields $`X`$.

In the blind model send the mates of the first $`\lfloor\alpha nB\rfloor`$ slots in a fixed ordering. With feedback, Alice sorts the slots by decreasing $`c`$ with predetermined tie breaking. Her mask selects the first

```math
k=\min\{nB,\max\{0,\lfloor B(b-n)/L\rfloor\}\}
```

in this order. Omit the mask when $`b\lt n`$. The reply lists selected mates in address order using an alphabet of size at most $`n^k`$. Giving up slots to pay for the mask costs at most $`nB/2+L/2`$ in predicted gain, since $`c\le L/2`$. The mask used here depends only on Alice's types. Within each class the remaining permutation is still uniform by counting completions.

The empirical frequencies of the finitely many types converge at fixed $`n,T`$. Thus sorting attains the upper-fraction integral up to the mask cost. Conditional on lists and disclosed links, the independent residual Schur log ranks have variance in total at most a constant depending on $`n,T,d`$ times $`B`$. Their sum per batch concentrates. Whenever the product rank exceeds the fixed target rank, pure-state majorization allows deterministic conversion to the target. Use a product fallback on the vanishing shortfall probability for any rate strictly below the lower bound. This proves achievability with all trials counted.

## Why a blind flag cannot concentrate on valuable slots

### Paying for type information in the converse

As in the [entropy-budget argument](refinements.md#expected-metadata-entropy-instead-of-a-hard-alphabet), copy the classical flag to an extension. Squashed entanglement bounds the distillable yield from above by one half the conditional mutual information evaluated on this extension. Isotropic twirling followed by the hashing bound gives a lower bound on the input distillable entanglement of $`(2F-1)\log R-h_2(F)`$ for output overlap $`F`$ and target rank $`R`$. Thus this converse applies directly to encoders spanning all batches.

Write $`A,Y`$ for the two lists of types, and $`M`$ for the common helper message. A blind receiver need never measure types. To bound it anyway, pinch its conditional input into the two lists. Each local marginal is unchanged because the Schmidt products are diagonal. The joint entropy increases by at most $`2nB\log K`$ since the pinching is an average over at most $`K^{2nB}`$ phase unitaries. For the pinched state expand joint entropy in its orthogonal blocks. Each marginal entropy is at most its conditional average plus the entropy of the lists. Consequently conditioning on both lists gives an upper bound on the original half-information up to $`O(nB\log K)`$. With type feedback use the measured lists directly, even granting the helper both lists for the upper bound. The mask can be included in the transcript. Auxiliary shared randomness independent of the inputs can be conditioned on throughout.

### From posterior density to Shannon information

For one class of size $`m`$ let $`P`$ be any posterior on its permutations, $`U`$ uniform, and $`\rho_P`$ the mixture of the corresponding maximally entangled vectors. Set

```math
z=\max(n,2^{2X}),\qquad r=X/\log z=c/L.
```

With $`C_m`$ from the [finite converse](converse.md), we claim

```math
mX-\tfrac12 S(\rho_P)
\le r\big[\log C_m(z)+D(P\Vert U)\big].
```

Here $`D`$ denotes classical relative entropy in bits. For $`X=0`$ the claim holds identically. First consider any law on $`h`$ copies of the group whose density relative to uniform is bounded by $`2^u`$. The relative permutation of two independent draws has the same density ceiling, by averaging translates of one draw over the other. Thus its moment at $`z`$ is at most $`2^u C_m(z)^h`$. The overlap identity and Jensen's inequality with exponent $`2r\le 1`$ give for its mixture $`\omega`$

```math
2^{2hmX}\mathrm{Tr}(\omega^2)
\le [2^u C_m(z)^h]^{2r}.
```

Now draw $`h`$ independent replicas of the one posterior. Restrict to strings whose log likelihood ratio to uniform is at most $`h(D(P\Vert U)+\delta)`$ and renormalize. For fixed $`\delta\gt0`$ their probability $`s_h`$ tends to one. Use the bound with $`u=h(D(P\Vert U)+\delta)-\log s_h`$. The trace distance to $`\rho_P^{\otimes h}`$ is at most $`1-s_h`$, so by entropy continuity in dimension $`2^{2hmX}`$ the entropy difference divided by $`h`$ vanishes. Use $`S(\omega)\ge-\log\mathrm{Tr}(\omega^2)`$, divide by $`h`$, take the replica limit and then send $`\delta`$ to zero. Replication here proves an inequality for a single arbitrary posterior. It places no product constraint on the physical encoder.

### Allocating information among classes

Fix both lists. Order all nonempty batch and type groups by decreasing $`r`$, gathering ties by type. Denote their permutations by $`G_j`$. In the chain rule for joint quantum entropy conditioned on the message, replace the earlier quantum groups by the actual earlier permutations. This can only lower each conditional entropy, since earlier quantum states can be prepared from their permutations at fixed lists. Given all permutations the states are products. The local marginals remain uniform on their respective spaces. Apply the posterior inequality group by group and average.

For these lists, the average divergence for group $`j`$ is precisely

```math
i_j=I(M;G_j\mid G_1,\ldots,G_{j-1}, A,Y),
```

where the list values are held fixed. This follows from independence and uniformity before the message. Hence $`i_j\le\log(m_j!)\le m_jL`$ and $`\sum_j i_j\le Bb`$. For the baseline, bound the rising product defining the cycle moment by $`(2z)^m`$ before dividing by the factorial. This gives

```math
r\log C_m(z)\le ma+\tfrac m2\log(2en/m).
```

The errors sum to $`O(nB\log(2K))`$ by the entropy bound on each batch's class proportions. It remains to bound the expectation of $`\sum_j r_j i_j`$.

With type feedback each group can spend at most $`m_j`$ units of $`L`$ bits. Each unit contributes at most $`c_j`$. For any $`y\ge0`$ charge the first $`y`$ units of value to the total budget and the remaining value to the individual caps. After averaging, the gain per slot is at most

```math
\inf_{y\ge0}\{\alpha y+\mathbb E(c-y)_+\}=U_\alpha(c).
```

The identity follows by choosing a cutoff with the appropriate tie fraction. When $`b\ge nL`$ the individual caps already suffice.

For blind messages, consider any prefix of whole types in this order. Let $`S`$ consist of Alice's positions of these types across all batches. Every position belongs with the same probability $`f`$, independently of the tuple of permutations $`\Pi`$ and the blind message. Writing $`Z=\Pi|_S`$ for the selected images in fixed order, the expected total of the corresponding increments equals $`I(M;Z\mid A,Y)`$. The lists supply the translation between images and group permutations. The chain rule gives

```math
\begin{aligned}
 I(M;Z\mid A,Y)&\le I(M;Z\mid A)+H(Y),\\
 H(Z\mid A)&\le fnBL,\\
 H(Z\mid A,M)&\ge f H(\Pi\mid M).
\end{aligned}
```

For the last inequality expand the restricted images in fixed order. Conditioning additionally on **all** preceding images can only lower each term. Independence of the Alice types from the permutations and the blind flag then weights each full-chain term by $`f`$. Since $`H(\Pi)=B\log(n!)`$, the prefix total is bounded above by

```math
fBb+fB(nL-\log(n!))+nB\log K.
```

The correction matters. Take three slots, a flag equal to permutation parity and a binary type prefix of probability $`3/4`$. Given both lists, a swap of two equal-type slots still toggles parity. Revealing the selected images determines it exactly when at least two slots are selected. The conditional information is $`27/32`$ bit, exceeding $`3/4`$.

Multiply each prefix bound by the drop in $`r`$ to the next type, ending at zero, and sum. These drops are nonnegative and sum to at most one half. The weighted sum of the prefix probabilities is $`\mathbb E r`$. The expected gain therefore cannot exceed

```math
Bb\,\mathbb E r+O(nB\log(2K)).
```

Use the individual caps above saturation. Combining with the baseline, dividing by the batch count and using the polynomial bound on the number of types proves the theorem.

## Scope and checks

The comparison concerns finite persistence inside independent batches. Perfectly fixed wiring over an unlimited run permits amortized learning as discussed in [interpretation](interpretation.md). Arbitrary interaction, unknown Schmidt bases and mixed links would require other arguments. No gate complexity or memory lifetime is inferred. See the [finite checks](../verification/verify_repeated.py) and [prior work](../references/RELATED_WORK.md#repeated-deliveries).

[Scientific overview](README.md) · [Learning bridge](../learning/BRIDGE.md)
