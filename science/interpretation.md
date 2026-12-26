# What the matching metadata law means

## Physical interpretation and scope

A supply of physical Bell links and a supply of usable end-to-end Bell links are different resources when the endpoint association is uncertain. An ideal network may have already delivered $`n`$ entangled pairs to two endpoints, but if the local memory addresses at the two ends are not matched, the endpoints instead see a mixture over matchings. The additional information we price is a message from a controller who knows which slots belong together.

This is an idealized model of lost or delayed pair-identification metadata, motivated by the separation of classical control information and quantum data. [RFC 9340, *Architectural Principles for a Quantum Internet*, Sections 5.1 and 5.2](https://www.rfc-editor.org/rfc/rfc9340.html#section-5.1) discusses pair identifiers, associating these identifiers with locally stored qubits, and classical control traffic that is distinct from the delivered quantum systems. It is an operational motivation, not an assertion that deployed or proposed networks necessarily scramble the matching uniformly.

The intrinsic result is that recovering any fixed positive fraction of the physical entanglement requires order $`n\log_2 n`$ bits of matching metadata in this model, even though just $`n\log_2 d`$ ebits are supplied. When $`d`$ is fixed and the helper has only $`cn+o(n)`$ bits, the sharp recovered entanglement is $`(c+o(1))n\log_2 d/\log_2 n`$ ebits per block. The label-based constructive protocol needs only a message specifying the mates of selected slots, local address selection and ordinary endpoint processing. The converse permits unrestricted collective LOCC on all endpoint systems, not just address-by-address recovery. It already counts any matching knowledge the endpoints manage to infer by sacrificing or jointly processing their entanglement.

The resource accounting is deliberately narrow:

- $`n`$ ideal physical qudit Bell links are furnished per block; their creation is not cost-free in reality.
- Local slot addresses are known and individually controllable, but the cross-endpoint match is freshly hidden. No timing, heralding identifiers or side reference supply additional matching information.
- The helper knows the match and sends a classical pre-LOCC flag. The same flag can be given to both endpoints; its alphabet size, not the cost of disseminating two physical copies of a classical message, is charged. The helper supplies no quantum systems or entanglement.
- Endpoint gates, coherent storage, classical computation, and endpoint-to-endpoint LOCC are ideal and unpriced. The theorem is a converse on the separate matching-control resource, not an analysis of network latency, physical storage lifetime, errors, or full end-to-end throughput.

Thus if a network preserves order, attaches reliable identifiers at generation, or uses known deterministic routing, there is a different prior on the associations or no hidden matching at all. The theorem does not impose this cost on that network. It also does not cover a helper exchanging messages during adaptive endpoint measurements. Pre-announcement is important in the proof: conditioned on the flag, the quantum input is the corresponding mixture of unaltered permutation states. A general interactive helper transcript need not admit that reduction.

## Raw matching labels versus quantum information about the labels

The full matching record has entropy $`\log_2(n!)=n\log_2 n-O(n)`$ bits under the uniform prior. It is tempting to identify that quantity with the amount of distinct quantum information encoded in the ensemble, but they are very different.

Let $`\Pi`$ be the classical record and $`\rho_0`$ the untagged average of the pure permutation-indexed states on $`AB`$. The Holevo information of the record in the joint quantum systems is

```math
I(\Pi:AB)=S(\rho_0)\leq\log_2(d^{2n})=2n\log_2 d.
```

This is at most linear in $`n`$ for fixed $`d`$, while the raw matching entropy is superlinear. The difference is possible because many permutation-indexed pure states are not mutually orthogonal. A measurement of the physical Bell systems does not directly read the classical matching record. The new rate law concerns the available size of an actual classical helper message and its power to recover usable entanglement. It does not price the Holevo information or claim that all classical labels can be inferred from the physical states.

This distinction is particularly important in comparing the result with Eisert et al. below: their mutual-information comparison accounts for classical information correlated with the quantum ensemble, whereas the present theorem constrains the helper's raw message alphabet, including choices of stochastic rather than deterministic messages.

## Fresh matchings versus persistent unknown routing

There is a direct counterexample to using the fresh-matching converse for a fixed unknown permutation that persists over time. Suppose every new block contains ideal Bell links in the *same* pairing, with no helper messages. Use $`s`$ blocks for probing: each endpoint measures every local qudit in the computational basis and records the outcomes for that local slot across the $`s`$ blocks. For each Alice slot this produces a random length-$`s`$ signature, identical to the signature of its actual Bob mate.

Signatures of distinct underlying pairs are independent and uniform in a set of size $`d^s`$. A union bound gives

```math
\Pr(\text{a signature collision})\leq\frac{n(n-1)}{2d^s}.
```

After ordinary endpoint communication, unique signatures reveal the entire matching. To achieve failure probability at most $`\delta\in(0,1)`$, it is sufficient to sacrifice

```math
s=\left\lceil\log_d\left(\frac{n(n-1)}{2\delta}\right)\right\rceil
```

blocks for $`n\geq2`$. Whenever matching inference succeeds, all subsequent blocks can be decoded by reordering local slots without helper metadata. These sacrificed blocks must be counted. For a fixed $`n`$ and a long run with one persistent permutation, the overhead can be made negligible compared with the remaining recovered entanglement, with failure tending to zero by choosing $`s`$ to grow slowly. The protocol fails as a way to learn a new independent matching from earlier blocks. Fresh independence (or the explicit joint min-entropy condition in [the refinements](refinements.md)) is an essential hypothesis, not just a preferred analytical simplification.

[Repeated deliveries](repeated-links.md) address the intermediate case where the pairing lasts for a known number of transmissions and is redrawn across batches. Local concentration lets the parties decide which associations to request without reconstructing the entire permutation. The reverse message is charged in the same budget as the helper's reply.

## Coarse advance advice versus missing association

The [joint delayed-routing study](delayed-advice.md) is a useful contrast: the Bell links are already labeled, but a hub does not yet know which matching it will be asked to create. A binary test of one future mate may guide coherent compression before the entire request arrives. That changes the finite whole-product fidelity frontier even though one bit cannot identify an arbitrary mate among three slots. The shared cycle geometry does not equate the two tasks: the original hidden-association model permits collective endpoint LOCC, supplies no later helper disclosure and concerns the distillation rate.

## Relationship to previous quantum-information results

- **Known exactly hidden matching:** J. Eisert, T. Felbinger, P. Papadopoulos, M. B. Plenio and M. Wilkens, [*Classical Information and Distillable Entanglement*](https://arxiv.org/abs/quant-ph/9907021), PRL **84**, 1611 (2000). Their random particle-order example already treats the ideal, completely unrecorded endpoint for qubit Bell pairs. Equation (19) gives exact distillable entanglement for the mixed state through its spin decomposition and compares lost distillable entanglement with lost mutual information. The zero-flag endpoint and the Schur-representation mechanism are credited prior work. The new question is how much arbitrary limited *raw* helper metadata suffices, with a converse covering every classical flag and unrestricted endpoint LOCC, and a constructive leading coefficient.
- **Permutation superselection:** S. D. Bartlett and H. M. Wiseman, [*Entanglement constrained by superselection rules*](https://doi.org/10.1103/PhysRevLett.91.097903), PRL **91**, 097903 (2003), establishes vanishing entanglement per member of an ensemble under a permutation superselection rule. S. J. Jones, H. M. Wiseman, S. D. Bartlett, J. A. Vaccaro and D. T. Pope, [*Entanglement and Symmetry: A Case Study in Superselection Rules, Reference Frames, and Beyond*](https://arxiv.org/abs/quant-ph/0608056), PRA **74**, 062313 (2006), studies logarithmic accessible entanglement, permutation reference frames and activation of otherwise inaccessible entanglement. These analyses supply important context for what is accessible without a reference. Here the endpoint parties are allowed to address all slots and use arbitrary joint local operations; the state has an unknown actual association rather than being subjected to an assumed restriction to symmetric endpoint operations. The helper's bounded classical flag supplies partial association information, rather than a quantum reference state. The present contribution is not that a missing permutation reference reduces accessible entanglement, but the quantitative hard- and entropy-budget law for this particular supplied-state task.
- **Network metadata:** RFC 9340 identifies the necessity of relating pair identifiers to individual qubits and distinguishes classical control from the quantum data plane. The hidden-matching model isolates one resource in that setting; no network-standard throughput or engineering specification is derived.

In summary, unknown order is an old and scientifically relevant obstruction. The partial-information result prices the controller's actual communication and tells how much of the supplied physical entanglement can be recovered despite that obstruction. Exact optimal finite-size protocols at arbitrary budgets, the sharp coefficient for every polynomially sublinear budget, general interactive metadata delivery beyond type requests, and general noise or memory decay remain open here. The [noisy matching theorem](noisy.md) treats specific phase and replacement probabilities with a separate hard alphabet for each batch.
