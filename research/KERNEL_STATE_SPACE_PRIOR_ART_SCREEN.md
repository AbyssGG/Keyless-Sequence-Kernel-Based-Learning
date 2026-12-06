# Kernel state-space sequence models: prior-art screen

## Status

- **Date:** 2026-12-05.
- **Purpose:** Screen established kernel state-space (KSS) models against the
  KSKBL requirement for a kernel-dependent causal sequence operator that
  does not retrieve token-indexed history through query-address matching.
- **Disposition:** Direct model-family prior art for keyless kernelized
  sequence modeling. No KSKBL candidate is shown to be completely equivalent
  because no candidate has passed the Phase 3 gate.
- **Candidate status:** K0–K18 remain rejected; Phase 3 has no admitted
  candidate. This source screen does not assert complete-model equivalence
  to any candidate.
- **Human review:** Pending. This source screen is not an originality
  certification.

Tang (2023) provides a more specific neighboring construction in which an
online KKL observer state is mapped through online kernel PCA; that screen
is recorded in `KERNEL_KKL_KPCA_ONLINE_PRIOR_ART_SCREEN.md` and P196. The
two model families share causal kernelized state processing but have
different state maps, readouts, and learning tasks.

## Sources inspected

1. Farzad Siyahjani, Saeid Motiian, Harika Bharthavarapu, Sajid Sharlemin,
   and Gianfranco Doretto, “Online Geometric Human Interaction Segmentation
   and Recognition,” *IEEE International Conference on Multimedia and Expo*,
   2014, DOI [10.1109/ICME.2014.6890330](https://doi.org/10.1109/ICME.2014.6890330).
   The complete author-hosted conference PDF was inspected.
2. Saeid Motiian, Farzad Siyahjani, Ranya Almohsen, and Gianfranco Doretto,
   “Online Human Interaction Detection and Recognition With Multiple
   Cameras,” *IEEE Transactions on Circuits and Systems for Video Technology*,
   27(3), 649–663, 2017, DOI
   [10.1109/TCSVT.2016.2606998](https://doi.org/10.1109/TCSVT.2016.2606998).
   The complete author-hosted journal PDF was inspected.
3. Antoni B. Chan and Nuno Vasconcelos, “Probabilistic Kernels for the
   Classification of Auto-Regressive Visual Processes,” *IEEE/CVF Conference
   on Computer Vision and Pattern Recognition*, 2005, pp. 846–851, DOI
   [10.1109/CVPR.2005.279](https://doi.org/10.1109/CVPR.2005.279). This is
   cited by the 2017 paper as antecedent work on probabilistic kernels for
   autoregressive visual processes; the KSS equations audited below are from
   the 2014 and 2017 papers, not attributed to the 2005 paper.

## Mathematical mechanism

Let \(y_t\in\mathcal{Y}\) be an observed feature at time \(t\), and let
\(\kappa:\mathcal{Y}\times\mathcal{Y}\to\mathbb{R}\) be a Mercer kernel
with feature map \(\phi:\mathcal{Y}\to\mathcal{H}\). The 2017 KSS model is
\[
  x_{t+1}=A x_t+v_t,\qquad
  \phi(y_t)=C x_t+w_t,
\]
where \(x_t\in\mathbb{R}^n\), \(A\in\mathbb{R}^{n\times n}\), and
\(C:\mathbb{R}^n\to\mathcal{H}\) is a linear operator. The state is
finite-dimensional; the observation feature space may be infinite-dimensional.
The paper estimates the observation subspace using kernel PCA. With centered
training feature matrix \(\Phi J\), its fitted observation operator is
\(\widehat C=\Phi J\beta\); a new observation's state/regressor estimate is
expressed through centered kernel evaluations against the training samples.
The paper describes online kernel-PCA updates and recursive updates of \(A\).

The authors use the model for causal online segmentation/detection and for
recognition of interaction trajectories. In the recognition section, a
Binet–Cauchy trace construction compares KSS dynamics. One displayed form is
an expected, geometrically weighted sum of RKHS output inner products,
\[
  K_{\mathrm{KSS}}(Y,Y')
  =\mathbb{E}\left[\sum_{t\geq 1}\lambda^t
     \langle\phi(y_t),\phi(y'_t)\rangle\right]
  =\mathbb{E}\left[\sum_{t\geq 1}\lambda^t\kappa(y_t,y'_t)\right],
\]
under the paper's model assumptions. The corresponding matrix series is
reduced to a Sylvester equation when
\(\lambda\lVert A\rVert\lVert A'\rVert<1\). This is a kernel between
modeled trajectories/dynamics; it is not the same object as the one-step
observation kernel \(\kappa\).

## Adversarial comparison with KSKBL

| Property | KSS source | KSKBL admission criterion | Finding |
| --- | --- | --- | --- |
| Sequence | Observed feature trajectories; temporal dependence is modeled through latent state dynamics. | Causal prefix/history semantics must be explicit. | Strong overlap at sequence-model-family level. |
| Kernel | Mercer kernel maps observations into an RKHS; kernel PCA fits the observation operator; a separate model-comparison kernel compares KSS dynamics. | The kernel must materially determine an inference-time state/update/readout, not be an after-the-fact similarity. | Direct kernel-dependent model family, not merely a key-deleted Transformer. |
| Keyless | The temporal model carries a fixed-dimensional latent state. The paper does not retrieve past stream-token values by matching the current token to token-indexed historical keys. Kernel evaluations against fitted training samples serve feature-subspace estimation and are not the same as a per-token history address table. | No query-addressed retrieval of stored token-indexed sequence history. | Passes the repository's operational Keyless criterion at the sequence-history level. This says nothing about originality. |
| Learning | Kernel PCA/state-space parameter estimation; detection by a parity-space residual; SVM recognition with a KSS model kernel. | KSKBL requires the learning objective and the kernel's role to be specified. | Learning is present, but the primary task is online interaction segmentation/recognition, not autoregressive next-token training. |
| State/update | Linear latent autoregression plus an RKHS observation equation; finite latent dimension \(n\). | Fixed recurrent state is a goal, not a novelty claim. | Any proposal using this same state-space/RKHS observation model is mathematically the same model subfamily under matching parameters and assumptions. |
| Sequence kernel | Expected weighted inner product of model-generated RKHS outputs, with a closed-form state-space calculation under a stability condition. | The exact kernel domain and PSD status must be stated. | A substantial sequence-kernel precedent. The source's formula and assumptions must be followed; do not conflate it with \(\kappa(y,y')\), or assume every transformed score in the paper is automatically a Mercer kernel. |

### Equivalence scope

The equations establish an exact overlap for the specific finite-dimensional
latent-linear/RKHS-observation model family. A KSKBL candidate that uses the
same \(\phi\), \(A\), \(C\), noise assumptions, fitted subspace, and
readout is not a distinct state/update mechanism merely because it has a new
name or application domain. The 2017 paper's complete human-interaction
system, including its feature construction, segmentation protocol, balanced
pairwise kernels, and SVM task, is not asserted to be equivalent to an
unspecified KSKBL learner.

This is therefore **direct family-level prior art**, not a proof that every
kernel sequence learner is KSS and not a complete-model equivalence finding
for KSKBL. Conversely, a novelty claim such as “the first keyless
kernel-based causal sequence learner” is untenable without distinguishing
KSS and other prior systems. KSKBL must identify a specific mathematical
operator outside the claimed KSS subfamily, then establish a useful,
falsifiable property and compare it against the closest prior systems.

## Limitations of this screen

- The audit did not reproduce the KSS implementation, experiments, or
  datasets.
- It does not certify the positive definiteness of every score or optional
  distance-derived transformation in the 2017 paper. Those claims require
  separate assumptions and checks.
- It does not perform an exhaustive search of kernel state-space, kernel
  dynamical-system, or probabilistic sequence-kernel literature.
- It does not establish global novelty or non-novelty for a future,
  precisely specified KSKBL mechanism.

## Reproducibility and provenance

This record was produced from primary-source reading and an independent
equation-level comparison. No source code, dataset, figure, or experimental
result was copied or reproduced. No implementation or test was added. Human
review remains pending.
