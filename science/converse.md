# Converse from permutation cycle moments

This proof bounds the recoverable entanglement for arbitrary classical flag encodings and collective endpoint decoding. It uses the cycle structure of relative matchings rather than requiring the decoder to identify individual links.

## Finite theorem

Use the [model and fidelity convention](model.md). For real $`z\geq d^2`$ define

```math
C_n(z)=\frac{z(z+1)\cdots(z+n-1)}{n!}.
```

For $`B`$ independent uniform hidden matchings, every flag with at most $`K_B`$ outcomes, and every target dimension $`L`$, we have

```math
\boxed{F^*(n,d,B,K_B,L)
\leq \min\left\{1,\frac{[K_B C_n(z)^B]^{\log_z d}}{L}\right\}.}
```

The inequality is valid for every such $`z`$; one may minimize the right-hand side. No restriction is imposed on the form or adaptivity of the endpoint LOCC, other than the helper flag being supplied before that processing. The total quantum supply gives the additional elementary bound $`F^*\leq\min\{1,d^{nB}/L\}`$.

For $`\log_2 K_B\leq Bb`$, the finite theorem implies

```math
D_n(b)\leq
\min\left\{n\log_2 d,\ \inf_{z\geq d^2}
\frac{\log_2 d}{\log_2 z}\left[b+\log_2 C_n(z)\right]\right\}.
```

This bound does not assume independent per-block flags and is therefore already valid for joint helper coding across arbitrarily many blocks. We prove the finite theorem below.

## 1. Pair-state overlaps are set by cycles

Write $`G=S_n^B`$, $`D=d^{nB}`$ for the local quantum dimension, and let $`c(g)`$ be the sum of the numbers of cycles of the $`B`$ permutations composing $`g\in G`$ (including fixed points). The permutation matrices form a representation of $`G`$. Their traces are $`d^{c(g)}`$: a computational-basis string contributes to the trace exactly when it is constant on each cycle.

The identity $`\langle\Phi_D|(I\otimes U)|\Phi_D\rangle=\mathrm{Tr}(U)/D`$ gives

```math
|\langle\Psi_g|\Psi_h\rangle|^2
=\frac{|\mathrm{Tr}(P_g^\dagger P_h)|^2}{D^2}
=\frac{d^{2c(g^{-1}h)}}{D^2}.
```

All entangled states have the same local maximally mixed reductions, but their overlaps vary precisely with the number of cycles of the relative permutation.

## 2. A small flag cannot concentrate relative matchings arbitrarily

For a flag value $`m`$ of positive probability $`p_m`$, let $`r_m(g)=p(g\mid m)`$ be the posterior distribution. Bayes' rule and uniformity over $`G`$ give

```math
r_m(g)=\frac{p(m\mid g)}{|G|p_m}\leq\frac{1}{|G|p_m}.
```

Consider two independent draws $`g,h`$ from this posterior and let their relative permutation $`k=g^{-1}h`$ have distribution $`q_m`$. Then

```math
q_m(k)=\sum_{g\in G}r_m(g)r_m(gk)
\leq\frac{1}{|G|p_m}\sum_{g\in G}r_m(g)
=\frac{1}{|G|p_m}.
```

This statement holds for every randomized encoding, with no requirement that $`m`$ identify a subset or coset exactly. It also holds for joint flags across all $`B`$ matchings. It is the resource-sensitive step of the converse: a rare flag may tightly concentrate its posterior, but its probability is then small.

The density operator conditioned on $`m`$ is $`\rho_m=\sum_g r_m(g)|\Psi_g\rangle\langle\Psi_g|`$. Using the overlap identity,

```math
D^2\,\mathrm{Tr}(\rho_m^2)=\sum_{k\in G}q_m(k)d^{2c(k)}.
```

Thus conditional quantum purity is exactly a classical cycle moment under the relative-posterior law.

## 3. Uniform cycle generating function

For a single uniform permutation on $`n`$ symbols,

```math
\frac1{n!}\sum_{g\in S_n} z^{c(g)}=C_n(z).
```

To see this, start with the unique permutation on one symbol, with weight $`z`$. Inserting a new symbol into an existing permutation either adds a one-cycle, which multiplies the weight by $`z`$, or inserts it directly after one of the $`n-1`$ existing symbols in a cycle, which leaves the number of cycles unchanged. Every permutation on $`n`$ symbols is obtained uniquely by one of these choices. Thus the unnormalized generating function obeys the recurrence $`f_n(z)=(z+n-1)f_{n-1}(z)`$, with $`f_1(z)=z`$. Its normalized value is the rising product above, valid for real as well as integer $`z`$.

Across the uniform product group $`G`$, the moment factorizes:

```math
\frac1{|G|}\sum_{k\in G}z^{c(k)}=C_n(z)^B.
```

The posterior density bound from step 2 therefore gives

```math
\sum_k q_m(k) z^{c(k)}\leq\frac{C_n(z)^B}{p_m}.
```

For $`z\geq d^2`$, let $`a=2\log_z d`$, so $`0\lt a\leq1`$. Concavity of $`x^a`$ on the positive half-line yields

```math
\begin{aligned}
D^2\,\mathrm{Tr}(\rho_m^2)
&=\sum_k q_m(k)\left(z^{c(k)}\right)^a\\
&\leq\left(\sum_k q_m(k)z^{c(k)}\right)^a\\
&\leq\left(\frac{C_n(z)^B}{p_m}\right)^a.
\end{aligned}
```

This is why the auxiliary parameter is constrained to $`z\geq d^2`$; replacing it with an arbitrary smaller value would invalidate the Jensen step.

## 4. Convert conditional purity into a bipartite entanglement bound

Let $`\Gamma`$ denote partial transpose on Bob's quantum register in a fixed local basis. Partial transpose preserves the Hilbert–Schmidt norm, and for an operator on a $`D^2`$-dimensional space its trace norm is at most $`D`$ times its Hilbert–Schmidt norm. Consequently,

```math
\begin{aligned}
\|\rho_m^\Gamma\|_1
&\leq D\|\rho_m^\Gamma\|_2
=D\sqrt{\mathrm{Tr}(\rho_m^2)}\\
&\leq \left(\frac{C_n(z)^B}{p_m}\right)^{\log_z d}.
\end{aligned}
```

Include the helper flag as an identical local classical register at both endpoints. Their actual joint state before their LOCC is

```math
\omega=\sum_m p_m\,|m\rangle\langle m|_{M_A}
\otimes |m\rangle\langle m|_{M_B}\otimes\rho_m.
```

The flag blocks remain orthogonal under partial transpose (now on Bob's entire laboratory). They add at the trace-norm level, not after taking a logarithm. With $`r=\log_z d\leq1/2`$,

```math
\begin{aligned}
\|\omega^\Gamma\|_1
&=\sum_m p_m\|\rho_m^\Gamma\|_1\\
&\leq C_n(z)^{Br}\sum_m p_m^{1-r}\\
&\leq C_n(z)^{Br}K_B^r.
\end{aligned}
```

The last line is concavity of $`x^{1-r}`$, using at most $`K_B`$ nonzero probabilities summing to one. It handles very unbalanced flags as well as equiprobable ones. This is a bound on the complete flagged state, not an average conditional log-negativity, and so it remains useful for an all-trial output fidelity.

## 5. Strong converse for all-trial singlet overlap

A deterministic LOCC channel $`\Lambda`$ cannot increase the trace norm after partial transpose. For example, a trace-preserving separable operation has product Kraus operators $`A_i\otimes B_i`$; conjugating its action by partial transpositions gives a completely positive trace-preserving map with Kraus operators $`A_i\otimes\overline{B_i}`$. Trace norm on Hermitian inputs contracts under such a map. Deterministic LOCC is contained in this class (and the inequality persists under limits). Local product ancillas and discarded local systems do not invalidate it.

Write $`\sigma=\Lambda(\omega)`$ for an arbitrary completed decoder. For the target projector $`\Phi_L=|\Phi_L\rangle\langle\Phi_L|`$, its partial transpose equals the swap operator divided by $`L`$. In particular, $`\|\Phi_L^\Gamma\|_\infty=1/L`$. Hölder's trace inequality then gives

```math
\begin{aligned}
F&=\mathrm{Tr}(\Phi_L\sigma)
=\mathrm{Tr}(\Phi_L^\Gamma\sigma^\Gamma)\\
&\leq \frac{\|\sigma^\Gamma\|_1}{L}
\leq \frac{\|\omega^\Gamma\|_1}{L}
\leq \frac{[K_B C_n(z)^B]^{\log_z d}}{L}.
\end{aligned}
```

No postselection was used. This proves the finite theorem and, together with the trivial bound $`F\leq 1`$, establishes its stated form. The total-supply bound also follows by applying the same reasoning before hiding any matching: each fully flagged pure state has partial-transpose norm $`D`$.

The quantitative force of this result extends beyond an entanglement monotone evaluated at the input. Set $`\log_2 K_B\leq Bb`$ and $`\log_2 L_B=BR+o(B)`$. Whenever a value of $`z`$ satisfies

```math
R\gt \frac{\log_2 d}{\log_2 z}[b+\log_2 C_n(z)],
```

the fidelity is exponentially small in $`B`$. Hence allowing more independent batches, joint helper encoding, and arbitrarily complex two-way LOCC cannot evade the rate bound. The [asymptotic consequences and explicit recovery method](achievability.md) follow from particular choices of $`z`$ and simple matching labels.
