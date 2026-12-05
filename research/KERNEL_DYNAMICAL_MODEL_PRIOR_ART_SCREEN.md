# Kernel dynamical modeling prior-art screen

## Status

- **Date:** 2026-12-05.
- **Phase:** 1 prior-art investigation; Phase 2 boundary analysis.
- **Source:** Liva Ralaivola and Florence d'Alché-Buc, “Dynamical Modeling
  with Kernels for Nonlinear Time Series Prediction,” *Advances in Neural
  Information Processing Systems 16* (NIPS 2003), pp. 129–136,
  [official paper page](https://papers.nips.cc/paper_files/paper/2003/hash/8d09e4b85c783cbc30c9b8ae175f2d33-Abstract.html),
  [official full paper](https://proceedings.neurips.cc/paper_files/paper/2003/file/8d09e4b85c783cbc30c9b8ae175f2d33-Paper.pdf).
- **Access:** The complete official NeurIPS paper was inspected, including
  the feature-space dynamics, parameter estimation, finite-sample subspace
  coordinates, preimage readout, and experiments.
- **Disposition:** Direct component-level prior art for kernel-induced
  feature-state dynamics used in causal nonlinear time-series prediction.
  It blocks broad claims for a keyless recurrent predictor whose kernel
  materially governs latent state evolution. It is not complete-model
  equivalence to an unspecified KSKBL architecture.
- **Candidate status:** K0–K13 unchanged; no K14 was opened.
- **Human review:** Pending. This screen is not an originality certification.

## Mechanism reported by the paper

The paper embeds observed vectors \(x_t\) in a reproducing kernel Hilbert
space (RKHS) with a feature map \(\phi\) induced by a kernel \(k\). It
models the feature sequence with affine linear dynamics and isotropic noise:

\[
\phi(x_{t+1})=A^\phi\phi(x_t)+\mu^\phi+\nu_t^\phi.
\]

The paper estimates the transition, offset, and noise parameters by
maximum likelihood. For a finite observed trajectory, it constructs a basis
for the span of the mapped observations, represents them with coordinates
\(z_t\), and estimates a finite-dimensional linear dynamical model

\[
z_{t+1}=A_z z_t+\mu_z+\nu_t^z.
\]

Predictions in feature space are mapped back to the observation domain with
support vector regression, which approximates the preimage operation. The
paper reports Mackey–Glass and Santa Fe Laser time-series experiments. This
review records the paper's reported results but does not reproduce them.

The PDF describes a delay-embedded observation vector
\(\mathbf{x}_t=(x_t,x_{t-\kappa},\ldots,x_{t-(d-1)\kappa})\) for its
scalar time-series experiments. Thus the paper's input already contains a
fixed number of ordered lags. Its feature-state dynamics are a genuine causal
kernel-based prediction mechanism, but the source does not demonstrate a
state-width bound independent of the finite training trajectory: the span
dimension \(m\) is at most the number of mapped training observations.

## Keyless and kernel-role comparison

Under KSKBL's operational definition, the model does not keep a
token-indexed key/value store or retrieve past tokens with a current-query
address lookup. It advances a latent feature state and uses a learned
preimage map for outputs. It therefore occupies the broad keyless
kernel-based causal prediction family. This classification is based on the
paper's update and readout equations, not on the authors' terminology.

The Mercer kernel is operative: it defines the RKHS state representation,
changes the state-space dynamics being estimated, and supports the
feature-space prediction and preimage procedure. It is not merely a
post-hoc Gram matrix or a training-only loss. Accordingly, neither “remove
the Transformer Key projection” nor “put a kernel on a recurrent state” is
a sufficient novelty distinction for KSKBL.

The finite-sample coordinates and the preimage SVR may use training examples
as a basis or support vectors. Those are model-fitting/readout references;
the paper does not describe them as token-addressed memories of the current
causal history. Separate this training-example representation from the
project's prohibited query-addressed retrieval of past sequence tokens.

## Similarity and limits

The state semantics overlap materially with the project-level objective:
causal prediction, an operative positive-definite kernel, and state
evolution in the kernel feature space. If a KSKBL candidate uses the same
RKHS affine transition, finite-trajectory subspace estimation, noise model,
and preimage readout under matched assumptions, that candidate is the same
KDM subfamily. A more general neural sequence architecture is not thereby
mathematically equivalent to the complete KDM method.

The reviewed method targets nonlinear time-series prediction from
vector-valued or fixed-delay-embedded observations. It is not specified as a
general token-sequence architecture, and its finite-sample feature subspace
does not establish constant state width independent of training-set size.
Its fitted system and learned preimage regressors are not the same training
objective or parameterization as an unspecified KSKBL learner. These scope
differences narrow full-model equivalence; they do not erase the direct
mechanism-family overlap.

The paper also cites kernel Kalman filtering and related kernelized hidden
state models. Ralaivola and d'Alché-Buc's GRETSI 2003 kernel Kalman filter is
an earlier, separately screened instance of feature-space filtering with
innovation correction; see `KERNEL_KALMAN_FILTER_2003_SCREEN.md`. KSKBL must
continue to compare any kernel-state proposal with the existing KSS and
kernel-filter screens, not treat the KDM as an isolated precedent.

## Research disposition

This source rules out broad priority language such as “first keyless
kernel-based sequence predictor” and generic novelty claims for RKHS-valued
linear state evolution. A future candidate must state a narrower task gap,
kernel domain and PSD condition, exact state/read equations, state-width
scaling, learning rule, and a mathematical difference from KDM, KSS,
recurrent kernel machines, and recurrent signature-kernel models.

No K14 was opened. No code, test, benchmark, training run, or experiment was
created. K0–K13 remain rejected as KSKBL cores; Phase 1 remains in progress,
Phase 3 remains open, and Phases 4–6 remain incomplete.

## Source details

The official NeurIPS record lists Liva Ralaivola and Florence d'Alché-Buc,
NIPS 2003, pages 129–136. The PDF gives the RKHS transition in Eq. (2),
maximum-likelihood fitting in Eqs. (3)–(5), finite-sample feature-span
coordinates in Eqs. (6)–(7), preimage SVR in Eq. (8), and time-series
results in Section 3. These equations were directly inspected in the full
paper.
