# Kernel analog forecasting prior-art screen

## Status and scope

- **Screen date:** 2026-12-05.
- **Candidate status:** K0–K13 remain rejected as KSKBL cores; no K14 was
  opened.
- **Finding:** Direct prior art for nonlinear and non-Markovian time-series
  forecasting with kernels on delay-embedded observations.
- **Classification:** Mechanism-family prior art for kernel-based causal
  prediction. It is not a learned latent-state sequence architecture and is
  not asserted equivalent to a general KSKBL model. Its forecast map can be
  iterated over the observed covariate/state.
- **Human review:** Pending.

## Primary source

Faheem Gilani, Dimitrios Giannakis, and John Harlim, “Kernel-based prediction
of non-Markovian time series,” *Physica D: Nonlinear Phenomena*, 418 (2021),
article 132829. DOI: [10.1016/j.physd.2020.132829](https://doi.org/10.1016/j.physd.2020.132829).

- [Journal record and abstract](https://www.sciencedirect.com/science/article/pii/S0167278920308307)
- [Authors' full preprint, arXiv:2007.04286](https://arxiv.org/abs/2007.04286)

The full preprint was inspected for the regression formulation, Nyström
estimator, kernel-smoothing estimator, delay-coordinate analysis, complexity
discussion, and experiments. No reported result was reproduced.

## Mathematical mechanism

The paper formulates prediction as supervised regression from a covariate
\(X\) to a future response \(Y\). Under squared loss, the target is the
conditional expectation

\[
F=\mathbb{E}[Y\mid X]
  =\underset{g\in V}{\operatorname{argmin}}\;\|Y-g\circ X\|_H^2.
\]

For partially observed dynamical systems, the covariate can be a finite
delay-coordinate vector \(\mathbb{X}_m=(x_0,x_1,\ldots,x_{m-1})\), and the
response is a future observable. If the assumptions of delay-embedding
theory hold, the regression map estimates the component of the flow induced
by that delay embedding. The authors relate this construction to the
projected Mori–Zwanzig equation.

They study two kernel estimators:

1. **Nyström projection.** Estimate a finite set of eigenfunctions from the
   sample kernel/Markov operator and evaluate the truncated regression at a
   new covariate through Nyström extension.
2. **Kernel smoothing.** Apply a Markov-integral-operator kernel smoother to
   the response values. The construction is data based; the paper describes
   a sparse \(k\)-nearest-neighbor implementation. The authors report
   \(O(k)\) work for the sparse weighted-sum evaluation after the sample
   graph and query neighborhood are available; graph construction and
   neighbor-search costs are separate.

The first method uses \(L\) eigenfunctions and incurs the eigensystem and
out-of-sample extension costs. Both methods are trained from a collection of
labeled covariate/response samples. The kernel acts on covariate vectors,
including delay-coordinate vectors; the paper does not define a general
variable-length sequence kernel. The model's history is supplied as a fixed
delay window; the paper does not give a learned, recursively updated
fixed-width state for arbitrary-length streaming prefixes.

## Comparison with KSKBL constraints

KAF establishes that applying a valid kernel to temporal covariates can
support nonlinear causal forecasting, including partially observed,
non-Markovian systems. Therefore, “uses a kernel for sequence prediction”
is too broad to describe a KSKBL contribution.

The mechanism differs from the intended KSKBL core in its computation and
resource model. KAF estimates a regression map from delay-window covariates
to future observations, using eigenfunction projections or kernel smoothing
over a training sample. It does not define a learned latent prefix summary
with an explicit state reset/transfer interface; the forecast map can be
iterated on its observed covariate/state argument. Its live lag buffer has
size proportional to the chosen delay window; this is fixed history
truncation, not a learned summary of an unbounded prefix. Its fitted basis
or sample graph is separate from that lag buffer and can scale with training
data.

The Nyström and kernel-smoothing estimators screened here use
training-sample/eigenfunction structure to evaluate new covariates. That is
not Transformer self-attention over the current token sequence, but it does
involve sample-indexed similarity or basis evaluation. A later streaming KAF
reformulation uses random Fourier features and finite sufficient statistics
to make forecast cost independent of the number of training samples when
approximation dimensions are fixed; see
`STREAMING_KERNEL_ANALOG_FORECAST_SCREEN.md`. That later method still models
a covariate-to-future-observable map rather than an arbitrary prefix-state
transition. Keyless classification must follow the concrete storage and
addressing computation, not a label applied to the entire KAF family.

This source does not establish full-model equivalence to KSKBL, and the
authors' dynamical-systems assumptions do not cover every sequence-learning
task. A candidate must still specify a task-level capability and compare its
kernel domain, prefix state, read/update equations, resource scaling, and
learning rule with KAF, KDM, kernel Kalman filters, recurrent kernel
machines, and related sequence-kernel methods.

## Adversarial assessment

**Developer case.** KAF solves a fixed-delay supervised forecasting problem
and can use sample-based spectral projections or local smoothing. A learned
recurrent state with specified reset/transfer and chunk-composition
semantics, together with a distinct training objective, would be a different
computational contract.

**Reviewer case.** A proposal that merely feeds a history window or
hand-designed prefix feature into a positive-definite kernel regressor is
already within KAF's established problem family. Replacing its estimator
with a neural readout, truncating the sample basis, or renaming a delay vector
as a state is insufficient without a distinct property and proof.

**Decision.** Add KAF to the prior-art boundary for kernel-based sequence
forecasting. It is not a new candidate and does not rescue any rejected
candidate. Do not claim KSKBL is the first kernel-based causal time-series
predictor.

## Limitations of this screen

- This is a targeted screen, not an exhaustive literature or patent search.
- The publisher full text was not inspected through the publisher interface;
  the authors' arXiv full preprint and the journal metadata/abstract were
  inspected.
- The paper's stated theoretical guarantees and numerical results are
  reported claims, not independently proved or reproduced here.
- No candidate, implementation, test, benchmark, or experiment was created.
