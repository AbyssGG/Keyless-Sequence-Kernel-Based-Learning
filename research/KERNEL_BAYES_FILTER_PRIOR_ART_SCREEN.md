# Kernel Bayes filters as recursive kernel-state prior art

## Status and scope

- **Screen date:** 2026-12-05.
- **Candidate status:** K0–K18 remain rejected. No KSKBL candidate was
  opened, admitted, or implemented.
- **Sources:** Fukumizu, Song, and Gretton, “Kernel Bayes’ Rule: Bayesian
  Inference with Positive Definite Kernels,” *Journal of Machine Learning
  Research* 14(82), 3753–3783 (2013); and Xu, Chen, Doucet, and Gretton,
  “Importance Weighted Kernel Bayes’ Rule,” *Proceedings of the 39th
  International Conference on Machine Learning*, PMLR 162, 24524–24538
  (2022). Primary papers and the PMLR proceedings record were inspected.
- **Finding:** Kernel Bayes filters provide established causal belief-state
  updates in which conditional RKHS mean embeddings are updated by kernel
  Bayes’ rule and propagated by a learned latent transition model. This is
  direct family-level prior art for recursive kernel-based sequence-state
  estimation. The source algorithms are probabilistic latent-state filters,
  not generic autoregressive sequence predictors and not complete-model
  equivalents to an unspecified KSKBL learner.
- **Human review:** Pending. This focused screen is not a global novelty
  determination.

## Mathematical mechanism

Let \(Z_t\) be a latent Markov state and \(X_t\) its observation. With a
positive-definite kernel \(k_Z\) and feature map \(\phi(z)=k_Z(z,\cdot)\),
the filtered state is the conditional mean embedding

\[
m_t=\mathbb E[\phi(Z_t)\mid X_{1:t}=x_{1:t}].
\]

The filter first predicts through the latent transition law,
\(P(Z_{t+1}\mid X_{1:t})=\int P(Z_{t+1}\mid Z_t)\,P(Z_t\mid X_{1:t})\),
then conditions on \(x_{t+1}\) using Bayes’ rule represented in RKHSs. The
2013 paper derives Kernel Bayes’ Rule (KBR) and applies it to filtering with
a nonparametric state-space model. The 2022 paper gives an importance-weighted
KBR estimator and studies filtering with state-space examples, including
high-dimensional image observations.

For \(n\) training pairs \((x_i,z_i)\), the empirical posterior is
represented in the latent feature span:

\[
\widehat m_{Z\mid x}(\tilde x)=\sum_{i=1}^{n}w_i(\tilde x)\phi(z_i).
\]

In the importance-weighted method, the paper estimates nonnegative
importance weights from training latent samples and the prior embedding,
forms \(D=\operatorname{diag}(\hat r_1,\ldots,\hat r_n)\), and gives the
posterior coefficient update

\[
w(\tilde x)=\sqrt D\bigl(\sqrt D G_X\sqrt D+n\lambda I\bigr)^{-1}
  \sqrt D\,g_{\tilde x},
\qquad (g_{\tilde x})_i=k_X(x_i,\tilde x).
\]

The filtering algorithm additionally propagates the posterior coefficients
through a transition conditional embedding estimated from training pairs
\((z_i,z_{i+1})\). It therefore preserves a latent belief state rather than
only the marginal law of the next observation. This addresses the specific
closure failure in K1, under the model’s latent-Markov and conditional-operator
assumptions. It does not imply that a single finite-horizon marginal
embedding is sufficient for unrestricted processes.

## Prefix-kernel and Keyless audit

For a fixed model and time \(t\), let \(\Psi_t(h)=m_{Z_t\mid h}\) denote its
filtered state after observation prefix \(h\). Then

\[
K_t(h,h')=\langle\Psi_t(h),\Psi_t(h')\rangle_{\mathcal H_Z}
\]

is positive semidefinite on any finite collection of prefixes. For the
empirical representation above, this Gram value is
\(w(h)^\top G_Z w(h')\), where \((G_Z)_{ij}=k_Z(z_i,z_j)\succeq0\).
This pullback is an audit derivation, not a separately claimed kernel in the
source. The operative KBR and transition conditional embeddings already use
positive-definite kernels to form and update the causal belief state.

At inference time, the current observation is evaluated against a fixed
training sample through \(g_{\tilde x}\). The coefficient vector has one
coordinate per training support example. These are dataset-level support
queries, not a cache of token-indexed values from the active test stream.
Under the repository’s operational Keyless definition this is compatible
with stream-history Keyless operation, but it is support-dependent: state
and readout storage scale with training sample count. Dense Gram operators
require \(O(n^2)\) storage and matrix-vector application costs \(O(n^2)\);
precomputation or structured approximations change costs but not the
sample-dependent representation. These are equation-derived dense costs,
not measured timings.

The embedding may identify the latent posterior distribution when the
feature kernel is characteristic and the relevant integrability conditions
hold. A finite, regularized empirical embedding is an estimator; it is not
an exact posterior identity without additional assumptions.

## Adversarial comparison and disposition

- **Direct overlap:** recursive kernel mean-embedding belief states,
  conditional-operator updates, and kernel Bayes conditioning are established
  mechanisms. HSE-PSRs also use conditional RKHS embeddings and kernel Bayes
  updates, but their state semantics concern predictive tests rather than a
  latent state posterior; no complete equivalence is asserted.
- **Relation to K1:** K1 shows that a one-step predictive marginal can lose
  continuation information. KBF retains a full latent belief embedding and
  uses learned transition and observation conditional operators. This is an
  established solution for its latent-Markov filtering class, not a new
  general solution for arbitrary sequence processes.
- **Task boundary:** KBF estimates latent-state posteriors from observations.
  It does not define a generic next-token objective, text-generation model,
  or a support-independent fixed-width neural state.
- **Originality conclusion:** no KSKBL candidate was compared at full-model
  level. This screen blocks broad novelty claims for kernelized recursive
  belief states and KBR-based causal state updates; it does not establish
  equivalence to any K0–K18 candidate or disprove every narrower mechanism.

No source implementation, data, figure, or reported experiment was copied
or reproduced. No tests or experiments were run. Human review remains
pending.
