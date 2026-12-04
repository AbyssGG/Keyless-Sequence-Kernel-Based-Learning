# Prequential kernel scores for sequence prediction

**Record type:** Phase 1 prior-art screen and Phase 2 design constraint.
**Date:** 2026-12-05.
**Disposition:** Direct prior art for kernel-based sequence-level scoring and
prequential probabilistic forecasting objectives. No KSKBL candidate is
created, and no complete-model equivalence is claimed.

## Research question

Does placing a positive-definite kernel in a probabilistic sequence-learning
objective create an unoccupied KSKBL contribution by itself?

The audit finds direct prior art for kernel scoring of future paths and for
training generative neural forecasters with prequential scoring rules. These
works do not define the fixed-size recurrent history state sought by KSKBL.
They therefore occupy the objective and path-kernel components, while
leaving a distinct state transition or resource-bounded capability to be
demonstrated separately.

## Kernel score derivation

Let \(k\) be a positive-definite kernel on a future-outcome space with
feature map \(\varphi\), and assume the feature means exist. For a forecast
law \(P\) and realized future \(y\), the kernel score can be written

\[
S_k(P,y)=\mathbb{E}_{X,X'\sim P}[k(X,X')]
          -2\mathbb{E}_{X\sim P}[k(X,y)].
\]

For the true future law \(Q\), its expected value is

\[
\mathbb{E}_{Y\sim Q}S_k(P,Y)
=\|\mu_P-\mu_Q\|_{\mathcal H}^{2}
 -\|\mu_Q\|_{\mathcal H}^{2},
\qquad \mu_P=\mathbb{E}_{X\sim P}[\varphi(X)].
\]

Thus minimizing expected score is equivalent to minimizing squared maximum
mean discrepancy (MMD), up to a term independent of \(P\). The score is
strictly proper only when the embedding is injective over the stated law
class. For path data, path-identifying augmentations and conditions on the
static kernel and path space matter; positive definiteness alone does not
prove strict propriety.

This identity is standard kernel-score mathematics. It is included to make
the mechanism comparison explicit, not as a proposed KSKBL loss or new
result.

The exact predictive quotient is also score-independent among strictly
proper objectives: under their assumptions, every such objective has zero
state-compression regret exactly when the state preserves the same
conditional future law. The divergence geometry differs, so approximate
finite-capacity compression can differ. A characteristic kernel score does
not create a new exact predictive equivalence relation; a non-characteristic
one may fail to distinguish some laws. See
`PREDICTIVE_SUFFICIENCY_BOUNDARY.md`.

## Primary-source findings

### Path-valued scoring rules

Bonnier and Oberhauser develop scoring rules, divergences, and gradients for
probability laws on path and track spaces. Their construction uses path
signatures as feature maps and the algebraic correspondence between path
concatenation/reversal and feature-space operations. The work directly
occupies the general direction of kernel/scoring-rule methods for sequential
outcomes. It does not define a KSKBL recurrent predictor or claim fixed-size
streaming state.

### Prequential scoring for temporal generative models

Pacchiardi, Adewoyin, Dueben, and Dutta train generative neural forecasters by
minimizing scoring rules over sequential forecasts conditioned on past
observations. Their objective sums the conditional forecast score over the
recorded sequence and they prove consistency under stationarity and mixing
assumptions. They use scoring rules expressible as expectations over the
generative model, including the kernel score and energy score. This is direct
prior art for scoring-rule-based probabilistic sequence learning, but it is
not a kernel-defined recurrent state operator.

### Signature-kernel score over full forecast paths

Dodson and Dutta apply a signature-kernel score to entire spatio-temporal
forecast paths. They state conditions for strict propriety using a
characteristic static kernel and path augmentations that identify paths.
Their empirical ensemble score uses pairwise signature-kernel evaluations
among forecast samples and evaluations against the observed future path.
They combine this score with a sliding-window prequential training procedure
for a multi-step generative U-Net forecaster.

The paper's described model conditions on a finite observation window and
generates a future path recursively. The score kernel is over forecast and
observation paths; it is not described as an update kernel for a fixed-size
causal hidden state. Its U-Net and sliding-window predictor are not claimed
to be equivalent to a KSKBL model. The paper's stated numerical instability
for some kernels and high-dimensional path settings is part of its scope; its
weather results were not reproduced here.

### Reported score-computation structure

For ensemble size \(M\), the empirical path score contains \(M(M-1)\)
ordered forecast-to-forecast kernel terms and \(M\) forecast-to-observation
terms per patch. With \(P\) patches, direct evaluation therefore uses
\(O(PM^2)\) signature-kernel evaluations per forecast window. Symmetry can
reduce the number of distinct forecast-pair evaluations to
\(P\binom{M}{2}\), but the direct operation count remains quadratic in
ensemble size.

The authors state that their Goursat-PDE signature-kernel evaluation costs
\(O(d\ell)\) when available parallel threads cover the chosen
discretization grid, while their cited alternative has at least
\(O(d\ell^2)\) cost for path dimension \(d\) and length \(\ell\). This is
source-reported algorithmic complexity, not measured end-to-end latency. It
excludes forecast generation, differentiation through the score, optimizer
work, and hardware-specific constants. Their reported training setup uses
24 patches of dimension 256, ensemble size 3, and path lengths 2, 5, 10, and
15; they report numerical instability for some kernel and high-dimensional
settings. These results were not reproduced here.

## Similarity classification

| Component | Classification relative to a hypothetical KSKBL proposal | Boundary |
| --- | --- | --- |
| Strictly proper kernel score for probability laws | Established component | A kernel score or MMD objective is not a new KSKBL contribution by itself. |
| Signature feature/kernel over paths | Direct path-sequence prior art | A signature-based sequence objective needs a distinction beyond choosing a path kernel. |
| Prequential score summed across sequential forecasts | Direct objective-level prior art | A sequence-level learning objective alone does not establish a new state transition. |
| Fixed-size, causal, recursively closed hidden state updated without token-address retrieval | Not established by these three works as reviewed | This is a comparison boundary, not an originality claim; recurrent kernel machines, predictive-state filters, and kernel causal-state work remain close prior art. |
| Complete-model equivalence to an unspecified KSKBL architecture | Not established | The papers solve probabilistic forecasting or path scoring tasks with different model forms. |

The combination “signature kernel score + prequential sequence training” is
therefore unavailable as a standalone originality claim. Combining it with
an existing recurrent kernel state would still require a task-specific
contribution and equation-level comparison; mechanical combination is not
evidence of originality.

## Consequence for candidate design

A future candidate must distinguish the **forecasting objective** from the
**causal state computation**. Its record must specify:

- Whether the target is a one-step observation law or a joint future-path
  law.
- The kernel domain, positive-definiteness conditions, and characteristicness
  assumptions needed for the chosen score.
- How a valid sequence kernel determines or materially alters inference-time
  state formation, transition, or readout. A kernel in the loss alone is not
  a KSKBL core computation mechanism.
- The state update, exact streaming closure, keyless computation graph, and
  separate parameter, state, and activation costs.
- How the proposal differs from prequential kernel-score forecasting,
  signature-kernel path scoring, recurrent kernel machines, predictive-state
  filters, and kernel causal-state models at a matched task and budget.

Until a concrete task yields a falsifiable distinction, this is a prior-art
boundary only. No K13 formula, code, test, benchmark, training run, or
performance claim follows from the screen.

## Primary sources checked

- Patric Bonnier and Harald Oberhauser, “Proper Scoring Rules, Gradients,
  Divergences, and Entropies for Paths and Time Series,” arXiv:2111.06314
  (2021), [arXiv record](https://arxiv.org/abs/2111.06314). Official arXiv
  HTML inspected for signature features, path concatenation/reversal, and
  path-space scoring rules.
- Lorenzo Pacchiardi, Rilwan A. Adewoyin, Peter Dueben, and Ritabrata Dutta,
  “Probabilistic Forecasting with Generative Networks via Scoring Rule
  Minimization,” *Journal of Machine Learning Research* 25(45) (2024),
  1–64,
  [official paper](https://jmlr.org/papers/v25/23-0038.html). Official full
  text inspected for the prequential objective, kernel-score estimator, and
  consistency assumptions.
- Archer Dodson and Ritabrata Dutta, “Signature Kernel Scoring Rule: A
  Spatio-Temporal Diagnostic for Probabilistic Weather Forecasting,”
  arXiv:2510.19110v2 (2026),
  [arXiv record](https://arxiv.org/abs/2510.19110). Official arXiv v2 HTML
  inspected for the path score, strict-propriety assumptions, prequential
  sliding-window training equations, U-Net context, and stated limitations.

No source code, dataset, figure, or result was copied or reproduced.
