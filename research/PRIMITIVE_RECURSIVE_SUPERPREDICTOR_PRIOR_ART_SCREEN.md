# Primitive-recursive superpredictor prior-art screen

**Date:** 2026-12-05  
**Phase:** 1–2, computational prediction boundary  
**Disposition:** Adjacent theory; no KSKBL candidate  
**Originality status:** No KSKBL originality claim

## Question

Does existing individual-sequence prediction theory already constrain claims
that a fixed finite-state or computable KSKBL predictor can be universally
optimal over all computable sequence predictors?

## Source and inspected scope

Amir Leshem, “Universal Individual-Sequence Prediction with a
Primitive-Recursive Superpredictor,” arXiv:2607.25712v1, submitted
2026-07-28. The full arXiv HTML was inspected for its abstract, predictor
and loss definitions, the primitive-recursive expert class, Theorem IV.3
and its regret bound, the stationary-ergodic Bayes result, the finite-state
separation, and the paper's computational scope. No source code or reported
experiments were reproduced.

The paper uses binary individual sequences and cumulative conditional
expected zero-one loss
\[
  L_N(Q,X)=\sum_{n<N}\bigl(Q(X_{<n})(1-X_n)
                     +(1-Q(X_{<n}))X_n\bigr).
\]
It does not use log loss. A primitive-recursive forecaster is a total
rational-valued forecast function on finite binary prefixes whose evaluation
is primitive recursive under the paper's fixed encoding.

## Main mathematical results relevant to KSKBL

1. **No computable universal master for all total computable deterministic
   predictors.** For any computable probabilistic predictor, the paper
   constructs a computable binary sequence on which the master incurs a
   positive constant error rate while a sequence-tailored total computable
   predictor predicts perfectly. This is a diagonal limitation on a
   universal claim, not a lower bound for a particular neural architecture
   or a stochastic source class.
2. **A larger total class admits an effective master.** The paper defines a
   computably enumerable class of rational primitive-recursive forecasters
   and constructs a computable mixture over this class. Expert \(e\) is
   activated at \(\tau_e=e(e+1)/2\), with prior
   \(\pi_e=1/((e+1)(e+2))\); dyadic learning rates change over time while
   preserving the experts' accumulated losses.
3. **Regret guarantee.** For every fixed expert \(e\), sequence \(X\), and
   \(N>\tau_e\), the paper proves
   \[
   L_N(Q_{PR},X)-L_N(P_e,X)
   \leq \tau_e+\frac{\log(1/\pi_e)}{\eta_{N-1}}
                    +\frac18\sum_{n<N}\eta_n.
   \]
   Under the stated quadratic activation schedule and dyadic rates, the
   right side is at most
   \[
   \frac{e(e+1)}2+\sqrt N\left[
     \log((e+1)(e+2))+\frac{2+\sqrt2}{8}\right].
   \]
   Thus its average regret to every fixed primitive-recursive expert tends
   to zero on every individual binary sequence.
4. **Stationary-ergodic scope.** Since the class contains PPM, the paper
   derives infinite-past Bayes-error optimality on every Martin-Löf random
   realization of every computable stationary-ergodic binary source. It
   also treats certain interleavings and nonstationary hidden Markov
   sources. These are zero-one-error results under the stated effective
   assumptions, not log-loss results for arbitrary sources.
5. **Strict class separation.** The paper exhibits primitive-recursive
   sequences on which all finite-state predictors have limiting error
   \(1/2\) while its computable master has limiting error zero. The master
   is not primitive recursive. Its proof and implementation evaluate an
   increasing collection of experts; the paper does not give a fixed
   memory, bounded per-token computation, or hardware-latency guarantee.

## Scoped KSKBL implication

Consider a fixed model over a binary input alphabet with a finite set of
persistent recurrent configurations, deterministic state transitions, and
deterministic forecast distributions. Its transition and readout can be
represented by a finite-state table. If its forecast values have an
effective rational representation, it is a primitive-recursive forecaster.
Under those conditions, the superpredictor's theorem supplies a computable
individual-sequence comparator that asymptotically matches or improves its
zero-one prediction loss. This says nothing about relative runtime, memory,
model size, latency, or energy; the master has increasing computation and
is not a KSKBL architecture. If a KSKBL implementation uses exact-real
states, unbounded history, randomized transitions, or non-computable
operations, the finite-state/PR containment claim requires a separate
analysis.

The result rules out a claim that one fixed computable KSKBL model uniformly
competes with every total computable predictor on every binary sequence.
It does not prove source-specific suboptimality, show that a kernel
mechanism is equivalent to the superpredictor, show that kernels have no
task-specific value, or transfer from zero-one loss to log loss. Practical
claims must specify a source family,
loss, precision model, persistent-memory budget, per-token computation, and
the comparator's corresponding resource limits.

## Adversarial assessment

- The core mixture uses standard expert aggregation ingredients and a
  carefully scheduled enumeration of a broad computable predictor class.
  It has no Mercer kernel and no fixed-width sequence-state update.
- Its broad asymptotic comparator is substantially stronger in predictor
  scope than any one fixed finite-state model, but computationally
  unconstrained. It is not a fair runtime or storage baseline.
- The source does not prove a no-go theorem for every kernel learner. Its
  diagonal construction changes the sequence with the proposed computable
  master, and its Bayes result requires computable stationary-ergodic
  sources and Martin-Löf random realizations.
- No equation-level equivalence to K0–K16 is claimed. This source constrains
  universal-prediction language and task selection; it does not decide the
  originality of an unspecified KSKBL mechanism.

## Decision

Record this work as adjacent theoretical prior art. Do not implement or
relabel its master as KSKBL. Do not claim universal superiority over all
computable predictors for a fixed computable KSKBL model. The next candidate
must be motivated by a bounded, explicit source family and resource model,
then compared against established universal prediction and kernel-learning
baselines. No K17 was opened; no algorithm, code, test, training run, or
experiment was produced.

## Reference

Amir Leshem. “Universal Individual-Sequence Prediction with a
Primitive-Recursive Superpredictor.” arXiv:2607.25712v1, 2026.
<https://arxiv.org/abs/2607.25712>.
