# Educational anchor

**John Watrous, *The Theory of Quantum Information*. Cambridge University Press, 2018.** The author's [book page](https://cs.uwaterloo.ca/~watrous/TQI/) provides a freely accessible pre-publication manuscript organized by chapter, alongside information about the published edition. Section numbers below follow that manuscript.

The book is chosen because it treats states and channels, mathematical norms, LOCC, entanglement manipulation, partial transposition, and permutation invariance in a unified finite-dimensional framework. No entire chapter assignment is required before using the bridge.

| Relevant sections | Concepts used here | Connection to the project |
| --- | --- | --- |
| §1.1.3, operator decompositions and norms; §1.2.1–2, analysis, convexity and probability | Singular values, trace and Hilbert–Schmidt norms, concavity, averaging over a finite distribution | [Conditional moment and norm bound](../science/converse.md) |
| §2.1.2–3, states and reductions; §2.2.1–2, quantum channels | Density operators, tensor registers, partial trace, completely positive trace-preserving maps | [Model](../science/model.md) |
| §3.2, fidelity | Distinguishing pure-target fidelity from an amplitude | [Worked example](BRIDGE.md) and [converse](../science/converse.md) |
| §5.1 and §5.2.1–2, classical and quantum entropy | Classical message entropy, von Neumann entropy, conditional information | [Refinements](../science/refinements.md) |
| §6.1.2, separable maps and LOCC; §6.2.2–3, distillation and partial transposition | Local operations, two-way communication, distillable entanglement, partial transpose | [Converse](../science/converse.md) and [achievability](../science/achievability.md) |
| §7.1, permutation-invariant vectors and operators | Tensor-power permutation action and symmetry | [Matching-state model](../science/model.md) and [proof](../science/converse.md); [six-permutation sister geometry](../science/delayed-advice.md) |

## Notation bridge

- Watrous's finite-dimensional complex spaces correspond to the project registers Alice and Bob. Each register has $`\mathcal{H}=(\mathbb{C}^{d})^{\otimes n}`$ of dimension $`D=d^n`$.
- We use the usual Dirac notation for vectors and projectors; transposition on Bob's system is written $`\Gamma`$ or $`T_B`$.
- We count entanglement in ebits and take logarithms base two, unless a different base is explicitly shown. A maximally entangled pair of local dimension $`d`$ carries $`\log_2 d`$ ebits.
- If the ideal output is a normalized pure maximally entangled vector, this project scores the overlap with its corresponding rank-one projector. This is the **squared** fidelity convention relative to a root-fidelity definition.

For the sister comparison, the same operator-norm and fidelity vocabulary (§§1.1.3, 3.2), with states and measurements (§2), separates the spectral target-fidelity optimization from a hidden-mixture purity bound.

The anchor supplies the background mathematical objects and operational theory. The repository derives the conditioned permutation overlap, the cycle generating function, the finite classical-alphabet converse and its asymptotic saturation. Further research attribution is kept in [Related work](../references/RELATED_WORK.md).

[Learning route](README.md) · [Milestones](MILESTONES.md) · [Worked bridge](BRIDGE.md)
