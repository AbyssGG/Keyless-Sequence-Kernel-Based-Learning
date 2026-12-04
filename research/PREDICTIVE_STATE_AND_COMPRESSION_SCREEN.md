# Predictive-state and predictive-compression prior-art screen

**Record type:** Phase 1 prior-art screen and Phase 2 design constraint.
**Review date:** 2026-12-05.
**Disposition:** No candidate opened; no originality claim.

## Question

Does either a kernel embedding of predictive state or a finite-rate
past-to-future compression objective leave a generic mechanism gap for a
keyless, fixed-state sequence learner?

This screen checks two close but distinct strands: Hilbert space embeddings
of predictive state representations (HSE-PSRs), and neural predictive
rate-distortion (NPRD). Neither result is treated as a complete-model match to
an unspecified KSKBL architecture.

## HSE-PSR: kernel predictive state and causal update

Boots, Gordon, and Gretton define the state as a conditional embedding
operator that predicts embeddings of future observation tests given future
action tests. In their notation, Eq. 17 gives

\[
S(h_t)=W_{T_O\mid T_A,h_t}
=C_{T_O,T_A\mid h_t}
  C_{T_A,T_A\mid h_t}^{-1}.
\]

The state is a predictive representation, rather than a summary formed by
deleting a Transformer projection. To process the next controlled step, the
method first conditions its extended-test embeddings on the selected action
(Eqs. 20–21), then conditions on the observed outcome by kernel Bayes' rule
(Eq. 22):

\[
S(h_{t+1})=
W_{T'_O\mid T'_A,h_t,a_t,o_t}
=W_{T'_O,O\mid T'_A,h_t,a_t}
  \times_O C_{O,O\mid h_t,a_t}^{-1}\phi_O(o_t).
\]

For an empirical Gram-matrix realization, their Eq. 56 updates the
training-history coefficient vector as

\[
\alpha_{t+1}=
  (\Lambda_t^{a_t}G_{O,O}+\lambda_T I)^{-1}
  \Lambda_t^{a_t}\Upsilon_O^*\phi_O(o_t),
\]

and Eq. 57 represents the next state using the corresponding training
history feature operator and these coefficients. The authors explicitly
describe the infinite-RKHS representation as weights over training samples;
for that realization, the state support is data-dependent and grows with the
sample set. The paper also discusses finite, low-dimensional RKHSs, where
operators can instead be represented directly. No universal constant-memory
claim follows for every HSE-PSR realization.

For the displayed empirical realization with \(T\) training histories,
\(\alpha_t\in\mathbb{R}^T\), so the state coefficients alone require
\(O(T)\) storage. A dense \(T\times T\) Gram matrix requires \(O(T^2)\)
storage, and a direct dense solve of Eq. 56 has \(O(T^3)\) arithmetic cost.
These are costs derived from the displayed dense matrix dimensions, not a
complexity theorem stated for every implementation; factorization reuse,
approximate features, and finite-dimensional operator representations
change the accounting.

This is direct mechanism-level prior art for a kernel-defined predictive
state, recursively updated from observations, and read as future
distribution predictions. It is especially close to any proposal whose
core is a conditional future-law embedding followed by an observation
conditioning update. It is not asserted to be identical to a generic
uncontrolled next-token neural layer: the paper studies controlled stochastic
processes, core test sets, conditional embedding operators, kernel Bayes'
rule, and its own estimation procedures.

Under the repository's operational Keyless test, HSE-PSR does not use
Transformer token-addressed key/value retrieval. Its empirical infinite-RKHS
form does use kernel comparisons and coefficients over a training-history
support. That is sample-support dependence, not Transformer attention, and
must be stated separately from any support-free fixed-state requirement.

## NPRD: predictive rate-distortion objective

Hahn and Futrell study a stationary process with finite past and future
blocks and a stochastic code \(Z\) satisfying
\(Z\perp\overrightarrow{X}\mid\overleftarrow{X}\). Their predictive
rate-distortion objective includes

\[
\max_Z\left(
  I[Z;\overrightarrow{X}]
  -\lambda I[\overleftarrow{X};Z]
\right),
\]

over codes satisfying that Markov condition. This is the predictive
information bottleneck form already reached by K1-B; the objective is not a
new KSKBL learning principle. NPRD uses a recurrent neural network encoder
to parameterize a Gaussian code from the past and a second recurrent decoder
to predict future observations autoregressively. The paper uses finite
context blocks in its estimation method and optimizes a variational objective
with backpropagation.

NPRD therefore occupies the past-compression versus future-prediction
objective and a recurrent implementation of that objective. It does not use
a sequence kernel as its core state transition and is not a kernel-based
KSKBL mechanism. This is objective-level overlap with K1-B, not full-model
equivalence to a prospective KSKBL neural architecture.

## Adversarial disposition

The following claims are unavailable as standalone novelty arguments:

1. A state that embeds the conditional law of future observations in an RKHS.
2. A recursively conditioned kernel predictive state based on observed
   actions and outcomes.
3. Past-to-future compression optimized by an information-rate penalty.
4. Implementing predictive compression with recurrent encoders or decoders.
5. Calling a mechanism Keyless only because it omits Transformer-style
   token-address retrieval.

These findings are component and objective overlap. They do not prove that
all complete HSE-PSR, NPRD, recurrent kernel machine, RFF-PSR/RPSP, kernel
causal-state, and KSKBL models are equivalent. The open comparison must be
task-specific and equation-level.

A future KSKBL candidate would need to state a process class, target horizon,
kernel domain and role, state budget, support/storage policy, and training
objective. It must then exhibit a falsifiable property of its sequence
kernel update beyond these constructions, with a matched-state and
matched-compute comparison. A finite state budget or trainable transition
alone is not such a property.

No new mathematical theorem, candidate, code, test, benchmark, or experiment
was produced by this screen. No reported result was reproduced. Human review
remains pending, and Phases 1–3 remain open; Phases 4–6 remain incomplete.

## Primary sources inspected

- Byron Boots, Geoffrey Gordon, and Arthur Gretton, “Hilbert Space
  Embeddings of Predictive State Representations,” *Proceedings of the 29th
  Conference on Uncertainty in Artificial Intelligence*, PMLR R11:45–54,
  2013. The primary PMLR record and author-hosted full text were inspected
  for Eqs. 17, 20–22, and 56–57, state semantics, Gram-matrix realization,
  and finite- versus infinite-dimensional representations:
  [PMLR paper](https://proceedings.mlr.press/r11/boots13a.html),
  [author-hosted paper](https://www.cs.cmu.edu/~ggordon/boots-gretton-gordon-HSE-PSRs.pdf),
  [arXiv record](https://arxiv.org/abs/1309.6819).
- Michael Hahn and Richard Futrell, “Estimating Predictive Rate–Distortion
  Curves via Neural Variational Inference,” *Entropy* 21(7), 640 (2019),
  DOI: [10.3390/e21070640](https://doi.org/10.3390/e21070640). The primary
  full text was inspected for the predictive rate-distortion definition,
  variational objective, LSTM encoder/decoder, and evaluation scope.

No third-party code, data, figures, or experimental results were copied or
reproduced.
