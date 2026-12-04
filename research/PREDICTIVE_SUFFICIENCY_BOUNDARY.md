# Predictive sufficiency boundary for candidate design

**Record type:** Phase 2 mathematical constraint; not a KSKBL candidate.
**Date:** 2026-12-05.
**Disposition:** Established decision-theoretic consequence. No originality
claim is made.

## Question

What predictive information must a compressed causal state preserve, and
what does a one-step objective actually certify?

The question matters because a sequence state may be sufficient for the next
token under one loss and still fail to preserve longer continuations or a
different task. A kernel embedding does not remove this task dependence.

## Setup

Let \(H_t=(X_1,\ldots,X_t)\) be the observed history, let
\(S_t=f(H_t)\) be a deterministic compressed state, and let
\(Y_t=(X_{t+1},\ldots,X_{t+m})\) be a fixed finite future block. Assume
\(Y_t\) has a finite alphabet and all conditional log losses below are
integrable. Define the conditional laws

\[
P_H = \mathcal{L}(Y_t\mid H_t), \qquad
P_S = \mathcal{L}(Y_t\mid S_t).
\]

Since \(S_t\) is a function of \(H_t\), the tower property gives
\(P_S=\mathbb{E}[P_H\mid S_t]\), coordinatewise.

## Log-loss identity

The Bayes risks using the full history and the compressed state are

\[
R_H=\mathbb{E}[-\log P_H(Y_t)],\qquad
R_S=\mathbb{E}[-\log P_S(Y_t)].
\]

Conditioning on \(H_t\) and expanding the cross entropy yields

\[
R_S-R_H
=\mathbb{E}\!\left[
  D_{\mathrm{KL}}(P_H\Vert P_S)
\right]\ge 0.
\]

For finite alphabets, equality holds exactly when
\(P_H=P_S\) almost surely. Thus the state is sufficient for predicting this
particular future block under log loss if and only if its conditional law is
measurable with respect to the state. For discrete histories with positive
probability, histories merged into one state must have the same conditional
law. For general continuous histories, the conclusion is an almost-sure
statement; it does not assert equality for every pair in a state-map fiber.

For any strictly proper loss on the stated distribution class, the
corresponding excess Bayes risk is the expected nonnegative divergence
induced by that loss, and it vanishes only when the conditional laws agree.
This statement requires the loss's integrability and propriety assumptions;
the KL formula is specific to log loss.

## Horizon scope and a counterexample

One-step sufficiency only concerns \(m=1\). It does not imply sufficiency for
\(m=2\), much less all future horizons. Consider histories \(h_a\) and
\(h_b\) whose next symbol is deterministically a separator \(0\), followed
by a deterministic symbol \(a\) or \(b\), respectively. Their next-token
laws are identical, while their two-token future laws differ. A state that
merges the histories is optimal for the one-step target at that instant but
cannot be an exact state for the two-step target. If it must also update
recursively, it has no information after reading the common separator that
would recover which continuation to emit.

This finite counterexample establishes only the horizon distinction. It is
not a new theorem about predictive states, and it does not rule out an
approximate state or a task whose target is one-step only.

## Consequences for kernel-based candidates

1. State the prediction target and its horizon before defining a state
   equivalence relation.
2. State the loss and whether the claim is exact or approximate. For an
   approximate log-loss state, report or bound the expected conditional KL
   term above under a specified process distribution.
3. If the claim covers all finite continuations, require equality of the
   conditional laws for every finite future block, not just the next token.
   The resulting predictive-equivalence idea is established in predictive
   state representations and computational mechanics.
4. A positive-definite kernel on histories or predictive laws does not by
   itself provide a recursively closed finite state, an estimator, or a
   learning algorithm. A characteristic kernel can separate the represented
   laws, but it does not make the representation finite or cheaply
   updateable.
5. A KSKBL candidate must still use its stated kernel in the transition,
   readout, or learning objective and must satisfy the project-specific
   Keyless computation rule. Kernelizing a known predictive-state quotient
   is not an originality argument.

The exact all-continuation quotient is closely related to predictive state
representations and causal-state constructions. Kernelized causal-state
inference is also direct prior art. This record therefore narrows the task
definition; it does not open K13 or establish a mechanism gap.

## Candidate admission consequence

Before any future candidate is derived, its record must include:

- The stochastic process class and support assumptions.
- Whether the target is the next observation, a finite future block, or the
  complete continuation law.
- The proper loss, the relevant Bayes risk, and an exact or approximate
  sufficiency criterion.
- The state budget and whether it is measured in real coordinates, finite
  precision bits, or both.
- The kernel domain, positive-definiteness conditions, and its role in the
  update, readout, or objective.
- The closest predictive-state and kernel-state baselines at the same task,
  horizon, state budget, and compute budget.
- A falsifiable theorem, counterexample, or matched-budget experiment that
  tests a capability beyond the established predictive-state construction.

If these choices do not yield a distinct, testable capability, do not create
a numbered candidate. Phases 1–3 remain in progress; Phases 4–6 remain
incomplete because no candidate has passed the originality gate.

## Prior sources inspected

- Tilmann Gneiting and Adrian E. Raftery, “Strictly Proper Scoring Rules,
  Prediction, and Estimation,” *Journal of the American Statistical
  Association* 102(477), 2007, pp. 359–378,
  [DOI: 10.1198/016214506000001437](https://doi.org/10.1198/016214506000001437).
  The authors' PDF was inspected for propriety and the divergence associated
  with a scoring rule. The log-loss identity above is derived directly in
  this record.
- Michael L. Littman, Richard S. Sutton, and Satinder Singh, “Predictive
  Representations of State,” NeurIPS 2001,
  [official proceedings record](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html).
  The official paper PDF was inspected for its definition of a predictive
  state as predictions sufficient to determine all tests.
- Nicolas Brodu and James P. Crutchfield, “Discovering Causal Structure with
  Reproducing-Kernel Hilbert Space \(\epsilon\)-Machines,” *Chaos* 32,
  023103, 2022, [DOI: 10.1063/5.0062829](https://doi.org/10.1063/5.0062829).

The predictive-state and kernel causal-state papers are prior-art context,
not sources for a newly proposed KSKBL update. No source code or experiment
was imported or reproduced.
