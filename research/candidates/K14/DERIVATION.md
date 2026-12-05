# K14: Predictive-law quotient kernel

## Status and provenance

- **Research date:** 2026-12-05.
- **Disposition:** Rejected as a KSKBL core before implementation.
- **Human review:** Pending.
- **Purpose:** Test whether replacing history identity with predictive equivalence yields a useful keyless sequence kernel under finite-memory constraints.
- **Code and experiments:** None. The work below is a mathematical derivation and prior-art comparison, not an originality or performance claim.

## 1. Research problem

A universal characteristic kernel over complete continuous-valued histories cannot be represented by a fixed-dimensional continuous state under the conditions in `../../FIXED_STATE_CHARACTERISTICNESS.md`. For prediction, however, two histories that induce the same future law are behaviorally interchangeable. The research question is whether a kernel on predictive equivalence classes provides a distinct, finite-state causal learner.

The target property is predictive separation, not recovery of every detail of the past. Let \(\mathcal{A}\) be a finite observation alphabet, let \(h\) be a history with positive probability, and let \(P_h\) be the conditional law of the entire future sequence given \(h\). Define \(h\sim h'\) when \(P_h=P_{h'}\).

## 2. A characteristic feature map for future laws

For \(n\geq 1\), write
\[
  p_h^{(n)}(w)=P_h(Y_{1:n}=w),\qquad w\in\mathcal{A}^n.
\]
Each probability vector \(p_h^{(n)}\) lies in \(\ell_2(\mathcal{A}^n)\), with squared norm at most one. Define the Hilbert direct-sum feature
\[
  \mu_h=\bigoplus_{n=1}^{\infty}2^{-n/2}p_h^{(n)}.
\]
It is well-defined because
\[
  \|\mu_h\|^2=\sum_{n=1}^{\infty}2^{-n}\sum_{w\in\mathcal{A}^n}p_h^{(n)}(w)^2
  \leq \sum_{n=1}^{\infty}2^{-n}=1.
\]
The associated future-path kernel is
\[
  k_{\mathrm{cyl}}(y,y')=\sum_{n=1}^{\infty}2^{-n}
  \mathbf{1}\{y_{1:n}=y'_{1:n}\}.
\]
For each \(n\), the prefix indicator is an inner product of one-hot cylinder features, so the nonnegative weighted sum is positive definite. Its mean embedding is \(\mu_h\). If \(\mu_h=\mu_{h'}\), then every finite cylinder probability agrees. Cylinder sets generate the product sigma algebra on \(\mathcal{A}^{\mathbb{N}}\), so \(P_h=P_{h'}\). Thus this feature map separates predictive laws.

The kernel's feature sum is not a new prefix-kernel construction. Hamzi and
Hutter (2026, Eq. 16) give the same shared-prefix feature kernel with weights
\(2^{-|u|}\) in their Solomonoff prefix-tree setting. K14 omits the empty
prefix (which would add the constant kernel 1) and extends the same convergent
series from finite strings to infinite paths. The base path-kernel formula
therefore has exact component-level prior art; this statement does not imply
that their complete learning framework is equivalent to K14.

## 3. A PSD kernel on predictive equivalence classes

For \(\gamma>0\), define
\[
  K_\gamma(h,h')=\exp\bigl(-\gamma\|\mu_h-\mu_{h'}\|^2\bigr).
\]
The Gaussian kernel is positive definite on a Hilbert space (Schoenberg, 1938), so \(K_\gamma\) is a PSD kernel on histories. It has the predictive-separation property
\[
  K_\gamma(h,h')=1\quad\Longleftrightarrow\quad P_h=P_{h'}.
\]
This is a valid kernel construction under the finite-alphabet and full-future-law assumptions. It does not show that the kernel is computationally usable or original as a sequence-learning mechanism.

The embedding distance is exactly the maximum mean discrepancy (MMD) under
\(k_{\mathrm{cyl}}\). For independent draws \(Y,\widetilde Y\sim P_h\) and
\(Z,\widetilde Z\sim P_{h'}\),
\[
\begin{aligned}
\|\mu_h-\mu_{h'}\|^2
&=\operatorname{MMD}_{k_{\mathrm{cyl}}}^2(P_h,P_{h'})\\
&=\mathbb{E}[k_{\mathrm{cyl}}(Y,\widetilde Y)]
+\mathbb{E}[k_{\mathrm{cyl}}(Z,\widetilde Z)]
-2\mathbb{E}[k_{\mathrm{cyl}}(Y,Z)].
\end{aligned}
\]
The equality follows from the RKHS mean-embedding identity for MMD; the
expectations are finite because \(0\leq k_{\mathrm{cyl}}\leq 1\). Therefore
\(K_\gamma\) is a Gaussian radial kernel applied to the standard MMD
embedding distance between two predictive laws. This gives a precise
component decomposition; it does not define a new distribution discrepancy.

## 4. Exact causal update

For an observed symbol \(a\in\mathcal{A}\) with \(P_h(Y_1=a)>0\), the updated future law satisfies
\[
  P_{ha}(Y_{1:n}=w)=
  \frac{P_h(Y_{1:n+1}=aw)}{P_h(Y_1=a)}.
\]
Therefore the full cylinder feature has a causal update: each new length-\(n\) coordinate is obtained by conditioning and shifting a length-\(n+1\) coordinate. This update needs the entire infinite sequence of cylinder probabilities. It is not a finite-dimensional recurrence.

The standard next-symbol log score is
\[
  \mathcal{L}(h,a)=-\log P_h(Y_1=a).
\]
This is a proper autoregressive learning objective, but it does not use \(K_\gamma\) to define a new state update or a distinct learning rule. If a kernel regressor over training histories is added to make the kernel operational, it introduces sample-support lookup and memory that grows with the training set. If the Gaussian kernel is only retained for pairwise similarity or regularization, it is a readout-level wrapper.

## 5. Finite-horizon truncation is not closed

Suppose the state stores only cylinder probabilities through length \(m\). The update formula for the length-\(m\) future law after observing \(a\) requires the prior length-\((m+1)\) law, which is absent from that state.

An explicit witness uses \(m+1\) binary symbols. Let \(Q_0\) be uniform over words of even parity and \(Q_1\) uniform over words of odd parity. Every proper coordinate marginal, including the first \(m\) symbols, is uniform under both laws, but the full \((m+1)\)-symbol laws differ. After conditioning on the first symbol, the remaining \(m\)-symbol laws differ. Thus equal truncated cylinder states can require different exact next states. A finite-horizon truncation is not an exact closed recurrence for this process family.

This witness does not rule out approximation, restricted process families, or a learned sufficient statistic with a proved error guarantee. It does rule out claiming exact all-horizon closure from the truncated feature alone.

## 6. Adversarial prior-art comparison

1. **Kernel causal states / kernel \(\epsilon\)-machines.** Brodu and Crutchfield represent predictive-equivalence classes through RKHS embeddings of conditional future laws and develop causal-state evolution and prediction. The proposed \(\mu_h\) uses the same predictive-law state principle. The radial Gaussian wrapper is a standard positive-definite transform, not a distinct causal update.
2. **Hilbert-space embeddings of predictive-state representations.** Boots, Gordon, and Gretton define conditional RKHS states over future tests and update them with action extension and kernel Bayes' rule. The candidate's conditioning-and-shift update is the same type of predictive-state operation under a narrower uncontrolled sequence setup.
3. **Fixed-feature predictive-state filters.** RFF-PSR and RPSP already study finite-dimensional kernel-feature predictive states and train recurrent filters with prediction loss. A fixed-dimensional approximation therefore needs a capability and error result beyond replacing their feature map with cylinder coordinates.
4. **Prefix-tree kernel.** Hamzi and Hutter (2026, Eq. 16) define a positive-semidefinite kernel by summing \(2^{-|u|}\) over prefixes \(u\) shared by two strings. This is the same feature-sum formula as \(k_{\mathrm{cyl}}\), up to the empty-prefix constant and extension to infinite paths. This is exact component-level overlap; their complete Solomonoff–Gromov framework is not claimed equivalent to K14.
5. **Schoenberg transform.** The map \(d^2(h,h')=\|\mu_h-\mu_{h'}\|^2\mapsto e^{-\gamma d^2}\) is a standard Hilbert-distance kernelization. It does not create a new state transition or learning principle.

The closest sources and their scoped equations are recorded in
`../../KERNEL_CAUSAL_STATE_SCREEN.md` and
`../../PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md`. The kernel causal-state
papers' complete estimators are not asserted equivalent to an unspecified
neural next-token architecture. The overlap finding applies to this
candidate's predictive-law state and conditioning mechanism.

## 7. Complexity and implementation gate

For alphabet size \(|\mathcal{A}|=q\), storing all cylinder probabilities through horizon \(m\) requires
\[
  \sum_{n=1}^{m}q^n=\frac{q^{m+1}-q}{q-1}
\]
coordinates when \(q>1\). The full feature has countably infinitely many coordinates. Computing \(K_\gamma(h,h')\) exactly requires the full future-law feature or a representation proven equivalent to it. No such bounded PyTorch state, closed finite update, numerical scheme, or task-specific learning advantage was derived. A scalar or fixed tensor count with precision growing unboundedly would not satisfy the project's physical memory objective.

### Exact finite-horizon state-dimension lower bound

The cylinder-coordinate count above is not a minimal-dimension claim. A sharper
static bound follows for an encoder that must represent every length-\(m\)
future law over an alphabet of size \(q\geq 2\). Let \(K=q^m\) and identify
these laws with the probability simplex
\[
  \Delta_{K-1}=\{p\in\mathbb{R}^{K}:p_i\geq 0,\;\sum_i p_i=1\}.
\]
Suppose a state encoder \(E:\Delta_{K-1}\to\mathbb{R}^{H}\) is continuous
and injective. Injectivity is necessary if the state must recover the exact
law, or if a state-induced kernel is characteristic on all laws in this
simplex. Then
\[
  H\geq K-1=q^m-1.
\]

To prove this, restrict \(E\) to the relative interior of the simplex and
use its first \(K-1\) probabilities as coordinates. The domain becomes the
open set
\[
  V=\{x\in\mathbb{R}^{K-1}:x_i>0,\;\sum_i x_i<1\}.
\]
If \(H<K-1\), compose \(E|_V\) with the coordinate inclusion
\(\mathbb{R}^{H}\hookrightarrow\mathbb{R}^{K-1}\). This is a continuous
injection from an open subset of \(\mathbb{R}^{K-1}\) into
\(\mathbb{R}^{K-1}\). Invariance of domain requires its image to be open,
but the image lies in a proper linear subspace with empty interior, a
contradiction.

This bound concerns a universal exact representation of all horizon-\(m\)
laws, not the predictive laws reachable in one restricted process family. It
does not prove a lower bound for approximate prediction, establish recursive
closure, or account for bits per scalar. Since \(q^m-1\) grows without bound,
no fixed-dimensional continuous encoder can exactly represent every finite
horizon law for all \(m\). The finite truncation remains non-closed under
conditioning, as shown by the parity witness above.

For a fixed horizon, K14's direct-sum feature stores
\(\sum_{n=1}^{m}q^n\) raw coordinates. Its shorter-prefix blocks are
marginals of the length-\(m\) law, so they are linearly dependent on its last
block; the induced finite-horizon feature has affine dimension \(q^m-1\).
The lower bound therefore sharpens the resource statement without making
K14's coordinate list dimension-minimal. This is a standard application of
invariance of domain, not a new theorem or KSKBL contribution. It is also
methodologically close to the general continuous-state dimension argument
recorded in `../../FIXED_STATE_CHARACTERISTICNESS.md` and Alvarez (2026,
Lemma 11); no originality claim follows.

### Uniform error of the finite cylinder-kernel truncation

For each horizon \(n\), let \(p_P^{(n)}\in\Delta_{q^n-1}\) be the
length-\(n\) prefix law under a future-path distribution \(P\). Define
\(\mu_m(P)=\bigoplus_{n=1}^{m}2^{-n/2}p_P^{(n)}\), and let
\(d^2(P,Q)=\|\mu(P)-\mu(Q)\|^2\) and
\(d_m^2(P,Q)=\|\mu_m(P)-\mu_m(Q)\|^2\). Because the direct-sum levels are
orthogonal,
\[
  0\leq d^2(P,Q)-d_m^2(P,Q)
  =\sum_{n>m}2^{-n}\|p_P^{(n)}-p_Q^{(n)}\|_2^2
  \leq 2\sum_{n>m}2^{-n}=2^{1-m}.
\]
The inequality uses \(\|a\|_2^2\leq1\) for every probability vector and
nonnegativity of its inner product with another probability vector. For
\(K_\gamma(P,Q)=e^{-\gamma d^2(P,Q)}\) and its truncation
\(K_{\gamma,m}(P,Q)=e^{-\gamma d_m^2(P,Q)}\), monotonicity and the derivative
bound \(|(e^{-\gamma x})'|\leq\gamma\) for \(x\geq0\) give
\[
  0\leq K_{\gamma,m}(P,Q)-K_\gamma(P,Q)
  \leq \gamma 2^{1-m}.
\]
This is a uniform scalar-kernel approximation bound. At fixed \(q\), taking
\(m\) logarithmic in \(\gamma/\varepsilon\) suffices for kernel error at
most \(\varepsilon\), while K14's raw feature array has
\(\sum_{n=1}^{m}q^n\) coordinates, exponential in \(m\). The bound concerns
only pairwise kernel values. It does not bound next-token risk, estimation
error, or recursive-update error; the parity counterexample still rules out
exact closure of the truncated state for unrestricted processes. This
elementary tail estimate is not a new kernel or learning contribution.

The candidate fails both the originality gate and the fixed-memory implementation gate. No core implementation or experiment is warranted.

## 8. Final decision and lessons

**Decision: Rejected as a KSKBL core before implementation.** The predictive-law quotient is a sound behavioral target and the displayed Gaussian kernel is PSD. Its base prefix-kernel formula has exact component-level prior art in Hamzi and Hutter (2026, Eq. 16), up to the empty-prefix constant and infinite-path extension. The state semantics and exact conditioning update also substantially overlap kernel causal states and HSE-PSRs; the Gaussian transform is standard; and the natural exact feature is infinite-dimensional with no finite-horizon closed update. No substantive independent learning mechanism, finite-state approximation guarantee, or task-level advantage was established.

**New constraint:** Replacing “preserve history identity” with “preserve predictive equivalence” avoids an unnecessarily strong requirement, but it does not supply a new algorithm. Any future finite-state version must state the process family, maximum or effective prediction horizon, update closure, precision/memory budget, and a proved approximation or sufficiency guarantee. It must distinguish its update and learning objective from kernel causal states, HSE-PSRs, and finite-feature predictive-state filters.

## Sources

The finite-horizon dimension bound uses Brouwer's invariance-of-domain
theorem. The original journal scan and bibliographic caveat are recorded in
`../../FIXED_STATE_CHARACTERISTICNESS.md`. Its closest reviewed modern
dimension argument is Robert Jenkinson Alvarez, “Prediction Is Not a
Sufficient Memory State,” arXiv:2610.13881v1 (2026), Lemma 11 and Appendix
A.1, [primary full text](https://arxiv.org/html/2610.13881). This relation is
methodological prior art, not a claim that the process models are equivalent.

- I. J. Schoenberg, “Metric Spaces and Positive Definite Functions,” *Transactions of the American Mathematical Society* 44(3), 522–536 (1938), DOI [10.1090/S0002-9947-1938-1501980-0](https://doi.org/10.1090/S0002-9947-1938-1501980-0).
- Boumediene Hamzi and Marcus Hutter, “Category-Native Solomonoff Approximation: From Algorithmic Geometry to Kernels, Operators, and Induction,” *Entropy* 28(9), 1005 (2026), [DOI: 10.3390/e28091005](https://doi.org/10.3390/e28091005). Equation 16 gives the shared-prefix indicator feature kernel with \(2^{-|u|}\) weights. Only this component is used in the comparison; the paper's broader framework is not claimed equivalent to K14.
- Byron Boots, Geoffrey Gordon, and Arthur Gretton, “Hilbert Space Embeddings of Predictive State Representations,” UAI 2013, PMLR R11:45–54, [official proceedings](https://proceedings.mlr.press/r11/boots13a.html).
- Arthur Gretton, Karsten M. Borgwardt, Malte J. Rasch, Bernhard Schölkopf, and Alexander J. Smola, “A Kernel Two-Sample Test,” *Journal of Machine Learning Research* 13 (2012): 723–773, [official paper](https://jmlr.org/papers/v13/gretton12a.html). The paper gives the RKHS mean-embedding identity for MMD used in the displayed decomposition.
- Alexander Brodu and James P. Crutchfield, “Discovering Causal Structure with Reproducing-Kernel Hilbert Space \(\epsilon\)-Machines,” arXiv:2011.14821, [full text](https://arxiv.org/abs/2011.14821).
- See also the source-specific RFF-PSR, RPSP, and empirical kernel causal-state records in `../../KERNEL_CAUSAL_STATE_SCREEN.md`.
