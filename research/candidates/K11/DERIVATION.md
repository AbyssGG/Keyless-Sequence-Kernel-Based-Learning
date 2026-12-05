# K11 screening record: RKHS prediction and innovation correction

## Status

**Rejected as a KSKBL core direction before implementation.** This record
screens a generic mechanism family; it does not claim that a complete neural
sequence architecture is equivalent to a kernel filter. No code, test,
training run, or benchmark was produced for K11. Human originality review is
pending.

## Research question

Can a causal learner maintain a kernel-space summary of historical information
and update that summary from the discrepancy between a predicted observation
and the current observation, without storing per-token keys or retrieving
past token values by query-to-address comparison?

The proposed motivation was that a bounded state could support streaming
prediction while a positive-definite kernel preserves nonlinear geometry.
The motivation did not yet identify a task limitation that existing kernel
filters or recurrent kernel models fail to address. This gap was not assumed.

## Mathematical family screened

Let \(\mathcal H_x\) and \(\mathcal H_y\) be reproducing kernel Hilbert
spaces for state and observation, with feature maps \(\psi(x)\) and
\(\phi(y)\). Let \(m_t^+\) represent a posterior state mean embedding,
\(S_t^+\) its covariance representation, \(T\) a learned transition
operator, and \(O\) an observation operator. A generic predictive/update
rule has the form

\[
m_t^- = Tm_{t-1}^+, \qquad
S_t^- = TS_{t-1}^+T^\top + Q,
\]

\[
G_t = S_t^- O^\top
       (O S_t^- O^\top + R)^{-1},
\]

\[
m_t^+ = m_t^- + G_t\big(\phi(y_t)-O m_t^-\big), \qquad
S_t^+ = S_t^- - G_t O S_t^-.
\]

The residual \(\phi(y_t)-O m_t^-\) is an RKHS observation innovation. If
the operators and covariance are represented in an empirical kernel basis,
the equation becomes a finite matrix/vector update. Writing this standard
filtering identity in neural-layer notation would not constitute an
independent derivation or a KSKBL contribution.

## Prior-art comparison

1. **Kernel Kalman Filter (KKF).** Ralaivola and d'Alché-Buc (GRETSI 2003)
   map latent states and observations into a Mercer feature space and apply
   Kalman prediction, covariance propagation, and the observation-innovation
   correction there. Their finite feature-span construction uses kernel
   evaluations and Woodbury identities. This predates the KKR and is direct
   prior art for the kernel-feature filtering component. The paper addresses
   latent-state filtering, smoothing, and parameter identification, not a
   general neural token-prediction architecture. See
   `../../KERNEL_KALMAN_FILTER_2003_SCREEN.md`.
2. **Kernel Kalman Rule (KKR).** Gebhardt, Kupcsik, and Neumann derive the
   same prediction/innovation structure in RKHS from a recursive least
   squares objective. Their empirical update is
   \(m_t^+=m_t^-+Q_t(g_{y_t}-G_{yy}Om_t^-)\), with a jointly propagated
   covariance matrix and kernelized state/observation operators. Their
   subspace KKR gives projected finite-dimensional equations. See
   `../../PRIOR_ART.md` and the publisher full text, especially Eqs. 64 and 69–76.
3. **Embedded Latent Transfer Operators (ELTO).** Ke, Tanaka, and Kawahara
   (AISTATS 2025) learn a latent Markov representation in a kernel embedding
   and use it for sequential state estimation. This is adjacent, not claimed
   equivalent in its complete spectral-learning procedure.
4. **Conditional mean embeddings.** Song et al. (ICML 2009) already describe
   propagating an embedded belief by a learned conditional operator and
   conditioning it on the latest observation. This predates the proposed
   generic formulation.

## Equivalence scope and keyless assessment

The K11 equations above are an abstract RKHS/Kalman-family statement. Its
prediction plus feature-residual correction is already the standard Kalman
filter update carried out on Mercer features in the 2003 KKF, and has a
direct empirical equation-level match to the KKR update under the
corresponding feature basis and operator notation. The prediction plus
residual-correction pattern is therefore **Substantially Equivalent** as a
core component, not a novel KSKBL mechanism.

This is not a claim that KKR or ELTO is the same complete architecture as a
trainable, fixed-state neural sequence layer. KKR estimates operators from
sample/kernel matrices; its standard state includes a mean-weight vector and
covariance-weight matrix indexed by the chosen basis. Its subspace variant
can reduce the inference representation to a chosen subspace, so a bounded
state alone would not distinguish K11. KKR also evaluates a current
observation against a kernel basis. Whether that basis is a token-address
store under KSKBL's operational Keyless definition depends on the exact
deployment representation; this ambiguity does not rescue the overlapping
innovation mechanism.

The comparison therefore rejects only the generic mechanism as a novelty
claim. It does not assert full-model equivalence, nor that every
kernel-filtering method violates KSKBL's Keyless definition.

## Originality and research-value decision

- **Core prediction/update mechanism:** rejected due to direct KKR overlap.
- **Positive-definite kernel on state/observation features:** established
  generic kernel machinery; not an independent contribution.
- **Fixed or projected state:** already present in KKR subspace variants and
  related kernel-state methods; a dimension constraint alone is insufficient.
- **Keyless property:** absence of Transformer-style keys would only satisfy
  one project constraint; it would not provide novelty.
- **Learning objective:** the screened family does not specify a new
  sequence-learning objective beyond kernel filtering / recursive least
  squares.
- **Task-level gap:** not established. No evidence was found in this screen
  that general causal sequence prediction requires this mechanism or that
  the cited filters fail a specified task class.
- **Differentiable PyTorch core:** not implemented because the originality
  and task-gap gates failed.
- **Experiment:** none. Running a synthetic filter comparison would validate
  utility at most and could not reverse the equation-level prior-art finding.

## Failure-derived constraints for the next iteration

1. Do not use “kernel-space innovation,” “operator-valued memory,” or
   “query-free state read” as novelty claims without a task-specific
   distinction from KKR, KKF, conditional mean embeddings, and ELTO.
2. Distinguish sample-indexed kernel coefficients, a bounded learned state,
   and token-indexed historical address/value storage. They are not
   interchangeable resource or Keyless claims.
3. Define the sequence-learning task and loss before proposing a new state
   rule. Filtering latent distributions and predicting arbitrary token
   sequences are different objectives.
4. A qualifying KSKBL candidate must make a valid kernel over causal history
   or state participate in its core update/read/learning rule and avoid
   token-addressed historical retrieval. This is necessary, not sufficient,
   for originality.
5. Do not implement another equation-level variation until a specific
   unmet capability and a falsifiable discriminator are documented.

## Sources inspected

- Gregor H. W. Gebhardt, Andras Kupcsik, and Gerhard Neumann. “The Kernel
  Kalman Rule: Efficient Nonparametric Inference by Recursive Least-Squares
  and Subspace Projections.” *Machine Learning* 108 (2019): 2113–2157.
  [https://doi.org/10.1007/s10994-019-05816-z](https://doi.org/10.1007/s10994-019-05816-z).
  Publisher full text inspected, including empirical Eqs. 67–76 and
  subspace-state representation. No results reproduced.
- Liva Ralaivola and Florence d'Alché-Buc. “Filtrage de Kalman non linéaire
  à l'aide de noyaux” [“Nonlinear Kalman Filtering using Kernels”]. GRETSI
  2003, pp. 1006–1009.
  [Official proceedings record](https://www.gretsi.fr/archives/colloque/2003);
  [full paper](https://www.gretsi.fr/data/colloque/pdf/2003_001-0405_13730.pdf).
  Primary full text inspected for the Mercer feature-state model, Kalman
  innovation equations, finite landmark span, kernel Gram calculations, and
  Mackey–Glass experiment setup. No result reproduced. See
  `../../KERNEL_KALMAN_FILTER_2003_SCREEN.md` for scope and access limits.
- Naichang Ke, Ryogo Tanaka, and Yoshinobu Kawahara. “Learning Stochastic
  Nonlinear Dynamics with Embedded Latent Transfer Operators.” AISTATS 2025,
  PMLR 258:4861–4869.
  [https://proceedings.mlr.press/v258/ke25a.html](https://proceedings.mlr.press/v258/ke25a.html).
  Official record and arXiv v3 full text inspected; experiments not
  reproduced.
- Le Song, Kenji Fukumizu, and Arthur Gretton. “Hilbert Space Embeddings of
  Conditional Distributions with Applications to Dynamical Systems.” ICML
  2009.
  [https://icml.cc/Conferences/2009/papers/538.pdf](https://icml.cc/Conferences/2009/papers/538.pdf).
  Primary full text inspected; results not reproduced.
- Palle E. T. Jorgensen and James F. Tian. “Operator-Valued Kernels, Machine
  Learning, and Dynamical Systems.” arXiv:2405.09315v2 (2024).
  [https://arxiv.org/abs/2405.09315](https://arxiv.org/abs/2405.09315).
  Primary full text inspected for the general operator-valued PSD-kernel
  framework. It is foundational mathematics, not a matching sequence
  algorithm.

Search date: 2026-12-05. This was a focused primary-source screen, not an
exhaustive literature or patent search. Human review: Pending.
