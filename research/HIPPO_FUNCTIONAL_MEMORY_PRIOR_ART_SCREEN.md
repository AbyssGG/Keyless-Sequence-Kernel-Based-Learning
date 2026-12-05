# HiPPO functional memory prior-art screen

## Source and scope

Zhaodong Guo and Haoyun Feng, “HiPPO Functional Memory: Coordinate-Queryable
Attention for Irregular Time Series,” arXiv:2611.28465, submitted
2026-11-21. The official arXiv HTML was inspected, including the functional
write and coordinate-read equations, the finite-rank RKHS interpretation,
the stated relation to interdomain Gaussian processes, and the
content-conditioned encoder. The source-reported experiments were not
reproduced.

This screen asks whether a kernel-smoothed, fixed-rank representation of
causal history in a function space would by itself establish a distinct
KSKBL mechanism.

## Mathematical mechanism in the source

For an observed support \(P=(t_i)_{i=1}^N\), the paper maps time coordinates
using the observed minimum and range:

\[
a_P(t)=\frac{t-t_{\min}}{s_P},\qquad
t_{\min}=\min_i t_i,\quad
s_P=\max_i t_i-t_{\min}.
\]

The displayed normalization requires \(s_P>0\). The inspected mathematical
definition does not specify the all-equal-time boundary case, so this screen
does not infer how an implementation handles it.

It evaluates shifted Legendre basis functions on a reference grid and
smooths those features with a positive-semidefinite kernel \(k_\theta\).
Writing \(\Phi\) for the grid-by-basis matrix and \(K_\theta\) for the
corresponding kernel matrices, with \(G\) the reference-grid size, its
features and Gram matrix are

\[
\Psi_\theta(X)=G^{-1}K_\theta(X,\mathcal S)\Phi,\qquad
\psi_\theta(r)=G^{-1}\Phi^\top K_\theta(\mathcal S,r),
\]

\[
\mathsf G_\theta=G^{-2}\Phi^\top
K_\theta(\mathcal S,\mathcal S)\Phi,\qquad
\bar{\mathsf G}_\theta=\mathsf G_\theta+\epsilon I_M.
\]

For each head, value vectors are projected and written as

\[
\widetilde C_P=\Psi_\theta(P)^\top D_P V_P,\qquad
C_P=\operatorname{LN}(\widetilde C_P),\qquad
\bar{\mathsf G}_\theta B_P=C_P.
\]

At requested time coordinates \(R\), the memory is read as

\[
Y_R=\Psi_\theta(R)B_P
=\Psi_\theta(R)\bar{\mathsf G}_\theta^{-1}C_P.
\]

The paper identifies the features with finite-grid RKHS functionals and
\(\mathsf G_\theta=\mathsf H^\ast\mathsf H\succeq0\). The inverse-Gram read
places outputs in a subspace of dimension at most \(M\). These are precise
functional-memory semantics, not an online token-by-token state recurrence.

The complete encoder first applies masked multi-head self-attention with
explicit query, key, and value projections, then writes the resulting values
into the functional memory. The functional-memory operator itself uses
time-coordinate features for writing and coordinate queries for reading; it
does not retrieve individual past token contents by comparing a current
content query with token-indexed addresses. In isolation, this operator is
compatible with the repository's operational Keyless condition. The full
attention encoder does not meet that condition because its pre-write
self-attention performs query-key retrieval.

This means the functional-memory layer itself is direct prior art for a
kernel-dependent, fixed-rank, coordinate-readable history representation
that does not use token-address retrieval. Removing the self-attention block
from the published model would isolate this existing mechanism; it would not
make the functional-memory operator a new KSKBL contribution.

## Kernel and sequence-model interpretation

The source's \(k_\theta\) is a positive-semidefinite kernel on time
coordinates and directly affects the write and read feature maps. Its
interdomain-feature formulation is based on established sparse
Gaussian-process constructions and HiPPO projections.

For a fixed parameter setting, let \(H\) denote an observed history and set
\(z_\theta(H)=\operatorname{vec}(B_H)\), where \(B_H\) is its retained
functional state. The induced history similarity

\[
k_{\mathrm{state}}(H,H')
=z_\theta(H)^\top z_\theta(H')
\]

is positive semidefinite because, for any histories \(H_1,\ldots,H_n\) and
real coefficients \(c_1,\ldots,c_n\),

\[
\sum_{i,j=1}^n c_i c_j k_{\mathrm{state}}(H_i,H_j)
=\left\|\sum_{i=1}^n c_i z_\theta(H_i)\right\|_2^2\geq0.
\]

This is an audit-derived, standard state-feature kernel, not a separate
kernel-learning objective stated by the paper. The base time-coordinate
kernel changes \(B_H\), so it also changes this induced history similarity
and is load-bearing in inference.

This is a genuine kernel-dependent functional memory operator, not a kernel
term added only to a loss or final classifier. It is therefore close to
KSKBL's kernel-load-bearing requirement. Its kernel is defined on time
coordinates, while the induced history similarity is a standard state
feature inner product; neither fact supplies the project's missing
candidate-specific causal append update or next-token learning analysis.

The paper therefore supplies strong mechanism-level prior art for a
kernel-dependent, keyless functional-history operator, even though its
complete encoder adds token-addressed self-attention. It does not state the
induced state-feature kernel as a separate kernel-learning objective, and
the inspected method does not give an exact causal append-state update
trained by next-token prediction. For forecasting, the paper encodes only
the permitted observed history, so its batch input/output mapping is causal
with respect to that support. The limitation identified here is the lack of
an exact incremental recurrence for the published state construction, not
the absence of any causal use.

## Recurrent kernel projections in OHSVGP

The lack of an append recurrence in HiPPO Functional Memory does not leave
recurrent kernelized HiPPO projections unoccupied. Chen et al.'s Online
HiPPO Sparse Variational Gaussian Process (OHSVGP; NeurIPS 2025) treats
time-varying HiPPO projections as interdomain inducing variables:

\[
u_m^{(t)}=\int f(x)\phi_m^{(t)}(x)\,dx.
\]

For an observation input \(x_n\), define the column vector
\(q_n^{(t)}=([K_{fu}^{(t)}]_{n,:})^\top\in\mathbb R^M\). Its entries are

\[
[q_n^{(t)}]_m=[K_{fu}^{(t)}]_{n,m}
=\int k(x_n,x)\phi_m^{(t)}(x)\,dx.
\]

The paper states that this prior cross-covariance evolves by the HiPPO
operator. In dimensionally consistent column-vector notation, the evolution
is

\[
\frac{d}{dt}q_n^{(t)}
=A(t)q_n^{(t)}+B(t)k(x_n,t).
\]

The paper prints Eq. 4 with \([K_{fu}^{(t)}]_{n,:}\) and left matrix
multiplication. Its discretization in Eq. 5 uses the same convention. Since
the paper calls this an \(M\)-entry row, the notation is dimensionally
ambiguous under standard row-vector conventions; this screen records the
column-vector interpretation rather than silently reproducing the
ambiguity.

Discretizing this ODE yields an online recurrence. The inducing covariance
\(K_{uu}^{(t)}\) has a separate matrix evolution. The paper gives its
direct ODE and a random-Fourier-feature (RFF) approximation that evolves
the feature integrals recurrently. In Appendix B.2.2, the authors report
that the direct covariance ODE is empirically less stable than the RFF
approach. They attribute this to the Lyapunov operator
\(X\mapsto A(t)X+XA(t)^\top\), whose eigenvalues are sums
\(\lambda_i+\lambda_j\), compared with the single-vector operator used in
the RFF route; they describe the direct system as stiff and poorly
conditioned. These are source-reported results, not independently
reproduced here.

This is equation-level prior art for updating HiPPO-induced kernel
cross-covariances and covariance geometry as the history interval evolves.
It prevents treating “make kernel-smoothed polynomial history features
recurrent” or “recursively update the kernel Gram geometry” as sufficient
novelty claims. OHSVGP is an online probabilistic GP method: its state
contains inducing-variable posterior and covariance quantities. HiPPO-FM
instead writes deterministic neural values into a finite functional state
and applies a neural task loss. These are different model classes and
objectives. The OHSVGP paper is not terminology-labeled as Keyless, but an
equation-level application of the repository's operational criteria
indicates that its online time-series model meets the broad Keyless,
Sequence, Kernel-Based, and Learning predicates: it does not address stored
token contents by token-indexed query matching; its HiPPO projections and
online updates are time ordered; the GP kernel matrices determine the
inducing state and prediction; and the data update a variational posterior.
This inference applies to the online temporal setting, not to every
continual-learning task where the paper may impose a pseudo-order. OHSVGP is
therefore direct prior art for the broad keyless sequence-kernel-learning
category. Its distinction as a probabilistic GP rather than the project's
target neural architecture narrows the model-class claim but does not erase
that broad mechanism overlap. The reviewed equations still do not establish
complete-model equivalence to an unspecified KSKBL neural learner.

The Gaussian-process kernel is defined over process inputs \(x\) (time
coordinates in the one-dimensional forecasting setting); the full-history
memory comes from time-varying interdomain basis functionals and their
variational posterior. The paper does not define a pairwise Mercer kernel
\(k(H,H')\) directly between complete sequence histories. Thus, the broad
operational category overlap is not evidence of a complete-history kernel
or of full-model equivalence to KSKBL.

### Classification under the kernel operationality gate

The gate allows an explicit causal history representation as an alternative
to a scalar kernel over ordered prefixes. OHSVGP's time-varying interdomain
variables are explicit functionals of the latent process history, and the
kernel covariances of those functionals participate in online posterior
updates and prediction. Therefore, the absence of a displayed pairwise
history kernel is not a reason to exclude OHSVGP from broad kernel-dependent
sequence-learning prior art. The paper does not, however, define an
arbitrary observed-history feature lift or establish complete-model
equivalence to the project's target neural learner. The broad category
classification and the narrower candidate-admission/equivalence questions
must remain separate.

## Variational state transfer and objective

The recurrent kernel statistics are part of an online sparse variational
Gaussian-process learner, not merely a feature recurrence. At a task/time
boundary \(t_1\), let the previous posterior be
\(q_{t_1}(u_{t_1})\). At \(t_2>t_1\), the method introduces a current
variational posterior \(q_{t_2}(u_{t_2})\) and transfers it into the old
inducing-variable coordinates using

\[
\widetilde q_{t_2}(u_{t_1})
=\int p_{t_2}(u_{t_1}\mid u_{t_2})q_{t_2}(u_{t_2})\,du_{t_2}.
\]

Its online objective (Eq. 3) is

\[
\begin{aligned}
\mathcal J_{t_2}={}&
\sum_{i\in\mathcal D_{t_2}}
\mathbb E_{q_{t_2}(f_i)}[\log p_{t_2}(y_i\mid f_i)]\\
&+\operatorname{KL}(\widetilde q_{t_2}(u_{t_1})\Vert p_{t_1}(u_{t_1}))
-\operatorname{KL}(\widetilde q_{t_2}(u_{t_1})\Vert q_{t_1}(u_{t_1}))\\
&-\operatorname{KL}(q_{t_2}(u_{t_2})\Vert p_{t_2}(u_{t_2})).
\end{aligned}
\]

Thus the new batch likelihood, current GP prior, and transported previous
posterior all affect learning. This is a substantive online-learning
mechanism and strengthens the broad category overlap above. It remains an
online variational GP objective, not a deterministic neural next-token loss.

### Gaussian transport identity and printed-algorithm inconsistency

The conditional-Gaussian definition gives a direct check on the transport
formulas. Suppose the joint prior at \(t_2\) is zero-mean Gaussian with
covariance blocks

\[
\operatorname{Cov}\!\begin{pmatrix}u_{t_1}\\u_{t_2}\end{pmatrix}
=\begin{pmatrix}K_{11}&K_{12}\\K_{21}&K_{22}\end{pmatrix},
\qquad K_{21}=K_{12}^{\top},
\]

Assume \(K_{22}\) is nonsingular and
\(q_{t_2}(u_{t_2})=\mathcal N(m_2,S_2)\). Standard Gaussian conditioning
gives
\[
p(u_{t_1}\mid u_{t_2})
=\mathcal N(Au_{t_2},\Sigma),\qquad
A=K_{12}K_{22}^{-1},\qquad
\Sigma=K_{11}-K_{12}K_{22}^{-1}K_{21}.
\]
Equivalently, the conditional draw can be written as
\(u_{t_1}=Au_{t_2}+\varepsilon\), where
\(\varepsilon\sim\mathcal N(0,\Sigma)\) is independent of \(u_{t_2}\).
Marginalizing this affine Gaussian under
\(q_{t_2}(u_{t_2})=\mathcal N(m_2,S_2)\) gives

\[
\widetilde m=K_{12}K_{22}^{-1}m_2,
\]

\[
\widetilde S=K_{11}-K_{12}K_{22}^{-1}K_{21}
+K_{12}K_{22}^{-1}S_2K_{22}^{-1}K_{21}.
\]

The equations in Appendix E, Algorithm 2, as typeset in the inspected
arXiv v4 source omit \(K_{22}^{-1}\) in the mean transport and omit the
corresponding inverse factors in the covariance's posterior-uncertainty
term. In the source archive, the printed terms are
\(\widetilde m_{\mathrm{Alg2}}=K_{12}K_{22}m_2\) and
\(K_{12}K_{22}S_2K_{22}^{\top}K_{21}\), respectively. The main-text
definition of \(\widetilde q\) implies the formulas above under the stated
Gaussian assumptions. This is an apparent equation-level inconsistency in
the printed pseudocode; this audit did not inspect the released
implementation or determine whether the omission is a typesetting error.
Therefore, the objective and intended transport are prior art, but the
literal Appendix E transport lines are not treated as a verified executable
recurrence.

### Retained-state scale

For one scalar-output GP with \(M\) inducing variables, the variational mean
has \(M\) entries, while its full covariance \(S\) and prior covariance
\(K_{uu}\) each have \(M^2\) entries. A task-boundary transport also uses
cross-covariance blocks of size \(M\times M\). The retained dense state is
therefore \(O(M^2)\) per GP output, independent of the total history length
when \(M\) is fixed; a new batch of \(B\) observations additionally needs
cross-covariance working storage of size \(B\times M\). Independent latent
GP outputs multiply this storage by their count. This shape-based accounting
does not establish a speed advantage or a minimal-memory implementation.

## Functional approximation bound

The paper also separates function-space coverage error from learned-memory
mismatch. Let \(u_m=\mathcal L_m^G f\) be the exact functional values of
\(f\in\mathcal H_{k_\theta}\), let
\(\Gamma_\epsilon=(\mathsf G_\theta+\epsilon I)^{-1}\), and let
\(\widehat u\) be the learned memory. For \(\epsilon>0\), or for
\(\epsilon=0\) when \(\mathsf G_\theta\) is nonsingular, its bound is

\[
\left|f(r)-\psi_\theta(r)^\top\Gamma_\epsilon\widehat u\right|
\leq
\|f\|_{\mathcal H_{k_\theta}}\sqrt{c_\epsilon(r)}
+\|\psi_\theta(r)^\top\Gamma_\epsilon\|_2
\|\widehat u-u\|_2,
\]

\[
c_\epsilon(r)=k_\theta(r,r)-
\psi_\theta(r)^\top\Gamma_\epsilon\psi_\theta(r)\geq0.
\]

The first term depends on the finite function subspace and query coverage;
the second depends on memory estimation error and the readout norm. This is
a source-established, scoped approximation result. It does not bound
next-token prediction risk, prove a streaming state update, or establish
novelty for KSKBL.

## Streaming boundary

The paper's normalized coordinate \(a_P(t)\) depends on the full observed
support. If \(t_{\min}\) stays fixed and a new observation increases
\(s_P\), then every previous coordinate \(a_P(t_i)\) changes. Because
\(\Psi_\theta(P)\) is evaluated at those coordinates, an update that merely
adds the newest feature contribution is not an exact implementation of the
published equations under this changing normalization. The paper presents
an encode-then-query operator over the supplied support; it does not specify
an exact streaming recurrence for this case.

This observation is not an impossibility theorem. A different time
parameterization, a transformable sufficient state, a fixed coordinate
system, or recomputation could change the conclusion. Layer normalization
also makes the normalized memory itself nonlinear in the accumulated write;
storing raw writes and normalizing after an update is a possible engineering
choice, but is not the recurrence specified in the paper.

## Adversarial comparison and disposition

- **Full model does not meet Keyless:** the complete encoder includes
  query-key self-attention. The functional-memory layer in isolation is
  compatible with the repository's Keyless criterion, making it direct
  mechanism-level prior art for that subset.
- **Strong component overlap:** kernel-smoothed basis features, a Gram
  correction, fixed-rank history storage, and coordinate-dependent RKHS
  reads are established in this source, with related HiPPO-induced kernel
  memory in Online HiPPO Sparse Variational Gaussian Processes. In its
  temporal online setting, OHSVGP also occupies the broad keyless sequence-
  kernel-learning category under this repository's operational tests.
- **No exact streaming recurrence:** the method computes functionals over
  a supplied support and uses support-dependent coordinate normalization.
  It can be applied causally to a permitted history, but no token-by-token
  append recurrence is established by the inspected method. OHSVGP supplies
  related recurrent kernel-functional updates, so this omission alone is not
  a novelty gap.
- **No candidate opened:** there is no K15 formula or implementation to
  compare. Missing streaming or causal-learning details in prior work do not
  by themselves establish a research gap or originality.

**Disposition:** Record this as direct prior art for the standalone
kernel-dependent functional-memory operator and as a design constraint. It
eliminates the operator itself, or a version obtained only by removing its
pre-write attention, as a sufficient originality claim. It does not reject
or admit an unspecified KSKBL learner. OHSVGP additionally occupies the
broad keyless sequence-kernel-learning category in its temporal online
setting, without establishing complete-model equivalence to a neural
KSKBL architecture. No code, test, benchmark, training run, or experiment
was created. Human review remains pending; the search is targeted rather
than exhaustive.

## Related primary sources

- Guo and Feng (2026), [HiPPO Functional Memory](https://arxiv.org/abs/2611.28465).
  Official arXiv HTML inspected.
- Chen et al. (2025), [Recurrent Memory for Online Interdomain Gaussian
  Processes](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c402501846f9fe03e2cac015b3f0e6b-Abstract-Conference.html).
  See also the [official arXiv full text](https://arxiv.org/abs/2502.08736).
  The project already records this HiPPO-induced interdomain GP mechanism.
- Gu et al. (2020), [HiPPO: Recurrent Memory with Optimal Polynomial
  Projections](https://arxiv.org/abs/2008.07669).
- Kiyohara et al. (2026), [Interdomain Attention: Beyond Token-Level
  Key-Value Memory](https://arxiv.org/abs/2605.24330), which maps kernel
  query/key features and values into recurrent SSM memory and performs
  query-conditioned retrieval. Existing KSKBL records classify this as
  prior art for kernel features plus fixed recurrent memory, not as a
  Keyless mechanism.

The cited papers' experiments were not independently reproduced. No
third-party code, data, figures, or results were copied.
