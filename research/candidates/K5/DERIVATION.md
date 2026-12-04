# K5: Hankel-rank predictive realization

## Status and provenance

- Research date: 2026-12-05.
- Status: Rejected as a novel KSKBL core mechanism before implementation.
- Similarity assessment: The state and update are established weighted
  automaton and spectral predictive-state realization machinery.
- Kernel status: No positive-definite kernel participates in the proposed
  realization.
- Human review: Pending.
- Implementation and tests: None. The candidate was stopped at the
  mathematical and prior-art gate.
- Git commit: Pending; this record is in the working tree.

K5 is a failed candidate record, not an originality claim.

## Problem and hypothesis

K1 showed that a finite-horizon predictive marginal need not be closed under
an observation-conditioned update. K2 quantified a necessary state count but
did not construct a state. K3 added an ordered feature but did not preserve
arbitrary future laws. K4 defined a continuation distance but did not provide
a learner. K5 tests whether the Hankel matrix of sequence probabilities can
yield an exact, recursively updateable, minimal state realization.

This is a well-defined hypothesis because a finite-rank Hankel matrix
factorizes history-to-future behavior through a finite-dimensional linear
state. The audit asks whether that realization supplies a new mechanism or
kernel-learning principle for KSKBL.

## Mathematical setup

Let \(\Sigma\) be a finite observation alphabet and let
\(f(w)=P(X_{1:|w|}=w)\) for each finite word \(w\in\Sigma^*\). For a prefix
\(u\) and suffix \(v\), define the Hankel matrix

    H(u, v) = f(uv).

Assume the infinite Hankel matrix has finite rank \(r\). A rank factorization
has the form \(H(u,v)=p(u)^T q(v)\), with \(p(u),q(v)\in\mathbb{R}^r\).
For every symbol \(a\in\Sigma\), the shifted Hankel block
\(H_a(u,v)=f(uav)\) has its rows in the same finite-dimensional row space.
With a complete basis, there is an \(r\times r\) transition matrix \(A_a\)
such that the row state updates by

    z(ua) = z(u) A_a.

There are initial and terminal vectors \(\alpha,\omega\) such that

    f(u) = alpha^T A_u omega,
    A_u = A_(u_1) ... A_(u_|u|).

For a valid positive-probability history \(u\), conditional future-block
probabilities are

    P(v | u) = f(uv) / f(u)
            = alpha^T A_u A_v omega / (alpha^T A_u omega).

Thus the recursively updated linear state contains the algebra needed for
all finite continuation queries in this finite-rank process class. This
requires a complete basis and exact rank factorization; a truncated empirical
SVD gives an approximation whose errors and probability validity require
separate analysis.

## Properties and limits

The state update is causal and has fixed dimension \(r\). With dense
transition matrices, one token costs \(O(r^2)\) arithmetic and the state
stores \(O(r)\) scalars; the learned transition parameters require
\(O(|\Sigma|r^2)\) values. These are costs of the known realization, not a
KSKBL efficiency result. It avoids token-address lookup, but neither
Keyless behavior nor fixed state makes it a new mechanism.

The exact finite-rank theorem is for a real weighted automaton. A general
rank factorization can have negative weights and need not define valid
probabilities for every continuation. A probabilistic model additionally
needs normalization, nonnegativity, and positive-probability conditioning
semantics. A kernelized estimate of the prefix/suffix blocks would still
need to be compared with conditional RKHS embeddings and kernel predictive
state representations.

K5 does not define a positive-definite kernel, so as specified it does not
satisfy the project's Kernel-Based requirement. Adding a kernel feature map
to the empirical Hankel or predictive-test construction is not automatically
new; HSE-PSR and other kernelized predictive-state work are direct prior art.

## Adversarial prior-art comparison

The rank/update relation is established. Spectral learning of weighted
automata builds a finite Hankel sub-block from sequence samples, factors it,
and derives initial, transition, and final operators. The finite rank equals
the minimal dimension of a linear weighted-automaton realization. Linear
predictive-state representations are a probabilistic sequence-model instance
of this framework, not a separate K5 contribution.

K5's equations are therefore a re-derivation of a known realization theorem
and learning method. This is not merely a shared use of linear algebra: the
state semantics, rank criterion, transition construction, and objective of
representing sequence probabilities coincide with weighted-automaton and
spectral-PSR machinery. K5 is rejected as a new KSKBL core. No code was
written because implementation would only reproduce a known method and
would not satisfy the required kernel-based distinction.

## Research constraint inherited by future work

Future proposals must compare finite-dimensional state updates against
Hankel rank, linear systems, weighted automata, and spectral PSRs. A new
feature map or numerical factorization is insufficient unless it establishes
a distinct learning principle, update rule, theorem, or computational
capability. Any kernel role must be explicit and positive definite; any
approximate rank truncation must state its process assumptions and predictive
error guarantee.

## Sources reviewed

1. Denis Arrivault, Dominique Benielli, François Denis, and Rémi Eyraud.
   2016. [Sp2Learn: A Toolbox for the Spectral Learning of Weighted
   Automata](https://proceedings.mlr.press/v57/arrivault16.html). JMLR
   Workshop and Conference Proceedings 57, 105–119. Sections 2.1–2.4 were
   inspected for linear representations, Hankel rank, rank factorization,
   transition construction, and empirical SVD learning.
2. Ariadna Quattoni, Xavier Carreras, and Matthias Gallé. 2017. [A Maximum
   Matching Algorithm for Basis Selection in Spectral
   Learning](https://proceedings.mlr.press/v54/quattoni17a.html). PMLR 54,
   1477–1485. The publisher record and abstract were inspected for scalable
   Hankel basis selection.
3. Michael L. Littman, Richard S. Sutton, and Satinder Singh. 2001.
   [Predictive Representations of State](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html).
   NeurIPS 14. Cited as the established predictive-state connection; the
   K1 prior-art audit records the detailed review.
4. Byron Boots, Geoffrey Gordon, and Arthur Gretton. 2013. [Hilbert Space
   Embeddings of Predictive State
   Representations](https://proceedings.mlr.press/r11/boots13a.html). The
   conditional-kernel extension is cited as adjacent kernel prior art; the
   K1 prior-art audit records the detailed review.

This was a targeted literature screen, not an exhaustive literature or patent
search.
