# Hit-and-run random feature maps prior-art screen

## Review status

- Review date: 2026-12-05.
- Source: Mandal and Gottwald, *Nature Communications* 16, 5961 (2025),
  DOI [10.1038/s41467-025-61195-1](https://doi.org/10.1038/s41467-025-61195-1).
- Primary text: [PubMed Central full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12219824/).
- Scope: equation-level screen of the one-step map, ridge objective, feature
  initialization, skip/tendency model, deep construction, and localization.
- Disposition: relevant prior art for data-informed finite random features,
  ridge-trained Markov-state predictors, residual tendency maps, deep fitted
  feature maps, and local prediction. It has no separate learned history
  state for arbitrary input streams. This scope distinction does not reject
  its use as a sequence forecaster for complete Markov states.
- Evidence limits: the source's experiments and code were not reproduced or
  used. No KSKBL candidate, implementation, or originality certification was
  created.

## Research question

Which prediction problem does this work solve, and what does it establish
about KSKBL's more general history-state objective? The distinction matters
because autonomous temporal iteration does not imply that a model learns a
compressed state for an arbitrary input history.

## Mechanism in the primary source

The paper observes complete, noise-free states
\(u_n\in\mathbb{R}^D\) and fits the map from \(u_n\) to \(u_{n+1}\). Its
finite feature map and predictor are
\[
\phi(u)=\tanh(W_{\mathrm{in}}u+b_{\mathrm{in}}),\qquad
\Psi_{\Delta t}(u)=W\phi(u).
\]
The internal weights and bias are fixed after data-informed initialization;
the output matrix is fit by ridge regression:
\[
\underset{W}{\operatorname{argmin}}\;
\|W\Phi(U)-U'\|_F^2+\beta\|W\|_F^2,
\qquad
W=U'\Phi(U)^\top
(\Phi(U)\Phi(U)^\top+\beta I)^{-1}.
\]
For the skip variant, the regression target is \(u_{n+1}-u_n\), and the
forecast is the current state plus the fitted tendency. The feature rows are
selected with a hit-and-run procedure so training preactivations avoid both a
chosen near-linear interval and tanh saturation. This procedure samples from
a data-informed feasible region; it does not optimize the internal weights.

The paper also fits a succession of feature-map units, one at a time, and
defines local models from neighboring spatial blocks under a stated locality
assumption. These constructions target forecasting of specified dynamical
systems, including Lorenz and Kuramoto–Sivashinsky examples.

## Kernel relation

For fixed \(W_{\mathrm{in}}\) and \(b_{\mathrm{in}}\), the finite feature
inner product
\[
\kappa(u,u')=\langle\phi(u),\phi(u')\rangle
\]
is a positive-semidefinite kernel on the one-step state domain. Let
\(K=\Phi(U)^\top\Phi(U)\) and \(k_u=\Phi(U)^\top\phi(u)\). The ridge
predictor satisfies
\[
W\phi(u)=U'\Phi(U)^\top
(\Phi(U)\Phi(U)^\top+\beta I)^{-1}\phi(u)
=U'(K+\beta I)^{-1}k_u,
\]
by the standard primal-dual ridge identity. Thus the fitted readout is
exactly finite-feature kernel ridge regression on physical states. Because
the feature map is selected using the training data, this observation alone
does not identify a fixed target kernel that the hit-and-run procedure
approximates. The paper's defining task is fitting the state-to-next-state
map, rather than learning a kernel over arbitrary input histories.

## KSKBL boundary

The predictor is repeatedly applied as
\(\hat{u}_{n+1}=\Psi_{\Delta t}(\hat{u}_n)\) during autonomous forecasting.
Under the paper's complete-state Markov setup, the current physical state is
a sufficient predictor input. The method is therefore a valid causal
sequence forecaster for this restricted task, but it does not learn a
separate history state for arbitrary input streams. Partial observations,
which can make the observed process non-Markovian, are outside the paper's
setup. The authors point to delay embedding or data assimilation as
extensions.

Accordingly, this is prior art against claims that data-informed tanh random
features, ridge readouts, residual tendency fitting, separately trained depth,
or spatial localization are new sequence-learning components. Its finite
feature kernel directly determines a ridge readout over complete physical
states, so it is especially close prior art if KSKBL is narrowed to Markov
state-to-next-state forecasting. This screen does not decide whether that
narrow task alone meets every project admission requirement. It neither
establishes a key-addressed read nor a general history-state update. A KSKBL
candidate needs its own history domain, causal state transition,
load-bearing sequence kernel, learning objective, and audited Keyless read.
This is a scoped comparison, not a claim that the source is unrelated to
sequence prediction.

## Evidence and review limits

The paper reports 500 realizations for its forecasting statistics and
describes the dynamical systems, regularization selection, and execution
environment. None of those results was reproduced here. This screen compares
the model equations and scope only. It does not verify the paper's performance
claims or make a global novelty assessment.

## Pitfall added

P146 records the distinction between repeatedly applying a one-step
dynamical map and updating a learned memory state for a general causal input
sequence. See `PITFALLS.md` and `PRIOR_ART.md`.
