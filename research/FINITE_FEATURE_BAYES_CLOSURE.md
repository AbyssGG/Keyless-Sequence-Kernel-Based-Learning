# Finite-feature closure under Bayesian likelihood updates

## Status

- Date: 2026-12-05.
- Phase: 2, mathematical design constraint.
- Candidate: None. This result does not open K16.
- Disposition: Scoped elementary obstruction; not a new theorem claim or
  algorithm.
- Human review: Pending.

This note asks whether a finite-dimensional linear moment state can represent
an exact Bayesian likelihood update for every prior in a continuous latent
space. The result narrows one design family. It does not rule out nonlinear
sufficient statistics for restricted processes, approximate filters, or
general learned sequence models.

## Problem and assumptions

Let \(X\) be a compact connected topological space, and let
\(L:X\to(0,\infty)\) be continuous and nonconstant. A fixed observation
multiplies an unnormalized prior measure \(q\) by \(L\), producing
\[
  q'(dx)=L(x)q(dx).
\]
Repeated copies of that observation produce \(L^nq\). This is a static-latent
Bayesian correction model: no latent transition is included.

Choose continuous test functions \(\phi_1,\ldots,\phi_d\in C(X)\), with
\(1\in V:=\operatorname{span}\{\phi_1,\ldots,\phi_d\}\), and define the
unnormalized moment state
\[
  m_i(q)=\int_X\phi_i(x)q(dx),\qquad i=1,\ldots,d.
\]
The prior class is all Borel probability measures on \(X\). A density-only
version also follows when the allowed densities are rich enough to
approximate point masses and the integrands are continuous.

## Scoped proposition

There is no finite-dimensional space \(V\subset C(X)\) containing the
constant function for which a fixed matrix \(A\in\mathbb{R}^{d\times d}\)
satisfies
\[
  m(Lq)=A m(q)
  \quad\text{for every Borel probability measure }q.
\]

This proposition concerns an exact *linear update of unnormalized linear
moments* over an unrestricted prior class. It is not a no-go theorem for
every finite-dimensional Bayesian filter.

### Proof

Assume such an \(A\) exists. For each coordinate \(i\) and every probability
measure \(q\),
\[
  \int_X L(x)\phi_i(x)q(dx)
  =\sum_{j=1}^d A_{ij}\int_X\phi_j(x)q(dx).
\]
Taking \(q=\delta_x\) for arbitrary \(x\in X\) gives
\[
  L\phi_i=\sum_{j=1}^d A_{ij}\phi_j
  \quad\text{pointwise on }X.
\]
Thus multiplication by \(L\), denoted \(M_Lf=Lf\), leaves \(V\)
invariant. Since \(1\in V\), invariance implies \(L^n=M_L^n1\in V\) for
every integer \(n\geq0\).

The continuous image \(L(X)\) is connected. Because \(L\) is nonconstant,
\(L(X)\) contains a nondegenerate interval. If finitely many powers were
linearly dependent, a nonzero polynomial \(P\) would satisfy
\(P(L(x))=0\) for every \(x\in X\). Then \(P\) would vanish on an interval,
which forces \(P\) to be the zero polynomial. Therefore
\(1,L,L^2,\ldots\) are linearly independent, contradicting finite
dimensionality of \(V\). The contradiction proves the proposition.

Equivalently, an exact linear moment update requires an invariant feature
space for the likelihood multiplication operator. A nonconstant continuous
likelihood on a connected domain has no such finite-dimensional invariant
space containing the constant function.

## Scope limits and counterexamples to overgeneralization

- This proof is about linear updates of unnormalized moments. It does not
  rule out a nonlinear update of normalized statistics.
- A restricted prior family can have finite-dimensional sufficient
  statistics. K15's fixed uniform initial phase and zero-rotation control
  uses two symbol counts; those counters have growing bit width and are
  ordinary Bayesian statistics, not a kernel-learning mechanism.
- On a finite latent domain, or when the likelihood has a finite image, the
  powers of \(L\) can span a finite-dimensional space. The connected-domain
  premise is essential.
- A model with latent transitions requires invariance under the composed
  prediction and observation operators. This note analyzes only repeated
  likelihood multiplication without a transition.
- Approximate closure, finite-precision closure, prediction-risk bounds,
  gradient behavior, and computational speed are not addressed.
- A finite-rank kernel feature map is subject to this obstruction only when
  its feature coordinates form the stated linear moment state and the exact
  update is required for every prior. A positive-definite kernel alone does
  not imply this state semantics.

## Prior-art relation

Finite-dimensional recursive filtering is an established subject. Hazewinkel,
Marcus, and Sussmann (1983) analyze nonexistence for a specific continuous-time
cubic-sensor filtering problem using realization and Lie-algebra methods.
That problem and proof are not the discrete static-likelihood proposition
above. Brigo (1997 manuscript; published in 2000) constructs exact
finite-dimensional filters for selected nonlinear systems and prescribed
exponential families. Those examples reinforce the need to state the model
and reachable family; they do not contradict the unrestricted linear-moment
claim here. This note applies the elementary invariant-subspace and
polynomial-independence argument to its explicitly stated setting and makes
no novelty claim.

## Research consequence

Do not spend candidate iterations on a fixed-width *linear unnormalized
moment* state that claims exact Bayesian closure for all priors under a
nonconstant continuous likelihood on a connected domain. A future proposal
must change a premise explicitly, such as restricting the reachable family,
using a nonlinear sufficient statistic, allowing controlled approximation,
or defining a different sequence-learning objective. Any such change needs
its own task-level motivation, mathematical analysis, and prior-art review.

This is a Phase 2 constraint only. K0–K15 remain rejected as KSKBL cores;
no candidate is admitted, no core implementation follows, and Phases 4–6
remain incomplete.

## Sources reviewed

- Michiel Hazewinkel, S. I. Marcus, and H. J. Sussmann. 1983.
  [Nonexistence of finite-dimensional filters for conditional statistics of
  the cubic sensor problem](https://ir.cwi.nl/pub/10178/10178D.pdf).
  *Systems & Control Letters* 3(6), 331–340. The author-hosted manuscript
  and CWI publication record were inspected for its model, finite-filter
  definition, and Lie-algebraic scope.
- Damiano Brigo. 1997 manuscript, posted 2009.
  [A finite dimensional filter with exponential conditional
  density](https://arxiv.org/abs/0901.1952). The official arXiv source was
  inspected for its stated finite-dimensional filter constructions over
  selected process and exponential-family assumptions; it is not the same
  discrete-time model as this proposition.

No code, dataset, external implementation, test, or experiment was produced.
