# Weighted automata sequence kernel: prior-art screen

## Status

- **Date:** 2026-12-05.
- **Sources:** Slimane Bellaouar, Hadda Cherroun, Attia Nehar, and Djelloul
  Ziadi, “Weighted Automata Sequence Kernel,” *Proceedings of the 9th
  International Conference on Machine Learning and Computing* (ICMLC 2017),
  48–55, [DOI: 10.1145/3055635.3056637](https://doi.org/10.1145/3055635.3056637);
  and “Weighted automata sequence kernel: Unification and generalization,”
  *Knowledge-Based Systems* 212 (2021), article 106654,
  [DOI: 10.1016/j.knosys.2020.106654](https://doi.org/10.1016/j.knosys.2020.106654).
- **Access:** The official ACM and Elsevier publisher records and abstracts
  were inspected. The complete articles were not available. A public
  pre-proof preview returned corrupted placeholder text, so it was not used
  as full-text evidence. Formula-level PSD conditions, assumptions, and
  complexity details therefore remain unverified.
- **Disposition:** Direct prior art for automata-based string sequence
  kernel computation at the abstracted framework level. No complete-model
  equivalence to a causal recurrent KSKBL learner is established.
- **Candidate status:** K0–K13 unchanged; no K14 was opened.
- **Human review:** Pending. This screen is not an originality certification.

## Contribution reported by the publisher

The 2021 journal article describes itself as a formal, proof-supported
extension of the authors' earlier weighted-automata sequence-kernel
framework. Its publisher abstract describes representing a string's mapping
to a high-dimensional feature space as a formal power series realized by a
weighted automaton that represents subsequences. It computes a kernel
between two strings through the behavior of an intersection weighted
automaton. The paper reports a forward-lookup intersection technique
intended to avoid unsuccessful epsilon paths, relates the framework to
several common sequence kernels, and generalizes it to sequence multisets.

The 2017 conference abstract already reports the weighted-automata sequence
kernel framework, intersection automaton evaluation, a forward-lookup
technique, and relations to common sequence kernels. The journal article is
therefore not the first appearance of this core framework.

This is evidence that weighted-automaton constructions for sequence-kernel
features and pairwise sequence-kernel evaluation are established. Because
the complete equations were unavailable, this review does not independently
verify which parameter conditions guarantee positive definiteness, the exact
feature weighting, or the article's complexity statements.

## Finite-rank realization boundary

The classical Carlyle–Paz/Fliess theorem gives a stronger algebraic result
than the publisher abstracts summarized above: for a scalar function on
finite strings, finite Hankel rank is equivalent to an exact finite-dimensional
weighted-automaton realization, and the rank is the minimum state dimension.
An affine feature state with a symbol-specific update and linear readout
homogenizes to this form. Thus finite-rank exact prefix-state closure is
already within linear realization theory. A residual-function argument
extends this algebraic statement to an arbitrary token set, although it does
not guarantee regularity or efficient parameterization of token-indexed
matrices. Petreczky et al. (2017) independently give Hankel-rank minimal
realization results for LPV systems with affine dependence on continuous
scheduling variables. Neither result supplies a positive-definite kernel, a
KSKBL learning objective, or equivalence to a nonlinear sequence learner.
The derivation, assumptions, and scope are in
FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md.

## Comparison boundary for KSKBL

The reported domain is a pair of finite strings and the reported computation
is their sequence-kernel value. The abstracts do not specify a trainable
next-observation objective, a fixed-width causal state carried between input
steps, a state-reset protocol, or an inference-time prediction readout. It
also does not establish whether its automata representation can be updated
with memory bounded independently of string length. These properties must
not be inferred from the words “weighted automaton” or “kernel.”

Accordingly, an automata-intersection sequence-kernel evaluator or a
subsequence-kernel feature mechanism cannot be presented as a new KSKBL core
without an exact comparison and a distinct task-level contribution. The
available abstracts do not establish that the full published method is a
causal recurrent sequence learner or is equivalent to one.

Any KSKBL candidate still must define a kernel on a stated domain, prove
symmetry and positive semidefiniteness under its assumptions, specify whether
the kernel acts on complete prefixes, state features, or training examples,
and show how it materially participates in a keyless causal update or
readout. Querying a kernel against token-indexed stored histories remains
outside the project's operational Keyless criterion.

## Research disposition

This source narrows broad novelty claims about sequence-kernel computation
and automata-based subsequence features. It is adjacent prior art, not a
complete-model equivalence result. No candidate, implementation, test,
experiment, or paper result was created or reproduced. Phase 1 remains in
progress; Phase 3 remains open; Phases 4–8 remain incomplete or gated.

## Supplemental author thesis and access audit — 2026-12-05

A targeted search located Slimane Bellaouar's 2018 doctoral thesis,
“Noyaux de mots et d’arbres : efficacité et unification”
(HAL identifier tel-01832502). Its indexed contents list a chapter on
weighted-automata sequence kernels, including the GASWA construction for
gappy subsequences and kernel evaluation by weighted-automaton intersection.
The indexed thesis text also attributes the general weighted-automata
sequence-kernel framework to the authors' 2017 contribution. This is
additional lineage evidence for the framework already described in the 2017
conference abstract and 2021 journal abstract; it is not an independent
replication.

Access remains insufficient for an equation-level audit of the thesis or
journal paper in this review. The HAL document endpoint returned an access
denial in the available reader. The public Academia copy's extracted preview
contains extensive placeholder text, so it was not treated as a reliable
rendering of the complete thesis. Search-indexed excerpts were used only to
locate the relevant chapter and scope; they do not verify all definitions,
proofs, PSD conditions, or complexity claims. The result remains direct
prior art for pairwise string sequence-kernel computation, not evidence of a
fixed-state causal learner or complete-model equivalence to KSKBL.

Sources: [HAL thesis record](https://theses.hal.science/tel-01832502);
[author-uploaded thesis copy](https://www.academia.edu/122948425/%D9%86%D9%88%D9%89_%D8%A7%D9%84%D9%83%D9%84%D9%85%D8%A7%D8%AA_%D9%88_%D8%A7%D9%84%D8%A3%D8%B4%D8%AC%D8%A7%D8%B1_%D9%81%D8%B9%D8%A7%D9%84%D9%8A%D8%A9_%D9%88%D8%AA%D9%88%D8%AD%D9%8A%D8%AF).
