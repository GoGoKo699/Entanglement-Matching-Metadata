# Model and resource question

When a network delivers many entangled links asynchronously, the two remote memories must agree on which stored qubit belongs to which pair. A classical pair identifier or ordering record can supply this association. The model below isolates the cost of this information: it grants ideal entanglement, noiseless local control and otherwise unrestricted endpoint processing, but removes the association between the two lists of quantum systems.

We ask how much entanglement the endpoints can actually distill when a helper possesses the complete association but can communicate only a bounded classical message. We distinguish the number of physical links supplied from the entanglement operationally accessible without their full labels.

## Hidden matching

Fix integers $`d\geq 2`$ and $`n\geq 1`$. Alice has $`n`$ separately addressed $`d`$-dimensional systems $`A_1,\ldots,A_n`$; Bob has another list $`B_1,\ldots,B_n`$. The local slot addresses are known, not their correspondence. The source initially supplies $`n`$ ideal maximally entangled pairs. Define the normalized Bell state and its product as

```math
|\Phi_d\rangle=\frac{1}{\sqrt d}\sum_{j=0}^{d-1}|j\rangle|j\rangle,
\qquad
|\Phi_{d^n}\rangle=|\Phi_d\rangle^{\otimes n}.
```

Let $`P_\pi`$ be the unitary representation of a permutation $`\pi\in S_n`$ that moves Bob's tensor factor at slot $`i`$ to slot $`\pi(i)`$. The supplied state, conditional on the realized matching, is

```math
|\Psi_\pi\rangle=(I\otimes P_\pi)|\Phi_{d^n}\rangle.
```

In particular, $`A_i`$ is entangled with $`B_{\pi(i)}`$. Matching $`\pi`$ is uniformly distributed over $`S_n`$. Its value is not revealed by local slot labels, arrival-time information, other signals or extra quantum systems. Both local reduced quantum states are maximally mixed, independently of the matching. The two endpoints can nevertheless make arbitrary joint measurements within their own laboratories.

## Helper and collective processing

Charlie possesses a classical record of $`\pi`$. He sends one classical flag $`M`$ through a conditional distribution $`p(m\mid\pi)`$. Private randomization is allowed. Its alphabet has at most $`K`$ values, so the hard communication budget is $`b=\log_2 K`$ bits. For an integer bit budget one can use $`K=2^b`$; counting distinct possible messages also treats non-power-of-two alphabets exactly. The flag is available identically to both endpoints; counting one common message only makes the model more generous than charging two separate transmissions.

Charlie sends the flag **before** the endpoints process the delivered quantum states. Afterward Alice and Bob may perform unlimited local operations and classical communication (LOCC), in either direction and with arbitrary local memory, gates, ancillas in product states and measurements. Their own communication is not charged to the helper. No further information about the matching can reach them from Charlie. No extra entanglement is supplied.

The constructive protocol in [Achievability](achievability.md) uses explicit partial pair identifiers. The [Converse](converse.md) allows *every* helper encoding and every LOCC decoder in this model; in particular, it does not assume a decoder that first reconstructs a matching, or one that processes each originally entangled pair individually.

## Multiple blocks

For $`B`$ independent batches, the hidden variable is $`\boldsymbol{\pi}=(\pi_1,\ldots,\pi_B)`$, uniformly distributed on $`G=S_n^B`$. The supplied state is the product $`|\Psi_{\boldsymbol{\pi}}\rangle=\bigotimes_{j=1}^B|\Psi_{\pi_j}\rangle`$ with local quantum dimensions $`d^{nB}`$. Charlie may encode all $`B`$ matchings jointly in one flag with alphabet at most $`K_B`$. Alice and Bob may process all the batches collectively. Under a per-batch budget of $`b`$ bits, we require

```math
\log_2 K_B\leq B b.
```

This arbitrary joint encoding and collective decoding are part of the converse, not extra assumptions needed for its achievability.

## Operational output

The endpoints must produce a state $`\sigma`$ on fixed $`L`$-dimensional output registers, with target $`|\Phi_L\rangle`$. We score the singlet overlap

```math
F=\langle\Phi_L|\sigma|\Phi_L\rangle.
```

This convention is the squared pure-state fidelity. It is evaluated on the unconditional output, after averaging over all matchings, flags and protocol branches. A declared failure does not eliminate its trial from the score. A protocol that sometimes declares success may fill its failure branches with an arbitrary product output; a success-only overlap multiplied by its success probability is at most the unconditional overlap of such a completed protocol.

Let $`F^*(n,d,B,K_B,L)`$ be the supremum of this score over the allowed protocols. The regularized recoverable entanglement rate per batch is

```math
D_n(b)=\sup\left\{R:\ \exists\ \text{allowed protocols for }B\to\infty,
\quad \frac{\log_2 L_B}{B}\to R,\quad F_B\to1\right\}.
```

Here $`R`$ is in ebits, not in physical pairs, and the allowed protocols obey the hard per-batch budget above. The target may be a maximally entangled state of any integer dimension; its entanglement is $`\log_2 L_B`$ ebits. In particular, one identified $`d`$-dimensional pair supplies $`\log_2 d`$ ebits. No protocol can exceed the total supplied $`n\log_2 d`$ ebits per batch.

## What is and is not charged

- **Quantum supply:** exactly $`nB`$ physical $`d`$-level Bell links, whose association is unknown at the endpoints.
- **Classical metadata:** the helper's entire flag, with alphabet size at most $`K_B`$. No message is inferred from its arrival time or an uncounted side channel.
- **Free in this model:** local quantum storage, computation and ordinary communication between the two endpoints. Their joint decoding can infer whatever it can from the given states and message.
- **Excluded:** entangled ancillary links, known matching tags already attached to the states, interactive queries of a still-present helper during decoding, and a persistent matching shared by repeated batches. In the last case, a record sent once could be amortized over future batches, so the independent-matching assumption matters.

This is an information-resource result for a deliberately favorable network model. It neither establishes a universal classical overhead for networks with coordinated ordering nor estimates hardware rates, latency or gate complexity. It instead asks whether collective quantum processing can compensate, even ideally, for a missing association record.

The fixed-dimension asymptotic results in [Achievability](achievability.md) answer precisely this question. The finite bound in [Converse](converse.md) holds for arbitrary $`n,d,B`$.

For a pairing shared by a finite train of deliveries, see [the repeated-link model](repeated-links.md#two-experiments). It holds the pairing fixed within each train, redraws it between trains, and separately prices a return message after measuring Schmidt counts. The exclusions above apply to the original single-delivery problem.

The [noisy matching experiment](noisy.md) changes two assumptions together. Each pair passes through a specified noisy channel and each batch has its own hard message alphabet. The endpoint operations and all-trial overlap stay the same.
