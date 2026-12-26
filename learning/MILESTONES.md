# Thirty milestones

The map is independent of any learner's progress. Its first 13 milestones assemble the mathematical and operational background; the next 17 trace the result and its scope. The allocation reflects the need to understand both the classical matching information and collective quantum entanglement processing. See the single [educational anchor](ANCHOR.md) and the [bridge](BRIDGE.md).

## Phase I — Background and preliminaries

### M01 — Local physical slots

- **Central question:** What is actually held at each endpoint?
- **Understanding target:** Distinguish a local address (which qudit is in a slot) from a cross-endpoint pair identifier.
- **Dependencies and story role:** None; establish the physical objects before introducing their correlations.
- **Conceptual connection:** A tensor register may be individually addressable without its matching to another register being known.
- **Source pointers:** Watrous §2.1.2; [model](../science/model.md)

### M02 — Tensor products and dimensions

- **Central question:** How do many separately addressable qudits form a block?
- **Understanding target:** Explain why n qudits of local dimension d have block dimension d to the power n and why a bipartite block has the square of that dimension.
- **Dependencies and story role:** M01; assemble local slots into block registers.
- **Conceptual connection:** The dimension enters the maximally entangled state and the later trace-norm estimate.
- **Source pointers:** Watrous §§1.1.3, 2.1.2; [model](../science/model.md)

### M03 — Perfect Bell links

- **Central question:** What does a perfect maximally entangled link supply?
- **Understanding target:** Recognize an equal superposition of matching basis labels and identify its pure projector, local maximally mixed reductions and logarithmic entanglement capacity.
- **Dependencies and story role:** M01–M02; connect a single physical link to an entangled block.
- **Conceptual connection:** A tensor product of n perfect links has n log₂(d) ebits when labeled.
- **Source pointers:** Watrous §§2.1.2–3, 6.2.2; [model](../science/model.md)

### M04 — Mixtures reflect unavailable information

- **Central question:** What quantum state describes an unknown preparation label?
- **Understanding target:** Distinguish a pure state conditioned on its preparation from the density operator available without that label.
- **Dependencies and story role:** M03; move from a specified link assignment to an ensemble.
- **Conceptual connection:** Even though every realization contains perfect links, its average may have much less accessible entanglement.
- **Source pointers:** Watrous §2.1.2; [model](../science/model.md)

### M05 — Local reductions and joint structure

- **Central question:** Why does a locally mixed state not determine the shared entanglement?
- **Understanding target:** Explain how different global states can have identical local density operators, and how partial trace hides cross-register structure.
- **Dependencies and story role:** M02–M04; separate local and joint description.
- **Conceptual connection:** Endpoint slot quality alone does not identify which remote slot is correlated with it.
- **Source pointers:** Watrous §2.1.3; [model](../science/model.md)

### M06 — Classical probability and conditioning

- **Central question:** How does a helper message update a prior distribution?
- **Understanding target:** Read a joint probability, conditional distribution and marginal message probability; apply Bayes' rule and ignore zero-probability messages without losing trials.
- **Dependencies and story role:** M04; develop the classical description of the hidden label.
- **Conceptual connection:** A limited alphabet constrains the posterior even if its encoder uses random coins.
- **Source pointers:** Watrous §1.2.2; [converse](../science/converse.md)

### M07 — Permutation and cycle counting

- **Central question:** What does a permutation do to tensor-factor labels?
- **Understanding target:** Represent a relabeling as a bijection and a unitary, count cycles including fixed points, and compute a relative permutation.
- **Dependencies and story role:** M01–M02; connect permutations of slots to operators on states.
- **Conceptual connection:** Cycle structure records precisely which basis strings stay fixed after a permutation.
- **Source pointers:** Watrous §7.1; [model](../science/model.md)

### M08 — Matrix norms and purity

- **Central question:** What can a matrix norm reveal about how mixed a state is?
- **Understanding target:** Distinguish trace norm, operator norm and Hilbert–Schmidt norm; interpret state purity as squared Hilbert–Schmidt norm and relate trace to Hilbert–Schmidt norm via dimension.
- **Dependencies and story role:** M02–M05; introduce the inequalities used later.
- **Conceptual connection:** This converts overlap calculations into a norm bound applicable to arbitrary endpoint processing.
- **Source pointers:** Watrous §1.1.3; [converse](../science/converse.md)

### M09 — Partial transposition

- **Central question:** What does transposition on only Bob's subsystem accomplish?
- **Understanding target:** Define the operation on product operators and distinguish positivity from Hilbert–Schmidt invariance; understand why the norm can exceed one on entangled inputs.
- **Dependencies and story role:** M05, M08; introduce an entanglement-sensitive transformation.
- **Conceptual connection:** Partial transposition gives a quantity tied to distillation that can be bounded using purity.
- **Source pointers:** Watrous §6.2.3; [converse](../science/converse.md)

### M10 — LOCC as a physical restriction

- **Central question:** What may Alice and Bob do without a quantum link between labs?
- **Understanding target:** Distinguish arbitrary local channels and classical coordination from an arbitrary joint quantum gate; include measurement branches with their probabilities.
- **Dependencies and story role:** M01–M05, M09; specify the full class of decoders.
- **Conceptual connection:** LOCC preserves the monotonicity used by the converse while allowing sophisticated collective processing within each lab.
- **Source pointers:** Watrous §§2.2.1–2, 6.1.2; [model](../science/model.md)

### M11 — Pure-target fidelity

- **Central question:** How is closeness to the desired set of entangled pairs scored?
- **Understanding target:** Use overlap with a normalized maximally entangled target projector as squared fidelity, distinct from its root, and separate deterministic success from favorable conditional success.
- **Dependencies and story role:** M03–M04, M10; fix a score independent of decoder circuit details.
- **Conceptual connection:** The overlap supports an all-trial strong converse rather than a bound only for exact recovery.
- **Source pointers:** Watrous §3.2; [converse](../science/converse.md)

### M12 — Distillation and asymptotic rate

- **Central question:** What is a useful entanglement yield across many experiments?
- **Understanding target:** Relate target local dimension L to log₂(L) ebits and distinguish one-shot fidelity from asymptotic LOCC distillation with error tending to zero.
- **Dependencies and story role:** M03, M10–M11; reach the operational framework.
- **Conceptual connection:** Allowing collective decoding of independent blocks makes the rate question stronger than a single-pair recovery task.
- **Source pointers:** Watrous §6.2.2; [model](../science/model.md)

### M13 — Alphabet, entropy and the resource ledger

- **Central question:** What exactly is paid for: a message alphabet, average bit length, or the whole control plane?
- **Understanding target:** Differentiate a hard logarithmic alphabet budget, entropy and prefix-code expected length; state the supplied quantum inputs, permitted LOCC and helper restriction.
- **Dependencies and story role:** M06, M10–M12; synthesize the background into the project's operational model.
- **Conceptual connection:** The theorem isolates matching metadata, so it cannot be read as a universal hardware-rate bound.
- **Source pointers:** Watrous §§5.1, 5.2.1–2; [model](../science/model.md)

## Phase II — Narrative and innovation

### M14 — The hidden-matching ensemble

- **Central question:** How is a uniformly hidden correspondence represented mathematically?
- **Understanding target:** Write the ensemble as permuted maximally entangled block states rather than as independent noise on the individual pairs.
- **Dependencies and story role:** M02–M07, M13; establish the structured global input.
- **Conceptual connection:** The same physical links appear under every matching, but only shared metadata distinguishes the realizations.
- **Source pointers:** [model](../science/model.md); [bridge](BRIDGE.md)

### M15 — Classical messages as common flags

- **Central question:** How does a stochastic helper choice become part of the quantum information available to the endpoints?
- **Understanding target:** Write the conditional mixture and understand that common classical flags make a block-diagonal state whose branches retain their real probabilities.
- **Dependencies and story role:** M06, M13–M14; make classical assistance explicit.
- **Conceptual connection:** This representation includes both deterministic partitions and randomized encodings.
- **Source pointers:** [model](../science/model.md); [converse](../science/converse.md)

### M16 — The relative-permutation overlap

- **Central question:** Why are different matchings not generally distinguishable orthogonal states?
- **Understanding target:** Derive the overlap of two matched states from the trace of a tensor permutation; recognize that a string fixed by it is constant on each cycle.
- **Dependencies and story role:** M03, M07, M14; connect group geometry with physical states.
- **Conceptual connection:** The number of cycles determines the overlap, which is the input to the purity estimate.
- **Source pointers:** [converse](../science/converse.md); [bridge](BRIDGE.md)

### M17 — The posterior collision distribution

- **Central question:** Why compare two independent draws from the same conditional matching distribution?
- **Understanding target:** Form their relative-permutation distribution and derive its pointwise upper bound from the initial uniform prior and message probability.
- **Dependencies and story role:** M06, M15–M16; build the classical half of the converse.
- **Conceptual connection:** The bound is uniform in the helper encoder and does not rely on an identification protocol.
- **Source pointers:** [converse](../science/converse.md)

### M18 — Purity becomes a cycle moment

- **Central question:** How does uncertainty about matching enter a quantum matrix quantity?
- **Understanding target:** Express the conditional state's purity as the mean squared overlap of two posterior draws and hence as the mean of d raised to twice the relative cycle count, divided by the squared block dimension.
- **Dependencies and story role:** M04, M08, M16–M17; join the classical and quantum descriptions.
- **Conceptual connection:** This is an equality even when the mixture's component states are nonorthogonal.
- **Source pointers:** [converse](../science/converse.md)

### M19 — The uniform cycle generating function

- **Central question:** How can a sum over n! permutations be computed without enumerating them?
- **Understanding target:** Explain the insertion argument: the new slot either starts its own cycle or enters one of the existing cycle positions; derive the rising-factorial moment.
- **Dependencies and story role:** M07, M18; evaluate the reference moment in closed form.
- **Conceptual connection:** The resulting exact finite quantity lets the bound be optimized across parameter regimes.
- **Source pointers:** [converse](../science/converse.md)

### M20 — Moment interpolation

- **Central question:** Why introduce an auxiliary moment parameter larger than the physical dimension squared?
- **Understanding target:** Recognize the exponent between zero and one, apply Jensen's inequality to the larger cycle moment, and combine it with posterior domination.
- **Dependencies and story role:** M06, M17–M19; construct the decisive scalable estimate.
- **Conceptual connection:** The auxiliary scale is a proof parameter, not another physical system or resource.
- **Source pointers:** Watrous §1.2.1; [converse](../science/converse.md)

### M21 — From purity to partial-transpose trace norm

- **Central question:** How does the cycle-moment bound become an entanglement bound?
- **Understanding target:** Use Hilbert–Schmidt invariance of partial transpose and Cauchy–Schwarz over singular values to convert conditional purity into a bound on the trace norm.
- **Dependencies and story role:** M08–M09, M18–M20; transfer a classical-moment bound to a quantum monotone.
- **Conceptual connection:** The dimension factor cancels the inverse squared dimension from the overlap identity.
- **Source pointers:** [converse](../science/converse.md)

### M22 — Alphabet size rather than message uniformity

- **Central question:** How does the bound remain valid for uneven or randomized flags?
- **Understanding target:** Average the conditional trace-norm estimates with the actual message probabilities and bound the resulting concave power sum using the number of available labels.
- **Dependencies and story role:** M06, M13, M15, M21; price the message alphabet.
- **Conceptual connection:** Uniform messages maximize this power sum; no assumption that the actual helper uses them uniformly is needed.
- **Source pointers:** [converse](../science/converse.md)

### M23 — Arbitrary-LOCC strong converse

- **Central question:** Why can no deterministic local protocol evade the bound by a clever circuit?
- **Understanding target:** Combine monotonicity of partial-transpose trace norm under deterministic LOCC with the target projector's partial-transpose operator norm to get a fidelity ceiling.
- **Dependencies and story role:** M09–M12, M22; complete the finite universal converse.
- **Conceptual connection:** All branches, including failures, contribute to the score; the statement is not confined to protocols that identify pairs.
- **Source pointers:** [converse](../science/converse.md)

### M24 — Disclosure as an attaining method

- **Central question:** How can a simple helper message always guarantee exact Bell links?
- **Understanding target:** Specify k fixed Alice slots, count their ordered distinct Bob mates, and show that disclosure enables pure, exactly identified pairs on every trial.
- **Dependencies and story role:** M01, M03, M07, M13–M15; construct the explicit lower bound.
- **Conceptual connection:** The falling-factorial alphabet counts only the paid message; ordinary local relabeling need not identify the rest.
- **Source pointers:** [achievability](../science/achievability.md)

### M25 — The four-pair worked case

- **Central question:** What can the finite result say about four supplied qubit pairs and a two-bit helper flag?
- **Understanding target:** Calculate the moment for z=4 and n=4, interpret the fidelity cap for four output pairs, and contrast it with the guaranteed exact recovery of one pair.
- **Dependencies and story role:** M19–M24; test the full chain on an inspectable instance.
- **Conceptual connection:** The finite upper and lower results are honest bounds and need not coincide.
- **Source pointers:** [bridge](BRIDGE.md); [verification](../verification/README.md)

### M26 — Joint metadata across independent blocks

- **Central question:** Could a helper or decoder outperform the converse by combining multiple blocks?
- **Understanding target:** Extend the permutation group and cycle exponent to independently sampled blocks, identify product factorization of the reference moment, and track the total flag alphabet.
- **Dependencies and story role:** M12, M17–M23; close the regularization loophole.
- **Conceptual connection:** The multi-block statement is why the upper bound also constrains asymptotic collective distillation.
- **Source pointers:** [converse](../science/converse.md)

### M27 — The extensive-rate law

- **Central question:** How many metadata bits are necessary to recover a nonzero fraction of the input entanglement?
- **Understanding target:** Choose the moment parameter n, compare the asymptotic converse with partial disclosure, and explain the matching limiting fraction and exponential fidelity decay above it.
- **Dependencies and story role:** M20–M24, M26; synthesize the principal result.
- **Conceptual connection:** The leading cost is n log₂(n) bits, not merely a constant number per link, under fresh uniform matching.
- **Source pointers:** [converse](../science/converse.md); [achievability](../science/achievability.md)

### M28 — Linear and smaller budgets

- **Central question:** What useful entanglement may remain when the metadata budget is much smaller than n log₂(n)?
- **Understanding target:** Understand why choosing a smaller moment parameter can improve subextensive bounds, distinguish the sharp linear-budget coefficient from generic finite inequalities, and identify what is inherited about the no-message endpoint. For [noisy pairs](../science/noisy.md), explain how a two-link swap bounds all single-address functions and why the unannounced state still has to be charged.
- **Dependencies and story role:** M19–M20, M24, M27; interpret the low-resource regime.
- **Conceptual connection:** Track ebits per batch separately from ebits per link. Compare the [two four-message rules](BRIDGE.md#one-address-in-sixteen-slots) and explain how pooling changes the possible yield.
- **Source pointers:** [refinements](../science/refinements.md); [related work](../references/RELATED_WORK.md)

### M29 — From fresh matchings to repeated deliveries

- **Central question:** When can a slot reveal which association to request?
- **Understanding target:** Derive the rank left by a Schmidt count and compare blind disclosure with a paid type mask. Distinguish hard alphabet and expected-length guarantees, uniform and biased matching, fresh and persistent permutations, and pre-LOCC versus interactive helper assistance. Compare a hidden association with one-bit advice about a later disclosed routing demand; derive the two-cell Gram objective for the latter's zero-qubit case.
- **Dependencies and story role:** M13, M17, M23, M26–M28; expose where the proof's premises matter.
- **Conceptual connection:** The [three-use example](BRIDGE.md#which-mates-should-alice-request) separates the value of a mate from the entanglement in that slot.
- **Source pointers:** [refinements](../science/refinements.md); [interpretation](../science/interpretation.md); [delayed-advice sister](../science/delayed-advice.md) · [type feedback](../science/repeated-links.md)

### M30 — The whole scientific story

- **Central question:** Why can a limited reply change the yield even though both directions cost bits?
- **Understanding target:** Reconstruct the prefix entropy bound, its three-slot correction and the Gaussian gain at half budget in the [repeated-link law](../science/repeated-links.md). Connect the physical model, posterior cycle moment, finite fidelity converse, matching disclosure, independent blocks and resource boundaries into one causal explanation; credit inherited endpoints without overstating novelty. Explain why the sister's exact projective-Pauli optimum and unrestricted fidelity interval do not determine this project's distillation rate.
- **Dependencies and story role:** M14–M29; complete the narrative synthesis.
- **Conceptual connection:** Metadata is a priced classical control-plane resource that can limit usable entanglement even with ideal quantum links and unrestricted local processing.
- **Source pointers:** [model](../science/model.md); [interpretation](../science/interpretation.md); [related work](../references/RELATED_WORK.md)

[Learning route](README.md) · [Educational anchor](ANCHOR.md) · [Worked bridge](BRIDGE.md) · [Scientific account](../science/README.md)
