# Kernel Kalman filter prior-art screen (2003)

## Status and scope

- **Screen date:** 2026-12-05.
- **Candidate status:** K0–K13 remain rejected as KSKBL cores; no K14 was
  opened.
- **Finding:** Direct prior art for kernelized causal state prediction,
  observation-innovation correction, filtering, smoothing, and parameter
  identification in a Mercer feature space.
- **Classification:** Substantial overlap at the state-estimation mechanism
  level. This is not a claim of complete-model equivalence to a general
  differentiable neural token predictor.
- **Human review:** Pending.

## Primary source

Liva Ralaivola and Florence d'Alché-Buc, “Filtrage de Kalman non linéaire à
l'aide de noyaux” [“Nonlinear Kalman Filtering using Kernels”], *Actes du
19e Colloque GRETSI sur le traitement du signal et des images*, 2003,
pp. 1006–1009. The official GRETSI archive lists the authors, title, pages,
and provides the full paper. No DOI is listed in the archive.

- [Official GRETSI record](https://www.gretsi.fr/archives/colloque/2003)
- [Official full paper (PDF)](https://www.gretsi.fr/data/colloque/pdf/2003_001-0405_13730.pdf)

The complete paper was inspected. The record confirms this is item 252 in the
2003 proceedings. The article develops filtering and smoothing, parameter
identification, a finite-basis implementation, and Mackey–Glass experiments.
No experiment was reproduced.

## Mathematical mechanism

The paper starts with the linear-Gaussian state-space model and the standard
Kalman prediction and correction equations. In particular, for predicted
state mean \(s^{t-1}(t)\), covariance \(\Sigma^{t-1}(t)\), observation map
\(B\), and observation \(x_t\), it defines

\[
\Sigma_e(t)=B\Sigma^{t-1}(t)B^\top+\sigma_x^2 I,
\qquad
K_t=\Sigma^{t-1}(t)B^\top\Sigma_e(t)^{-1},
\]

\[
e_t=x_t-Bs^{t-1}(t)-\mu_x,
\qquad
s^t(t)=s^{t-1}(t)+K_t e_t.
\]

It then maps observations and latent states into a Mercer feature space
\(\mathcal F\), with a feature map \(\phi\) satisfying
\(k(u,v)=\langle\phi(u),\phi(v)\rangle_{\mathcal F}\), and models

\[
s_{t+1}^{\phi}=A^{\phi}s_t^{\phi}+\mu_s^{\phi}+v^{\phi},
\qquad
x_t^{\phi}=B^{\phi}s_t^{\phi}+\mu_x^{\phi}+w^{\phi}.
\]

Thus the Kalman innovation update is carried out on kernel features. For a
finite feature span \(F=[\phi(f_1),\ldots,\phi(f_m)]\), the transition and
observation operators are represented in that span. Kernel evaluations
\(k(f_i,y)\) and Woodbury identities reduce otherwise infinite-dimensional
matrix operations to finite matrices. The paper also derives a
maximum-a-posteriori parameter fit in a special observation model.

This is not merely a kernel used for an external loss: the kernel defines the
state and observation geometry used by the causal filtering mechanism.

## Comparison with K11 and KSKBL constraints

K11 proposed predicting an RKHS state and correcting it with the discrepancy
between predicted and observed features. The 2003 paper already applies the
Kalman prediction/covariance update and the observation-residual correction
after a Mercer feature lift. The 2019 Kernel Kalman Rule is a later, more
general nonparametric filtering development; it is not the earliest source
for this mechanism family. The 2003 source therefore strengthens the K11
rejection and corrects the prior-art chronology.

The overlap is component-level. The paper's primary problem is inference in a
latent state-space model: filtering and smoothing hidden states and
identifying model parameters under Gaussian state and observation noise. It
does not specify a general end-to-end neural architecture for next-token
prediction, language modeling, or arbitrary variable-width token sequences.
Its finite landmark basis also introduces a separate representation choice;
whether a particular landmark set violates KSKBL's operational Keyless
constraint depends on whether it stores and addresses past token values.
This source alone establishes neither full-model equivalence nor a universal
Keyless classification.

Under the project definition, deleting a Transformer Key projection is not
the distinction. Any future proposal must compare its objective, kernel
domain, causal state, update/read equations, state-width scaling, and learning
rule with this kernel filter, KDM, KKR, conditional mean embeddings, and
latent RKHS transfer methods. It must also establish a concrete task-level
gap and a falsifiable mathematical discriminator.

## Adversarial assessment

**Developer case.** A learned differentiable neural predictor over token
prefixes could differ in objective, state parameterization, and training
rule from a latent Gaussian filter. The 2003 article does not rule out every
such architecture.

**Reviewer case.** Any candidate whose alleged contribution is the generic
combination of (a) a Mercer/RKHS feature state, (b) causal linear prediction,
(c) a current-observation feature residual, and (d) gain-based correction is
already present as a core component in the published kernel Kalman filter.
Renaming the state, changing the kernel, or making parameters trainable in
PyTorch does not distinguish that component. A finite-dimensional basis by
itself is also not a novelty argument.

**Decision.** Preserve K11 as rejected. Record the 2003 work as direct family
prior art for kernel-feature prediction and innovation filtering. Do not
claim that K11's complete notional neural architecture was reproduced by
this paper; K11 had no complete architecture, implementation, or experiment.

## Limitations of this screen

- This is a focused prior-art screen, not an exhaustive search of all
  languages, repositories, patents, or unpublished work.
- The original is in French. Its equations and official proceedings metadata
  were inspected directly; translated descriptions in this note are
  paraphrases.
- The paper's reported Mackey–Glass results were not reproduced.
- No new KSKBL candidate, code, tests, benchmark, or learning experiment was
  created by this screen.
