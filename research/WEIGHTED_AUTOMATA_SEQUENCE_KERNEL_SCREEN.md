# Weighted automata sequence kernel: prior-art screen

## Status

- **Date:** 2026-12-05.
- **Source:** Slimane Bellaouar, Hadda Cherroun, Attia Nehar, and Djelloul
  Ziadi, “Weighted automata sequence kernel: Unification and
  generalization,” *Knowledge-Based Systems* 212 (2021), article 106654,
  [DOI: 10.1016/j.knosys.2020.106654](https://doi.org/10.1016/j.knosys.2020.106654).
- **Access:** The publisher's article record and abstract were inspected;
  the full article was not accessible in this review. Formula-level PSD
  conditions, assumptions, and complexity details therefore remain
  unverified.
- **Disposition:** Direct prior art for automata-based string sequence
  kernel computation at the abstracted framework level. No complete-model
  equivalence to a causal recurrent KSKBL learner is established.
- **Candidate status:** K0–K13 unchanged; no K14 was opened.
- **Human review:** Pending. This screen is not an originality certification.

## Contribution reported by the publisher

The publisher abstract describes a framework in which a string's mapping to
a high-dimensional feature space is represented by a formal power series
realized by a weighted automaton that represents subsequences. It computes a
kernel between two strings through the behavior of an intersection weighted
automaton. The paper reports a forward-lookup intersection technique intended
to avoid unsuccessful epsilon paths, relates the framework to several
common sequence kernels, and generalizes it to sequence multisets.

This is evidence that weighted-automaton constructions for sequence-kernel
features and pairwise sequence-kernel evaluation are established. Because
the complete equations were unavailable, this review does not independently
verify which parameter conditions guarantee positive definiteness, the exact
feature weighting, or the article's complexity statements.

## Comparison boundary for KSKBL

The reported domain is a pair of finite strings and the reported computation
is their sequence-kernel value. The abstract does not specify a trainable
next-observation objective, a fixed-width causal state carried between input
steps, a state-reset protocol, or an inference-time prediction readout. It
also does not establish whether its automata representation can be updated
with memory bounded independently of string length. These properties must
not be inferred from the words “weighted automaton” or “kernel.”

Accordingly, an automata-intersection sequence-kernel evaluator or a
subsequence-kernel feature mechanism cannot be presented as a new KSKBL core
without an exact comparison and a distinct task-level contribution. The
available abstract does not establish that the full published method is a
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
