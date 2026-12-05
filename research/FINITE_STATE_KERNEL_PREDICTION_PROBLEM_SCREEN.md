# Finite-state kernel prediction problem screen

**Date:** 2026-12-05  
**Phase:** 1–2, problem formulation and prior-art boundary  
**Disposition:** Rejected before candidate generation  
**Originality status:** No candidate; no originality claim

## Research question

Can an operative kernel-based causal predictor achieve lower worst-case
prequential risk than every predictor with the same finite recurrent-state
budget?

This question is deliberately narrower than a claim about exact-real neural
states, runtime, sample efficiency, or a restricted source family. It asks
whether a kernel changes the attainable prediction functions when the only
resource constraint is the number of persistent state bits.

## Definitions and assumptions

Let the observation alphabet be a finite set \(\Sigma\), and let
\(\mathcal{P}\) be any fixed class of probability laws on one-sided
observation sequences. A deterministic causal predictor has a persistent
state \(z_t\), a transition \(g(z_t,x_t)=z_{t+1}\), and a readout
\(h(z_t)\in\Delta(\Sigma)\) that predicts \(x_t\) before it is observed.
The transition, readout, and initial state are fixed for the duration of a
sequence. The risk may be any common nonnegative prequential loss, including
log loss when the predicted probabilities are positive.

For an integer \(S\geq 0\), assume the complete history-dependent state is
represented by at most \(S\) bits, so it has at most \(2^S\) distinct
values. This is a *state-cardinality* constraint only. It does not charge
model description length, transition-table storage, arithmetic operations,
training data, or temporary within-step workspace. Exact-real persistent
states are outside this assumption unless a finite encoding is specified.

Let \(\mathcal{F}_S\) be the set of all deterministic finite-state
predictors with at most \(2^S\) states and distribution-valued readouts.
Let \(\mathcal{K}_S\) be any subclass whose persistent state has this same
finite encoding and whose causal update/readout use an operative kernel.
The kernel's static parameters are not charged as state bits. No claim is
made that this is a matched-compute or matched-description-length comparison.

For a law \(P\) and predictor \(f\), define
\[
  R(P,f)=\limsup_{n\to\infty}\frac{1}{n}
  \mathbb{E}_{P}\left[\sum_{t=1}^{n}
  \ell(h(z_t),X_t)\right],
\]
where \(\ell\) is the same nonnegative per-token loss for both classes.
Log loss is one permitted example, with the usual extended value when a
positive-probability outcome receives probability zero.

## Class-inclusion result

**Proposition.** Under the definitions above,

\[
  \mathcal{K}_S\subseteq\mathcal{F}_S,
  \qquad
  \inf_{f\in\mathcal{F}_S}\sup_{P\in\mathcal{P}}R(P,f)
  \leq
  \inf_{f\in\mathcal{K}_S}\sup_{P\in\mathcal{P}}R(P,f).
\]

**Proof.** Enumerate the at most \(2^S\) encoded states of any
\(f\in\mathcal{K}_S\). Its deterministic state transition and output
distribution define, for each encoded state and alphabet symbol, a finite
transition table, plus one output distribution per state. The resulting
finite-state predictor has the same state trajectory and predictions on
every input sequence. Thus it has identical risk for every \(P\), so
\(\mathcal{K}_S\subseteq\mathcal{F}_S\). Taking an infimum over the larger
class cannot increase the supremum risk. \(\square\)

This is a class-inclusion observation, not a new KSKBL theorem. The
unrestricted finite-state comparator can have a much larger transition
description and computational cost. Therefore the inequality does not rule
out an advantage under explicit operation, parameter-description, sample,
latency, or energy budgets. It also does not compare against a restricted
baseline family when a kernel supplies useful inductive bias.

## Prior-art boundary

Cifuentes, Figueira, Bendersky, and Moroni (2026) study prediction of
individual binary sequences by deterministic and probabilistic finite-state
predictors, finite-dimensional quantum predictors, fixed-number counter
predictors, and pushdown predictors. Their finite-prefix bounds relate
0–1 miss rate to a finite-window Markov predictor and stored-memory
information; their asymptotic results give the same predictability for
deterministic finite-state, probabilistic finite-state, finite-dimensional
quantum, and fixed-number counter predictors on each binary sequence. A
pushdown predictor can improve on an example. This is relevant finite-memory
prediction theory, but its loss is error frequency, not
prequential log loss under stationary ergodic laws, and it does not cover
exact-real recurrent neural states. No result in that paper is transferred
here beyond its stated model and loss.

The broader finite-state source bounds and their limits are already tracked
in `candidates/K2/RESOURCE_BOUND.md`,
`PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md`,
`KERNEL_CAUSAL_STATE_SCREEN.md`, and `PITFALLS.md` P19. This screen records
the new 2026 preprint and closes only the state-cardinality-only formulation;
it does not claim to exhaust finite-memory prediction literature.

## Adversarial review

- **Could the kernel class be larger because its state is real-valued?**
  Only if exact real state precision is unbounded. Such a model does not meet
  the stated \(S\)-bit state constraint, so it is outside this proposition.
- **Could a kernel compute history features without storing them?** If those
  features are recomputed from the full past, the past is an external history
  store and must be charged. If the computation is a deterministic function
  only of the finite state and current symbol, it is absorbed into the
  finite transition table.
- **Does the result establish a useful KSKBL mechanism?** No. It supplies no
  kernel, update rule, learned objective, nontrivial bound, or empirical
  prediction. It only shows that state count alone cannot distinguish a
  kernel subclass from its unrestricted finite-state envelope.
- **Does it rule out all kernel advantages?** No. Description length, update
  cost, sample efficiency, constrained source families, numerical precision,
  or hardware execution may change the comparison and need separately
  defined budgets and evidence.

## Decision and next research constraint

Reject this problem formulation before opening K17. Do not describe the
class-inclusion proposition as an original contribution or as evidence that
kernel mechanisms cannot help sequence learning. Any follow-up must define
at least one nontrivial resource beyond state cardinality, specify a source
family and loss, and show why the finite-state envelope is no longer the
whole comparison. It must then derive a kernel-dependent rule from that
problem and screen that rule against the existing kernel prediction,
predictive-state, and finite-state records before implementation.

No mechanism, code, test, training run, benchmark, or experimental result
was produced. Phase 1 and Phase 2 remain in progress; Phase 3 remains open;
Phases 4–6 remain incomplete.

## References

- Santiago Cifuentes, Santiago Figueira, Ariel Bendersky, and Martín
  Moroni. “Probabilistic, Quantum, and Counter Automata Cannot Beat
  Deterministic Automata at Predicting Sequences.” arXiv:2612.03834v1,
  submitted 2026-12-02. <https://arxiv.org/abs/2612.03834>.
- Feder, Merhav, and Gutman (1992), “Universal Prediction of Individual
  Sequences,” already recorded in `PRIOR_ART.md`; its broader role in the
  predictive-state and finite-state audits is not reclassified here.
