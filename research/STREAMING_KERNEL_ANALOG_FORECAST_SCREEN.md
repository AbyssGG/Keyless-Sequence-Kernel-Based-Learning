# Streaming kernel analog forecasting prior-art screen

## Status and scope

- **Screen date:** 2026-12-05.
- **Candidate status:** K0–K13 remain rejected as KSKBL cores; no K14 was
  opened.
- **Finding:** Direct prior art for online/streaming kernel-based dynamical
  forecasting with finite random-feature models and data-size-independent
  forecast cost when the approximation dimensions are fixed.
- **Classification:** Strong overlap with broad claims about finite-feature,
  streaming kernel forecasting without inference-time training-sample lookup.
  Not complete-model equivalence to a general causal neural sequence
  architecture or a kernel on arbitrary token prefixes.
- **Human review:** Pending.

## Primary sources

Dimitris Giannakis, Amelia Henriksen, Joel A. Tropp, and Rachel Ward,
“Learning to Forecast Dynamical Systems from Streaming Data,” *SIAM Journal
on Mathematics of Data Science* 5(1) (2023): 222–250. DOI:
[10.1137/21M144983X](https://doi.org/10.1137/21M144983X).

- [Official SIAM record](https://epubs.siam.org/doi/10.1137/21M144983X)
- [Authors' arXiv preprint, arXiv:2109.09703](https://arxiv.org/abs/2109.09703)
- [Authors' full technical draft](https://tropp.caltech.edu/drafts/GHTW21-Learning-Forecast-draft.pdf)

The SIAM record and complete author-hosted draft were inspected, including
the random-feature approximation, streaming covariance equations, resource
analysis, and evaluation methodology. The reported experiments were not
reproduced.

## Mathematical mechanism

Let \(x_i\in\mathbb{R}^{d}\) be a covariate or observed system state and
\(x_{i+q}\in\mathbb{R}^{r}\) a response at forecast horizon \(q\). For a
translation-invariant positive-definite kernel, random Fourier features
\(\varphi(x)\in\mathbb{R}^{s}\) approximate the kernel as
\(\hat\kappa(x,y)=\varphi(x)^\top\varphi(y)\). The streaming KAF model
forms finite sufficient statistics

\[
C_{xx}=\sum_i \varphi(x_i)\varphi(x_i)^\top,
\qquad
C_{gx}=\sum_i x_{i+q}\varphi(x_i)^\top.
\]

It then computes prediction weights using a rank-\(\ell\) regularized
approximation to the feature covariance:

\[
W_{q,\ell}=C_{gx}\left([C_{xx}+\mu I]_\ell\right)^\dagger,
\qquad
\hat g_{q,\ell}(y)=W_{q,\ell}\varphi(y).
\]

The statistics are accumulated as each training sample arrives. The lagged
response requires a buffer of \(O(qd)\) values. The paper obtains the
low-rank covariance approximation by randomized Nyström/streaming PCA; its
random-feature descriptor can be \(O(ds)\), or \(O(s)\) with a fast
trigonometric feature construction. For fixed \(d,r,s,\ell,q\), the fitted
model and per-sample statistics have storage independent of the total number
\(n\) of training samples; training arithmetic is linear in \(n\). The
forecast evaluates the finite feature map and a matrix readout, without
searching the training set at inference.

The paper's asymptotic random-feature recommendation can make \(s\) grow with
\(n\); the authors also study fixed \(s\) proportional to \(\ell\). Thus
“constant memory” is conditional on holding approximation dimensions fixed,
and the approximation/accuracy tradeoff remains relevant.

## Relation to KSKBL

This is a consequential prior-art boundary. The inference rule applies a
kernel-induced finite feature map to a live covariate and predicts future
observables with a learned linear operator. It needs no Transformer key
projection, no token-addressed history retrieval at inference, and no stored
training sequence once the model is built. Therefore, a generic claim to
“keyless, kernel-based, fixed-memory streaming time-series forecasting” is
not sufficient to distinguish KSKBL.

Under the project's operational restriction, this forecasting inference path
satisfies the no-token-address-lookup condition. That fact does not make its
kernel a kernel on sequence histories or make streaming KAF a KSKBL core by
itself.

The model's kernel is applied to a current covariate/state vector, not to an
arbitrary variable-length token prefix. Training compresses a time series
into regression statistics; inference is a finite-feature regression map.
That map can be iterated on predicted covariates to roll out a dynamical
trajectory, so this method should not be dismissed as non-recurrent in its
forecast use. Its carried state is the observed covariate itself; the paper
does not define a separate learned kernel summary of an unbounded token
prefix, a variable-length token objective, or a hidden-state/chunk interface
for a neural sequence layer. It forecasts dynamical systems, primarily from
observed states or covariates.

This scope does not prove complete-model equivalence to KSKBL. A qualifying
KSKBL candidate must show a distinct history/kernel domain, learning
objective, state evolution, or resource-constrained capability. It must
compare its mechanism against both standard streaming kernel regression and
the KAF state-space forecasting objective. Random Fourier features,
streaming sufficient statistics, low-rank covariance updates, and a linear
readout cannot be claimed as KSKBL contributions by themselves.

## Implementation caveat in the source

The paper derives an algorithm that can process the training trajectory in
one pass. Its modular pseudocode and prototype are reported to use two passes
while remaining algebraically equivalent to the streaming method. The
experiments used MATLAB on a MacBook Pro with an Intel Core i9 CPU. These
implementation details are reported source facts; no performance claim is
reproduced here.

## Adversarial assessment

**Developer case.** A token-sequence layer may need to transform and preserve
causal history online, compose chunks, and learn from variable-length token
sequences. Streaming KAF instead fits a forecast map over observed
covariates and uses random-feature sufficient statistics; the map can be
rolled out, but its state is the observed covariate rather than an encoded
prefix. These are different contracts and target problems.

**Reviewer case.** If a KSKBL proposal only applies a finite kernel feature
map to each input and accumulates feature/cross-covariance statistics to
fit a predictor, it is mechanistically close to streaming KAF and standard
streaming kernel regression. Calling this “keyless” or writing it in
PyTorch does not create a new sequence mechanism.

**Decision.** Add streaming KAF to the prior-art boundary. It narrows broad
claims about keyless streaming kernel prediction, but it does not resolve
whether a distinct recurrent kernel operator for general token prefixes is
possible. No new candidate is admitted.

## Limitations of this screen

- The SIAM publisher record and author-hosted full manuscript were inspected;
  the arXiv version and draft are source versions, not a separate
  independent reproduction of the published article.
- The paper's theoretical and empirical conclusions were not independently
  proved or reproduced.
- This is a focused literature screen, not an exhaustive search.
- No KSKBL candidate, implementation, test, benchmark, or experiment was
  created.
