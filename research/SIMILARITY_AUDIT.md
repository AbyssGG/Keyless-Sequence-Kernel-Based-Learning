# Mathematical similarity audit

## Current core implementation cross-check — 2026-12-06

The implemented `KSKBLSequenceClassifier` embeds tokens, treats the embedded
vectors (optionally with a clock channel) as path increments, updates the
standard truncated path-signature state, and applies a linear classifier to
the final prefix feature. This was checked against the current source in
`kskbl/core.py` and `kskbl/model.py` and against primary literature.

The central state/feature mechanism is established prior art, not a new
KSKBL operator. Király and Oberhauser's sequential-kernel framework uses
ordered signature features for sequence learning and establishes the
signature-induced kernel family ([JMLR 2019](https://www.jmlr.org/papers/v20/16-314.html)).
Tóth, Dela Cruz, and Oberhauser describe the truncated signature-kernel
recurrence and its Chen-identity basis, and separately give recursive
TensorSketch signature features in Eqs. 31–36 ([KSig guide, 2025](https://arxiv.org/abs/2501.07145)).
The current classifier's explicit feature inner product is positive
semidefinite by the ordinary feature-map argument; that property does not
make the feature map or recurrence novel.

The log-signature variant also inherits established log-signature
calculations and sequence-model use: Logsig-RNN defines a log-signature
sequence layer paired with recurrent networks ([Liao et al., BMVC 2021](https://discovery.ucl.ac.uk/id/eprint/10138576/)).
This is component/model-family overlap, not a finding that its complete
network is equation-for-equation identical to E1. E2's exact-area / sketched-
endpoint allocation remains a scoped attributed specialization; the reviewed
sources do not establish full equation-level equivalence or independent
research value. E4's recursive TensorSketch signature-feature recurrence is
directly present in KSig; its exact level allocation is only an unverified
delta, not a novelty result.

**Conclusion:** the current KSKBL package has no admitted original core. The
principal sequence update and kernel feature family have already been
studied. The token-embedding / optional-clock / linear-readout wrapper is a
specific implementation configuration; this review did not establish that
the complete wrapper is identical to one named prior model, but it also found
no substantive independent core contribution in that configuration. The
conclusion is scoped to the inspected code and sources, not a global novelty
certificate. K13 remains rejected as a distinct core; E1–E4 remain
attributed variants or experiments. Human review remains pending.

## E4 recursive third-level signature TensorSketch — 2026-12-06

The E4 recurrence is obtained by applying a fixed TensorSketch to the
standard depth-three Chen update and replacing rank-one tensor products with
circular convolutions of CountSketch vectors. KSig (Tóth et al., 2025,
Section 3.5, Eqs. 31–36) already presents recursive TensorSketch signature
features. The core projected recurrence is established prior art. E4's
specific allocation keeps levels zero through two exact and sketches level
three; this scoped difference has not been exhaustively screened and is not
an originality claim.

Tests verify prefix-by-prefix equality to the same projection of the dense
third-level state, input-gradient agreement, and a fixed-map PSD Gram
property. Three fixed-one-hot task splits showed accuracy decreasing as the
sketch width shrank. A CPU core-forward pilot showed lower median times in
the measured shapes than the repository's direct dense reference, but the
comparison is narrow and does not establish optimized or end-to-end
performance. E4 remains an attributed adaptation with Potential Overlap.
See its derivation and focused prior-art screen.

Follow-up task probes do not change this mathematical classification. With
trainable embeddings E4 scored below dense depth three on three fresh seeds
and fit weakly. With a frozen one-hot lift on a separate seed set, E4
accuracy increased with sketch width but remained below dense depth three.
At R=1,024, feature width fell by 84.7% with a 5.08-point mean accuracy
difference. These are scoped engineering results; the recursive mechanism
remains attributed to the KSig TensorSketch signature-feature construction.

## E3 third-level signature CountSketch readout — 2026-12-06

E3 applies a fixed one-sparse CountSketch projection only to the dense
third-level signature feature and keeps the lower levels exact. This is a
direct use of established CountSketch and projected-signature mechanisms.
For each fixed projection the output inner product remains PSD; averaging
over independent hash/sign draws recovers the exact feature inner product in
expectation. The experiment measures only task accuracy and readout parameter
count on three mapping splits. R=512 reduced readout parameters by 43.9% with
a 6.9-point mean accuracy decrease from the dense depth-three readout. The
dense signature state is still computed, so there is no core-memory or
runtime result. Classification: Potential Overlap; no originality finding.
See E3 and its focused prior-art screen.

## E2 selective degree-two TensorSketch — 2026-12-06

E2 decomposes the standard depth-two signature level into its symmetric
endpoint term and antisymmetric path-area term. It retains the latter
exactly and applies the established TensorSketch map to the rank-one
symmetric term. KSig already applies recursive TensorSketch to signature
features, so the core projection is direct prior art. The selective
allocation is an attributed specialization; no Distinct Candidate finding
is made. Across three fixed path samples and 40 maps per sample, a sweep at
dimensions 2, 4, and 8 found dimension-dependent crossovers. E2 was lower at
some intermediate widths for dimensions 4 and 8; the whole-level sketch was
lower at the largest tested width for dimension 2. The one-token quadratic
probe tied in mean accuracy at 0.9875. That task does not test ordering, and
the kernel study does not measure runtime. A separate end-to-end five-seed
event-order task also reached
1.0 test accuracy for K13, E1, and both E2 widths on four held-out examples
per split from the same finite 20-sequence dataset. E2 matched the baselines;
it did not improve task accuracy or establish generalization. Pham and Pagh's
degree-two TensorSketch variance bound applies to the fixed-input quadratic
component after E2's one-half scaling. Exhaustive enumeration also shows
that the exact generic CountSketch variance formula cannot be transferred
unchanged to TensorSketch's structured maps. This is attributed theory and a
counterexample, not a new KSKBL theorem. See the E2 candidate, P219, and its
scoped prior-art screen.

The follow-up review of Ghanem and Finkbeiner (2026), arXiv:2611.13005v1,
adds direct prior art for the second-level symmetric / antisymmetric
signature decomposition. Their depth-two signature/log-signature ablation
found little accuracy change from omitting the symmetric coordinates on
three program-induction domains. Their paper does not use TensorSketch or
E2's hybrid feature map, so it does not prove complete equation-level
equivalence. It does remove any basis for treating the component split
itself as a KSKBL contribution and leaves the utility of E2's exact-area /
sketched-endpoint allocation unproven. See P220 and the updated E2 prior-art
screen.

Cuchiero et al. (2021) and Compagnoni et al. (2023) establish random
low-dimensional projections of signature-derived states and features. The
anonymized ICLR 2022 submission *Randomized Signature Layers for Signal
Extraction in Time Series Data* gives a concrete low-dimensional random
vector-field reservoir and evaluates its sequence-classification use. This
is direct feature-family prior art; its state equation is not E2's
TensorSketch block operator. The relation between this anonymized submission
and arXiv:2201.00384 is not verified, so they are not counted as separate
independent works here. The
E2 feature map can itself be written as a block-structured linear projection
of the standard depth-two signature components: identity blocks for the
constant, first-level endpoint, and Lie area, with TensorSketch on the
symmetric rank-one endpoint block. This places E2 in the established
projected-signature family. The inspected papers do not state E2's precise
block map, so this is scoped family overlap rather than complete equation-
level equivalence. No projection-principle novelty is claimed. See the E2
prior-art screen.

The 30-seed endpoint/area teacher probe gives a narrow capability result:
E2 exceeds the equal-width whole-level CountSketch on the designed task at
all tested budgets for dimensions 4 and 8, while the exact full signature
remains strongest. Dimension-2 intervals include zero at the two largest
tested sketch widths. Because the teacher was built from the same components
that E2 selectively preserves, the result does not establish general utility
or novelty. See P221 and `research/E2_AREA_ENDPOINT_ALLOCATION.md`.

## E1: step-two log-signature feature kernel — 2026-12-06

E1 uses the standard depth-two BCH update in compact log-signature
coordinates. The Lie coordinates reduce the stored state and explicit
feature width, while the inner product over those coordinates defines a
different PSD kernel from K13's ordinary signature inner product. The
signature and log-signature states are exactly interconvertible through
depth two, but their linear readout classes and feature metrics differ.
Liao et al.'s Logsig-RNN, Nygaard's PyTorch pathsig library, and Oury et
al.'s LogSig-SSM are direct prior art for log-signature sequence features
and compression. E1 is an attributed adaptation, not a Distinct Candidate
or originality finding. See
candidates/E1_LOGSIGNATURE_FEATURE_KERNEL.md and
LOGSIGNATURE_FEATURE_KERNEL_PRIOR_ART_SCREEN.md.

## Truncated-signature baseline implementation — K13 status unchanged

The native PyTorch implementation in kskbl/core.py and kskbl/model.py
implements K13's established truncated signature feature map and linear
readout. It is now an attributed baseline under the clarified contribution
scope; it remains rejected as a distinct or novel KSKBL core. The finite
feature inner product is PSD by the explicit feature map. Its passing tests
and one tiny sequence-order experiment validate the implementation and that
task only. See K13's derivation and docs/SIGNATURE_BASELINE.md.

## MaRK context-conditioned SSM modulation — P215

MaRK maps a diffusion-time context into bounded changes of SSM parameters
\((A,B,C,D,\Delta)\), using Hypernet, Chebyshev, or DCT parameterizations.
Its Markov sequence \(C'\bar A'^k\bar B'\) is an input-output impulse
response, not a symmetric PSD function on prefix pairs. The adapter
parameterizations are not shown to be Mercer kernels over sequences, and
CART's geometric token-distance weighting acts in the training loss. The
evaluated Hydra BERT backbone is bidirectional, so this source does not
establish causal streaming. This is adjacent operator-conditioning prior
art and a terminology boundary, not a full-model equivalence claim. Reported
results were not reproduced. See P215 and MARK_PRIOR_ART_SCREEN.md.

## MinMax Recurrent Neural Cascades — P214

MinMax RNC updates a recurrent state by \(x_t=R(u_t)\otimes x_{t-1}\oplus
s(u_t)\), with max/min algebra and cascade composition. This is an
address-free sequence recurrence with an associative scan formulation, so
it is relevant prior art for bounded-state and parallel recurrent claims.
The inspected mechanism does not define a positive-definite sequence
kernel or a kernel-dependent read/update and is not a KSKBL core. No
complete-model equivalence to K0–K18 is asserted, and source-reported
experiments were not reproduced. See P214 and
`MINMAX_RNC_PRIOR_ART_SCREEN.md`.

## Kernel-attention capacity and symmetric-cone features — P213

Opazo's lower bound applies to normalized nonnegative kernel-attention
heads under exact task, error, and feature assumptions; it is not a general
bound for recurrent keyless sequence learners. KATA uses
\(S_t=\sum_{i\le t}\psi(k_i)v_i^\top\),
\(Z_t=\sum_{i\le t}\psi(k_i)\), and a read contracted by \(\psi(q_t)\).
Its cone-constrained token kernel and capacity analysis are direct attention
prior art, while the query-to-key read fails the strict Keyless rule and the
token kernel is not the required complete-prefix kernel. This is not a
complete-model equivalence claim. Neither source's reported experiments
were reproduced. See P213 and
`KERNEL_ATTENTION_CAPACITY_PRIOR_ART_SCREEN.md`.

## Generalized Residual Closure — P212

GRC's finite Hankel–Schur test predicts a new past–future relation entry as
\(c^\top H^{-1}b\); block elimination gives the stated rank increase exactly
when the scalar Schur residual is nonzero, assuming invertible \(H\). This
is a standard rank identity and is explicitly connected by the source to
predictive-state, spectral system-identification, and weighted-automata
methods. Its \(K_{\rm plast}=BP_HB^\top\) is a positive-semidefinite
response-space update operator that specializes to the NTK, not a scalar
Mercer kernel on sequence-prefix pairs. The paper's callable-relation use of
“kernel” does not establish KSKBL's sequence-kernel requirement. This is
component-level overlap and a terminology boundary, not full-paper
equivalence or a complete originality judgment. No KSKBL candidate is
admitted. See P212 and
`GENERALIZED_RESIDUAL_CLOSURE_PRIOR_ART_SCREEN.md`.
## Streaming Recurrent Memory — P211

SRM maintains a fixed content matrix and reads it as \(q_t^\top H_t\), where
\(H_t\) is the decayed sum of stored key-value outer products. Unrolling the
recurrence shows that each historical value is weighted by the current query
matched against its decayed key. A separate Householder state tracks
noncommuting order-sensitive transformations but does not replace this read.
This is adjacent prior art for fixed content-time writes plus a separate
tracking channel; it is not Keyless and does not specify a complete-prefix
Mercer kernel. No complete-model equivalence or KSKBL candidate is asserted.
See P211 and `STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md`.

## Query-conditioned delta state evolution — P210

Q-Delta defines a mixed direction \(x_t=k_t+\lambda_tq_t\) and updates
\[
S_t=\alpha_tS_{t-1}
  +\beta_t(v_t-\alpha_tS_{t-1}x_t)k_t^\top.
\]
This is query-dependent feedback in a key-directed delta write, not a
Keyless state read. The model reads \(S_tq_t\); its prior-state read expands
to weights \(q_t^\top\tilde k_{\tau,t}\) on past values, where
\(\tilde k_{\tau,t}\) is the key transformed by subsequent state
transitions. The recurrence therefore retains function-level query-to-key
retrieval. Q-Delta does not specify a positive-definite kernel over complete
ordered prefixes. The paper's query-feedback update is direct mechanism
prior art, but this is not full-model equivalence to a KSKBL candidate. See
P210 and `Q_DELTA_PRIOR_ART_SCREEN.md`.

## Factorized Hadamard attention and lifted tensor memory — P206–P208

For $A_{ij}=(q_i^{(1)\top}k_j^{(1)})(q_i^{(2)\top}k_j^{(2)})$, define
\(\tilde q_i=q_i^{(1)}\otimes q_i^{(2)}\) and
\(\tilde k_j=k_j^{(1)}\otimes k_j^{(2)}\). Then
\(A_{ij}=\tilde q_i^\top\tilde k_j\), and the causal numerator is
\(\tilde q_t^\top\sum_{j\le t}\tilde k_jv_j^\top\). Reshaping this lifted
state as a three-way tensor gives the same rank-one write/read operator as
TLA under aligned maps. This is exact core-operator equivalence, not a claim
that complete models are equivalent. HLA v1 (2026-02-12) already defines the
shared-query F-factor score and additive lifted context state; the F=2 case
covers the tied-query subfamily of TLA's two-query form, subject to matched
features, causal mask, and normalization. HOLA v2 gives the later
factor-untied form and a rank ceiling for tied query factors. Its v2 revision
postdates TLA v1. Based/TaylorShift include the tied quadratic Taylor
component, but their full degree-two Taylor scores also contain constant and
linear terms. PolySketchFormer supplies related prior art for higher-degree
polynomial attention using sketches. All use query-key retrieval and fail
strict Keyless; no complete-prefix Mercer kernel is established. See P206–P208
and `HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`.

## Triadic Linear Attention and RunningTensor — P205

Let TLA state coordinates be (T[a,e,b]) and RunningTensor coordinates be
(S[b,a,e]). The invertible permutation (T[a,e,b]=S[b,a,e]) maps the
updates (k\otimes k'\otimes v) and (v\otimes k\otimes r) exactly when
(k'=r); it also maps their two-query reads token by token. This proves
equivalence of the additive core operators. If state decay is scalar across
all modes, their residual delta writes also map exactly under matched
features and write gates. TLA's per-slice decay is a broader variant, and
the complete layer stacks are not thereby equivalent. Both read historical
values through query-key/address scores and fail the strict Keyless gate.
TLA also cites the established tensor-product representation family and a
2018 RNN with third-order tensor-product memory for graph traversal. This is
component-level precedent, not a proof of full-model equivalence to TLA.
See P205 and `TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md`.

## RunningTensor higher-order memory — P203

RunningTensor stores (v_i\otimes k_i\otimes r_i) and reads it with two
query vectors, producing the token score
((k_i^\top q_t)(r_i^\top u_t)). It is direct prior art for higher-order
recurrent memory and multi-axis query-address retrieval. Under tied feature
maps the score is a tensor-product feature inner product; separate
query/key/address projections do not guarantee a symmetric PSD kernel on
raw sequences, and the source does not define a Mercer kernel over complete
prefixes. The output remains query-addressed over historical values, so the
operator fails the strict Keyless criterion. No equivalence to K0–K18 is
asserted. See P203 and
`RUNNINGTENSOR_PRIOR_ART_SCREEN.md`.

## Innovation-driven Kalman-gain selection — P202

KOSLM and KOSS use an innovation between current input and predicted state
to parameterize a gain that modulates recurrent/state-space transitions.
This is direct prior art for broad innovation-driven selective state
updates. Neither reviewed source defines an operative positive-definite
sequence kernel. KOSS's DFT derivative uses a whole sequence/window and does
not establish strict tokenwise streaming. No complete-model equivalence to a
KSKBL candidate is asserted. See
`KALMAN_GAIN_SELECTIVITY_PRIOR_ART_SCREEN.md` and P202.

## Kernel Bayes filter and recursive belief state — P198

Fukumizu, Song, and Gretton (2013) formulate Kernel Bayes' Rule for
nonparametric posterior mean embeddings and apply it to state-space
filtering. Xu et al. (2022) develop an importance-weighted estimator and
give a causal kernel Bayes Filter whose state after each observation is a
weighted sum of latent-state features. A learned transition conditional
operator propagates that embedding to the next latent time step. The current
observation queries fixed training samples, not token-indexed values from
the active stream; the support-dependent coefficient vector and Gram
matrices remain part of the model cost.

This is direct family-level prior art for recursive kernel belief-state
updates and explains why finite-horizon marginal embeddings need not be
recursively sufficient. It is not a generic autoregressive predictor, a
support-independent fixed-width state, or a complete-model equivalent to
K0–K18. See P198 and
`KERNEL_BAYES_FILTER_PRIOR_ART_SCREEN.md`.

## Online KKL-KPCA state map — P196

Tang (2023) supplies direct prior art for the causal composition
`measured output -> KKL observer state -> online kernel-PCA coordinates`.
The KPCA read is an explicit sum of current-to-support Mercer-kernel values
weighted by learned principal-component coefficients. Its dictionary is
grown from observer states sampled from the active stream; a novelty
residual triggers support insertion, with a recursive inverse-Gram update.
This is broader than a fixed KKL recurrence with an offline KRR readout
(P195), while the wider kernel state-space sequence-model family is already
prior art from Siyahjani et al. (2014) and Motiian et al. (2017). Tang's
specific KKL-to-KPCA realization is not a generic next-token predictor, and
no full-model equivalence to K0–K18 is shown.

The supports are history-derived and queried, but the sum returns component
coordinates rather than stored historical output values. Therefore the
source is **Potential Overlap** under the project's exact Keyless rule: it
cannot be cleared as support-separated, and the available equations do not
prove token-value retrieval. Its finite dictionary claim also depends on a
compact observer-state domain and novelty threshold; memory includes the
dictionary, inverse Gram matrix, and component coefficients. See P196 and
`KERNEL_KKL_KPCA_ONLINE_PRIOR_ART_SCREEN.md`.

## KKL observer state with kernel ridge readout — P195

Tang's data-driven observer updates a fixed-dimensional state causally and
uses a state-space Mercer kernel in its learned inference readout. The
pullback through the causal state map is PSD on observed prefixes. This is
substantive broad-category overlap for keyless causal state plus operative
kernel readout. The kernel read uses dataset-level support states; it does
not retrieve past token contents from a per-stream address cache. The source
does not define a generic sequence learner. This screen does not decide
equivalence to any individual K0–K18 candidate. At order one, its recurrence
matches K0's scalar accumulation after the invertible scale
\(s=z/(1-\beta)\); the KRR physical-state readout is not K0's identity
readout. This is a component match only. See
`KERNEL_KKL_OBSERVER_PRIOR_ART_SCREEN.md`.

## Adaptive fractional-order history — P192

LOFT-RNN's accessible equations describe a state/input-conditioned order in
a Caputo history recurrence. NvoFDE (AAAI-25, 2025) already uses an order
depending on time and hidden features; Huang et al. (2020) provide earlier
variable-order fractional recurrent-network prior art. This is component-
family overlap and rules out treating “learn an order to adapt fractional
memory” alone as a KSKBL novelty claim. It does not prove full-model
equivalence. The LOFT-RNN source's exact publication timeline is unresolved,
and direct full-text access failed. The available records do not show a PSD
sequence-domain Gram kernel participating in the model; fractional history
weights alone do not establish one. The abstract reports \(O(N^2d)\) direct
untruncated history computation. See `LOFT_RNN_PRIOR_ART_AUDIT.md`.
NvoFDE's variable-order Caputo and fractional-integral branches are not
generically inverse; the operator-level counterexample is in P193 and
`NVOFDE_VARIABLE_ORDER_OPERATOR_AUDIT.md`.

## Echo and constant-state kernel-ridge retrieval

Echo (Sridhar and Johansen, CAIS 2026; DOI
[10.1145/3786335.3813146](https://doi.org/10.1145/3786335.3813146)) is
adjacent prior art for fixed-statistic kernel-ridge retrieval and
cross-temporal operator estimation. It projects inputs into explicit keys
and queries, so it does not satisfy the repository's strict Keyless gate.
Its linear-kernel ridge component does not establish a Mercer sequence
kernel over complete histories, and no complete-model equivalence to K0–K18
is asserted. The source equations also expose a potential causal leak when
the full-sequence maximum key norm is used with fixed ridge regularization;
see P191 and `ECHO_PRIOR_ART_CAUSALITY_AUDIT.md`.

## Initial-state sensitivity Gram — 2026-12-05

For a sequence \(u=(x_1,\ldots,x_N)\), let \(F_u\) be the composition of
its causal state transitions and \(J_u=DF_u(s_\star)\). The proposed
similarity \(K_J(u,v)=\operatorname{tr}(J_u^\top J_v)\) is PSD by the
ordinary feature-map Gram identity. This proves kernel validity only.

For the additive LTI recurrence \(s_t=As_{t-1}+Bx_t+c\), \(J_u=A^N\),
so \(K_J\) is independent of token values and collapses all equal-length
sequences. The full input Jacobian is likewise determined by \(A,B,N\), not
the realized values. This counterexample is scoped to additive LTI systems;
it is not a no-go theorem for nonlinear transitions.

Tino's temporal reservoir kernel uses the state as a temporal feature, while
the RNTK uses parameter gradients of recurrent outputs. Those features differ
from the proposed derivative with respect to the initial state. They are
adjacent kernel families, not established equation-level equivalence. The
sequential Jacobian in Graves (2012, Section 3.2.5) analyzes output
sensitivity to inputs across time and warns that sensitivity is not itself
contextual importance; it is a diagnostic, not a sequence kernel. The
bare sensitivity feature supplies neither a learning rule nor an
inference-time operator, so the direction is rejected before candidate
registration under the existing kernel-operationality gate. See
INITIAL_STATE_SENSITIVITY_KERNEL_SCREEN.md and P188.

## Online RKHS gradient descent over causal prefixes — 2026-12-05

For a PSD sequence kernel \(K\), applying regularized online gradient descent
to examples \((u_t,y_t)\), where \(u_t=(x_1,\ldots,x_t)\), gives
\[
f_{t+1}=(1-\eta_t\lambda)f_t
-\eta_t\ell'_2(y_t,f_t(u_t))K(u_t,\cdot).
\]
By induction, \(f_t\) is a sum of kernel sections centered at prior examples
\(u_i\). This is the standard representer update with a sequence-domain
input. Its support read and storage are separate from any recurrent
history-state operator.

Kivinen et al. (NIPS 2001) bound geometric truncation error under their
assumptions; Cheng et al. (NeurIPS 2006) derive implicit RKHS updates and
SILK; He and Kwok (2014) analyze randomized budgets. These sources occupy
generic online kernel optimization and support management. A finite explicit
feature representation gives standard online linear gradient descent.
Neither the generic optimizer nor the choice of prefix domain establishes a
distinct KSKBL sequence mechanism. Support examples are not automatically
token-indexed values, so Keyless classification depends on the actual
representation and read. This P187 analysis refines P106 and does not assert
complete-model equivalence or global novelty. See
ONLINE_RKHS_PREFIX_LEARNING_BOUNDARY.md.

## Rolling polynomial fingerprint and collision kernel — 2026-12-05

For a finite alphabet encoded injectively by nonzero elements of a prime
field, the recurrence \(h_{a,t}=a h_{a,t-1}+c(x_t)\pmod p\) evaluates a
standard polynomial string fingerprint. The collision function
\(K(u,v)=\mathbb{E}_a\mathbf{1}\{h_a(u)=h_a(v)\}\) is PSD: every fixed seed
gives a one-hot feature map, and expectation preserves nonnegative
quadratic forms. This establishes a sequence-domain kernel, but no learning
rule follows from the proof.

Polynomial fingerprints, Hash Kernels, PSD-preserving sequence-kernel
construction, and random string features coupled to linear classification
are established related work. The screened construction is not shown fully
equivalent to any one cited model. It also has no distinct learner or
capability result beyond these components, so the direction was rejected
before K19 registration. This is a targeted component-overlap finding, not
a global originality determination. See
ROLLING_FINGERPRINT_SEQUENCE_KERNEL_SCREEN.md and P186.

## Predictive relevance versus event surprisal: direction screen — 2026-12-05

For history \(h\), current event \(x\), and future suffix \(F\), the diagnostic \(r_\kappa(h,x)=\operatorname{MMD}_\kappa^2(\mathcal{L}(F\mid h,x),\mathcal{L}(F\mid h))\) distinguishes a change in future law from the one-step surprisal of \(x\). A rare event independent of \(F\) gives an immediate counterexample to identifying the two quantities. The diagnostic is not an online update rule: it requires future-law estimates and a chosen suffix kernel and horizon.

Schmidhuber, Mozer, and Prelinger (1993, Section 5) directly formulate event relevance as whether the event changes the future-sequence law, and propose two future-state predictors with a reverse-time chunker to control memory updates. Schmidhuber's 1993 Habilitation Chapter 7 also records surprise-weighted history compression with a RAAM state. This is substantial prior art for both the problem direction and event-information-driven recursive compression. Broadbent et al. (NeurIPS 2025) provide direct metric-family prior art for conditional-kernel discrepancies. Fukumizu et al. (NIPS 2007) establish kernel conditional-dependence measures using normalized cross-covariance operators; that statistic is not claimed algebraically identical to this score. These findings do not establish equation-level equivalence to the exact MMD diagnostic or complete-model equivalence to KSKBL. The direction is screened out before candidate generation: it does not establish a distinct causal bounded-state learning mechanism beyond the identified prior art and K4/K14. No K18 was opened; no originality claim is made. See `PREDICTIVE_RELEVANCE_COMPRESSION_SCREEN.md` and P176–P178.

## K7 Hellinger-quantized predictive filtering: 2026-12-05

K7 starts with a finite hidden Markov model (HMM). For predictive belief
\(u\), transition matrix \(P\), and emission matrix \(D_y\), its exact
per-observation filter is

\[
\Psi_y(u)=\frac{uD_y}{uD_y\mathbf{1}}P.
\]

The proposed finite-state model rounds this belief after every observation
and uses the rounded belief both to score the next observation and to update
again. The proposed belief kernel
\(k_H(u,v)=\langle\sqrt u,\sqrt v\rangle\) is positive semidefinite by its
explicit Euclidean feature map. That fact alone says nothing about recursive
filter stability or learning.

Feng and Meng (2026), arXiv:2611.13760v1, use the same predictive-belief
filter and a finite quantizer after each observation. Their Theorem 3.1
proves uniform future-event prediction using Hilbert-metric rounding and
Birkhoff contraction; Theorem 4.3 and Appendix A.4 analyze the related
finite-state generation setting. Thus, under the same quantizer metric, the
K7 state update is the established construction. Replacing the Hilbert
quantizer with a Hellinger-nearest codebook changes one component but does
not change the core filter-and-round mechanism. K7 proves no Hellinger
contraction or metric-specific end-to-end error bound. An explicit positive
two-state HMM counterexample in `candidates/K7/DERIVATION.md` has local
Hellinger expansion factor approximately 2.7597 for one fixed-observation
filter update, so the cited Hilbert contraction cannot simply be transferred.

Chen, Chang, and Mehta (2026) independently establish a learning mechanism
for the exact HMM forward filter: Belief Net learns initial, transition,
and emission parameters by causal next-observation prediction. Adding
finite-codebook filter rounding to this learner would combine two known
mechanisms. Pagès and Pham (2005) provide earlier prior art on quantization
of recursively updated nonlinear filters. Yoon and Kim (2026) explicitly
caution against assuming global contraction for arbitrary Bayesian belief
updates.

The Hellinger kernel is a kernel on beliefs, not a sequence kernel derived
from an independent learning objective. It does not establish a new
Keyless Sequence Kernel-Based Learning operator. **Decision: Rejected** as
a core before implementation. The overlap is substantial at the defining
state mechanism, though K7's proposed Hellinger quantizer is not claimed to
be equation-level identical to Feng and Meng's Hilbert quantizer. Sources,
assumptions, and limits are in `candidates/K7/DERIVATION.md`.

## Recurrent kernel state with bounded memory: direction screen, 2026-12-05

This was a prior-art screen, not a new candidate: no K8 equation or
implementation was created. The possible direction was a causal learner
that uses kernel-derived state features, feeds a compact state forward, and
updates its predictor online under a memory budget. The search found three
distinct established components: Fan et al.'s SRKOL feeds a previous kernel
hidden state into the next update and jointly adapts kernel and recurrent
weights; Van Vaerenbergh et al.'s fixed-budget KRLS grows and prunes a support
dictionary while maintaining a prescribed memory budget; Shakib et al. learn
kernel-based nonlinear state-space models under explicit stability
constraints. Recurrent Kernel Networks and recurrent kernel machines are
additional sequence-specific prior art already recorded above.

These works are not claimed to be one identical algorithm. They do establish
that kernel-state feedback, online kernel adaptation, finite support budgets,
and stable RKHS state-space learning are individually known. A candidate that
merely combines these components would not pass the originality gate.
**Disposition: Do not formulate this generic combination as a KSKBL core.**
The PubMed abstract record for Fan and Song (2014) also describes a
recurrent-gradient term, error-dependent hybrid recurrent training, and a
data-dependent sparse update rule. The 2015 publisher-indexed introduction
states that SRKOL changes feedback from the previous output to a kernel
hidden-state vector and changes separately trained kernel/recurrent weights
to joint online adaptation. This strengthens the prior-art boundary around
these generic ingredients. It does not establish equation-level identity
between either paper and any complete KSKBL candidate: the publisher page
could not be opened, and its indexed method equations were truncated. The
search is not exhaustive. See `PRIOR_ART.md` and P34/P38 in `PITFALLS.md`.

## Multiple-delay output feedback with finite kernel features: direction screen, 2026-12-05

Zhao et al. (2024) provide a closer match to the generic combination of
nonlinear output feedback, kernel features, and fixed-size online learning.
Let `u_i` be the current regressor and
`d_{r,i} = [d_{i-1}, ..., d_{i-r}]^T` the r-step delayed desired-output vector.
Their indexed formulation uses separate Gaussian random Fourier
feature maps and concatenates them as

\[
z_i=[z_1(u_i);z_2(d_{r,i})],\qquad
\hat y_i=\Omega_{i-1}^T z_i,
\]

then updates the finite feature weight by

\[
\Omega_i=\Omega_{i-1}+
\frac{\eta e_i z_i}{\epsilon+\|z_i\|^2}.
\]

This is a normalized least-mean-square update in a concatenated finite
feature space. The paper explicitly treats single-delay NR-KNLMS as a
special case of its multiple-feedback mechanism, and describes random
Fourier features as a fixed-dimensional alternative to a growing kernel
dictionary. The generic claim “multiple delayed outputs + nonlinear
kernel/RFF features + normalized online adaptation” is therefore already
occupied.

The scope differs from a general KSKBL architecture: this is online scalar
time-series adaptive filtering, with a regressor and delayed desired outputs;
the indexed formulation does not establish equivalence to an offline-trained
vector-valued neural sequence layer. The publisher-indexed excerpts expose
the formulation and parts of the convergence section, but the full page was
inaccessible and no full-paper or experiment audit was performed. This
screen rejects only the generic mechanism claim, not every possible KSKBL
architecture. No candidate or code was created. See `PRIOR_ART.md` and P39
in `PITFALLS.md`.

## K6 discounted continuation kernel screen: 2026-12-05

K6 defines a discounted sum of total-variation distances between output laws
reached after shared input words. Each fixed-word distance is a pullback of
half the \(\ell_1\) distance on a probability simplex. Since \(\ell_1\) is
conditionally negative definite, positive weighted sums preserve this
property, and Schoenberg's theorem makes \(\exp(-\tau d)\) positive definite
for \(\tau>0\). The proof is mathematically valid under the finite output
alphabet and \(0<\rho<1\) assumptions.

The discounted behavioral-distance objective substantially overlaps the
established probabilistic-process metric of Song, Deng, and Cai (2007) and
the discounted finite-horizon total-variation form of the Cantor-Kantorovich
distance studied by Banse, Abate, and Jungers (2025). K6's deterministic-input
endpoint-law setup is not asserted to be equation-level identical to either
complete model. Its exponential kernelization follows a general theorem and
does not add a learned state update, training objective, or sequence-model
capability. **Decision: Rejected** as a novel KSKBL core before
implementation. See `candidates/K6/DERIVATION.md` for assumptions, bounds,
complexity, and source-access details.

## K5 Hankel-rank realization screen: 2026-12-05

K5 starts with the sequence-probability Hankel matrix \(H(u,v)=f(uv)\).
When its rank is finite, a rank factorization gives a finite-dimensional
linear representation, and shifted Hankel blocks give per-symbol state
transitions. The conditional future law after a positive-probability prefix
is read from the same representation after normalization.

This is the established finite-rank weighted-automaton realization and
spectral-learning construction. Arrivault et al. derive the Hankel rank
factorization, minimal weighted automaton, transition matrices, and empirical
SVD learner. Linear PSRs are an established predictive-state form of the
same sequence representation. K5 is not asserted to equal every complete
PSR or spectral learner, but its defining state/update mechanism is already
known. It also lacks a positive-definite kernel, so it does not meet the
project's Kernel-Based definition. **Decision: Rejected** as a novel KSKBL
core before implementation. The derivation, probabilistic caveats, and
source access notes are in `candidates/K5/DERIVATION.md`.

## K4 continuation-distance screen: 2026-12-05

K4 defines \(d_r(s,s')\) as the maximum total-variation distance between
output laws after any shared input word of length at most \(r\). The
recurrence follows by splitting the empty word from continuations beginning
with one input symbol. Each fixed-word distance is a pullback of total
variation, so the finite maximum is a pseudometric. These facts establish a
bounded-trace behavioral distance, not a new learning theorem.

The continuation-preservation objective overlaps established behavioral
pseudometrics and approximate probabilistic bisimulation. Bian and Abate
derive finite-horizon trace total-variation guarantees from approximate
probabilistic bisimulation; van Breugel and Worrell develop behavioral
pseudometrics for probabilistic transition systems. K4 is not claimed to be
equation-level identical to either paper's complete model. It also has no
learned state encoder, parameter objective, valid positive-definite kernel,
or efficient continuous-input algorithm. **Decision: Rejected** as a KSKBL
core mechanism before implementation. Full setup, proof, cost limits, and
source access notes are in `candidates/K4/DERIVATION.md`.

## K3 ordered-pair review: 2026-12-05

K3's pair tensor T = sum_(i<j) x_i x_j^T is an established ordered
second-order feature. More strongly, if tokens are path increments, the
whole K3 state (s, A) is exactly a fixed linear projection of the first two
levels of the path signature: s = S_1 and A = S_2 - S_2^T. Its chunk law is
Chen concatenation followed by that projection. [Király and Oberhauser
(2019)](https://www.jmlr.org/papers/v20/16-314.html) define sequentialized
kernel features as ordered moments and give the relevant strict-subsequence
construction; [Lodhi et al. (2002)](https://www.jmlr.org/papers/v2/lodhi02a.html)
study ordered string subsequences. K3 is rejected as a novel core. This is an
exact equivalence to a restricted feature map, not to the full signature
kernel or its complete learning procedure. The reversed-token example only
separates K3 from a sum-only representation. Human review is pending.

Follow-up: Remark 4.10(i) of Király and Oberhauser explicitly omits first
differences. With the linear token kernel, its degree-two feature is T above.
K3's A=T-T^T equals twice the standard antisymmetric projection of T. For
piecewise-linear paths whose increments are the tokens, A=S_2-S_2^T. The
weighted K3 kernel is the inner product after a fixed projection of the
truncated degree-two signature. It is not generally the paper's full scalar
kernel or the full signature kernel. See the exact derivation in
`candidates/K3/DERIVATION.md`. The conventional half of this antisymmetric
matrix is signed area.

## K0: constant-decay accumulation

- Design date: 2026-12-04.
- Status: Rejected.
- Mathematical relation: Substantially Equivalent at the core-filter level.
- Human review: Pending.
- Related commit: unavailable; Git metadata is absent.
- Independent derivation: see candidates/K0/DERIVATION.md.

Sutskever and Hinton's TKRNN is additional component-level prior art for
exponential weighting of past inputs and hidden activities through recursive
leaky traces. It is not complete-model equivalent to K0. Its “temporal
kernel” is a causal weighting profile, not a Mercer kernel on histories; the
two-argument causal lag function is asymmetric. See
`TKRNN_PRIOR_ART_SCREEN.md`.

### Exact mathematical relation

Let the hidden width be D, the input at step t be x_t, and the state be s_t.
K0 defines

    s_t = λ ⊙ s_(t-1) + x_t,  y_t = s_t

for a learned vector λ with entries in (0, 1). This is exactly the discrete
linear time-invariant state-space model with

    A = diag(λ), B = I, C = I, D = 0.

Unrolling yields a causal exponentially weighted sum:

    y_t = A^t s_0 + Σ_(j=1)^t A^(t-j) x_j.

This is a bank of independent diagonal linear recurrences, a restricted case
of the diagonal linear RNN family. It is also exactly related to classical
simple exponential smoothing. Define a per-channel smoothing coefficient
α = 1 − λ and transform the state as m_t = α ⊙ s_t. Then

    m_t = α ⊙ x_t + (1 − α) ⊙ m_(t−1).

Because every λ entry is strictly below one, α is nonzero and this state/output
rescaling is invertible. K0's output s_t equals α^(-1) ⊙ m_t. Thus K0's
one-pole history filter is not a new sequence aggregation mechanism. When λ
approaches one, a normalized cumulative sum is also related to causal uniform
average attention; exact λ = 1 and the time-dependent normalization are not
part of the implemented candidate.

There is also a direct neural-architecture precedent. Lei et al. (2017)
define a first-order String Kernel NN state

    c_1[t] = λ c_1[t−1] + W^(1) x_t

and output h[t] = σ(c_n[t]). For n = 1, W^(1) = I, and identity activation,
this recurrence is exactly K0, including its learned constant-decay vector.
The paper's full n-gram kernel network is richer and is not identical to K0,
but the implemented core recurrence is already contained in its published
model family. See [Lei et al. (2017)](https://proceedings.mlr.press/v70/lei17a.html).

There is a second direct kernel-machine relationship. Liang et al. (2019,
Section 3.1, Eq. 9) give a linear-kernel memory update with a static input
weight and a static forget weight. Suppressing the recurrent contribution to
the input term and matching its input map to the identity yields K0 when its
decay is tied to one scalar across channels. This is a subcase of their linear
recurrent kernel machine. Their following dynamic-gate model (Eqs. 10–11) is
LSTM-like; substituting a time-varying gate for K0's constant decay would not
establish a distinct mechanism. The full RKM-LSTM is not identical to K0, and
K0's channelwise decay remains a diagonal parameterization already covered by
linear recurrence and state-space families. See [Liang et al. (2019)](https://papers.nips.cc/paper_files/paper/2019/file/7e9e346dc5fd268b49bf418523af8679-Paper.pdf).

A one-coordinate intersection also follows from Zhou, Gao, and Li's 2026
discrete history operator (DHO) Meixner realization. Its Proposition 5.6
reduces at state order \(N=1\) to
\(p_{t+1}=\sigma p_t+(1-\sigma)u_{t+1}\). Setting
\(p_t=(1-\sigma)s_t\) maps this update exactly to K0's scalar recurrence
\(s_{t+1}=\sigma s_t+u_{t+1}\) for \(0<\sigma<1\). This is a state-update
equivalence up to an invertible output scaling, not complete-model
equivalence between K0 and the DHO paper. It adds no originality to K0 and
does not make the DHO a kernel-learning method. See
`DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md`.

### Similarity by audit area

| Area | Finding |
| --- | --- |
| Formula and state update | Exact instance of diagonal first-order LTI state-space recurrence. |
| Aggregation kernel | Exponential causal impulse response, not a symmetric Mercer kernel on sequence histories. |
| Parameter organization | One learned decay per channel; a restrictive diagonal parameterization. |
| Prior-art relation | Exact restricted case of a 2017 sequence-kernel-derived recurrent module; shared-decay case also fits a 2019 recurrent kernel machine; its scalar case matches the order-one Meixner update after invertible scaling. TKRNN adds component-level overlap in exponential leaky traces, not full-model equivalence. K0 is a diagonal LTI recurrence and rescales to simple exponential smoothing. |
| Parallel training | Associative affine composition is available in principle; this is a standard scan of affine maps. The reference code is sequential. |
| Recurrent inference | Fixed vector state; standard recurrent execution. |
| Code | Written in this repository for the audit; no third-party source copied. |
| Name fit | The recurrence defines neither a kernel-learning contribution nor a distinct KSKBL mechanism. |

### Decision

Reject K0 as the project core. Do not rename it, make superficial parameter
changes, or use its code to imply novelty. It may remain as a transparent
reference baseline for testing state transfer, gradients, and experimental
reproducibility. No originality or performance claim is made.

## K1-A: finite-horizon characteristic-kernel future embedding

- Design date: 2026-12-04.
- Status: Rejected.
- Mathematical relation: Substantially Equivalent at the predictive-kernel-state
  representation level to HSE-PSR and PSRNN work.
- Human review: Pending.
- Related commit: unavailable; Git metadata is absent.
- Independent derivation: see candidates/K1/DERIVATION.md.

For history \(h\), let \(Q_h^{(m)}\) be the conditional law of the next
\(m\)-observation block. A characteristic-kernel mean map

    μ_h^(m) = E[φ_m(F_t^(m)) | H_t = h]

is injective over the stated law family. It therefore represents that
finite-horizon predictive law when the kernel is characteristic and the
embedding exists. This is a valid mathematical property, but it is not a new
representation principle: PSRs represent state with predictions of future
tests; HSE-PSRs use conditional RKHS embeddings of future observation tests
and kernel Bayes' rule; PSRNNs use conditional expectations of future features
and learned recurrent updates. The finite-horizon embedding is a restricted
view of these established objects.

It also does not generally provide a closed update. The executable
counterexample gives two histories with the same one-step embedding
\((1/2,1/2)\), but after observing symbol 0 their correct next-symbol
distributions are \((1,0)\) and \((0,1)\). Thus an update seeing only the
embedding and the new token cannot update this statistic into an exact
predictive state for both histories. HSE-PSR's conditional operator and
kernel-Bayes update carry information beyond this marginal embedding.

| Area | Finding |
| --- | --- |
| Formula and state semantics | Characteristic embedding of a conditional future-block law. |
| Kernel condition | Positive-definite kernel; characteristicness is separately required for injectivity. |
| State sufficiency | Exact for the selected finite horizon only. |
| Recursive closure | Refuted for the unrestricted process class by an exact two-context counterexample. |
| Prior-art relation | Predictive states, conditional kernel embeddings, HSE-PSRs, and PSRNNs directly cover the core representation principle. |
| Complexity | No candidate operator was completed; no complexity claim follows. |
| Code provenance | Local exact-probability diagnostic only; no third-party code copied. |

The HSE-PSR relation has an exact restricted state mapping: with a singleton
action feature equal to one, a matching length-\(m\) future-test feature map,
and population conditional operators, \(W_{Y\mid A,h}1 =
\mathbb{E}[\phi_m(Y)\mid H=h]\), which is K1-A's state. This is
representation-level equivalence in that specialization. It is not
full-algorithm equivalence: HSE-PSR also defines test-extension operators
and a Kernel Bayes' Rule update, while K1-A has no generally closed update.
See `PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md`.

## K1-B: bounded-information predictive compression

- Design date: 2026-12-04.
- Status: Rejected.
- Mathematical relation: Objective-level equivalence to predictive
  rate-distortion / past-future information bottleneck.
- Human review: Pending.
- Related commit: unavailable; Git metadata is absent.
- Independent derivation: see candidates/K1/DERIVATION.md.

For a discrete future target \(F\) with finite conditional entropies, past
\(H\), and code \(Z\) with \(Z-H-F\), optimal log-loss prediction has excess
loss

    H(F | Z) - H(F | H) = I(H; F | Z).

Constraining the retained rate \(I(H;Z)\) therefore gives the established
predictive rate-distortion problem. Still's 2014 work also discusses
recursive predictive information bottleneck schemes, and Hahn and Futrell's
2019 neural PRD estimator applies neural encoders to sequence data. Adding a
requirement for \(Z_{t+1}=U(Z_t,X_{t+1})\) without deriving a distinct update
or theorem does not establish a new mechanism. The objective also does not
specify a kernel operator, so it does not independently satisfy KSKBL's
project-specific Kernel-Based definition.

| Area | Finding |
| --- | --- |
| Research objective | Trade past information retained against future predictive information. |
| Mathematical relation | Algebraically equivalent to PRD / past-future information bottleneck. |
| Streaming rule | Not derived; recurrence closure remains open. |
| Kernel role | None specified in the objective. |
| Resource semantics | Mutual information is not a byte, FLOP, or latency bound without further assumptions. |
| Decision | Reject the objective as a novel KSKBL contribution. |

## K1-C: all-horizon predictive-equivalence quotient

- Design date: 2026-12-04.
- Status: Rejected.
- Mathematical relation: Established predictive-state / causal-state
  construction.
- Human review: Pending.
- Related commit: unavailable; Git metadata is absent.
- Independent derivation: see candidates/K1/DERIVATION.md.

Histories are equivalent if every finite future event has the same
history-conditioned probability. The quotient preserves exact prediction and
is the coarsest exact predictive state representation, subject to null-set
conventions. PSRs and causal states already formalize this representation.
The quotient may be infinite and does not provide an estimator or an
efficient finite-precision implementation by itself.

## K2: finite-state predictive-law packing bound

- Design date: 2026-12-04.
- Status: Rejected as a novel theorem or algorithm.
- Mathematical relation: Standard metric-packing / pigeonhole lower bound.
- Human review: Pending.
- Related commit: unavailable; Git metadata is absent.
- Independent derivation: see `candidates/K2/RESOURCE_BOUND.md`.

For a fixed horizon, let P_h^(m) be the conditional law of the next m-token
block. A deterministic encoder into M states with a decoder having uniform
total-variation error at most epsilon cannot merge two laws at distance
greater than 2 epsilon. This follows directly from the triangle inequality.
Thus a pairwise-more-than-2-epsilon packing of size J requires at least J
states and, for fixed bit encodings, at least log2(J) bits. The exact local
witness uses distinct point masses and three future blocks; two states have
minimax worst-case TV error 1/2.

This argument is not mathematically equivalent to Alvarez's (2026)
task-specific finite-bit ridge-regression theorem or to Feng and Meng's (2026)
cumulative KL generation bounds. Those works give quantitative results for
their respective settings, not a universal bound for all sequence models.
K2 belongs to the established finite-state prediction and predictive-memory
resource area. Meron and Feder (2004) already studied regret as a function of
state count for finite-state universal predictors. The generic inequality
has no kernel, learning objective, update rule, or empirical utility. It is
rejected as a novelty claim and retained only as a necessary design check.

The result is scoped to deterministic finite-state encoders, a fixed
prediction horizon, a worst-case law metric, and a decoder that sees no
additional history. Expected loss, autoregressive generation, hidden
randomness, precision metadata, and update closure require separate models.
No KSKBL core was implemented from this bound.

| Area | Finding |
| --- | --- |
| State meaning | Equivalence class of histories with identical finite-future laws. |
| Predictive property | Exact all-horizon sufficiency by definition. |
| Prior-art relation | Direct overlap with PSR and causal-state representations. |
| Resource result | No finite-size, stable coding, or low-compute result established. |
| Decision | Reject as a new representation; retain as a mathematical baseline. |

## Supplemental K1/K2 web audit: 2026-12-04

### K1

Brodu and Crutchfield's kernel ε-machine work explicitly merges causal-state
predictive equivalence with RKHS inference. This makes a generic claim that
K1-C plus a kernel representation is a new mechanism untenable. Their method
has its own causal-state evolution estimator; K1-A's fixed-horizon marginal
mean embedding is not asserted to be identical to that method.

Wang and Dai's 2026 preprint defines a predictive state for a specified
future target and states that a finite-horizon state can fail to support
recursive updates as the target shifts. It also derives a log-loss/conditional
mutual-information identity. This overlaps with K1-A's representation target
and closure limitation, and with K1-B's objective identity. The paper studies
predictive-state preservation in communication and rate-distortion, not a
kernelized neural sequence learner. The overlap is mathematical, not a claim
of complete architecture identity.

### K2

The opened Feng–Meng primary preprint confirms a related recursive-generation
bound: a finite-state generator has a finite set of next-token laws and
one-step quantization errors accumulate under a KL chain rule. K2 instead
states a static fixed-horizon TV packing condition. These results are related
but not equivalent. No exact prior copy of K2's short inequality was located
in the targeted search. Its proof remains the generic packing/pigeonhole
argument and does not establish an original KSKBL theorem or algorithm.

All new arXiv items remain preprints in this audit. Search coverage is
targeted, and the originality decisions remain scoped rather than global.

## K2-specific recheck: 2026-12-05

The state decoder's M distributions constitute an epsilon-cover of the
realized predictive-law family. A 2-epsilon-separated packing cannot map two
members to the same cover element by the triangle inequality. Thus K2 is the
general metric packing/covering cardinality relation specialized to
fixed-horizon conditional laws. This identifies the exact mathematical
source of the result even though the search did not find an identical
sequence-prediction theorem.

Meron and Feder (2004) and Dar and Feder (2011) analyze finite-state
prediction performance as a function of state count under other losses and
models. They are related prior art, not exact equation-level matches. The
current verdict is **no substantial KSKBL innovation established**; do not
describe K2 as an original algorithm or as a novel general theorem.
## K2 adjacent-field review: 2026-12-05

| Neighboring field | Exact overlap found | Difference from K2 |
| --- | --- | --- |
| Metric entropy / rate-distortion | General relationship between codebook size, covering/packing numbers, and distortion is established. | Polyanskiy–Wu's cited theorem treats expected distortion; K2 gives uniform worst-case total-variation error for conditional future laws. |
| Approximate information states | Compressed histories are evaluated through approximate next-step prediction, including total variation, with recursive state and performance guarantees. | This literature develops state constructions and approximate dynamic programs; K2 only proves a necessary code-count bound. |
| HMM sequence compression | Finite-state stochastic sequence models are compressed using TV between finite observation-block laws. | It optimizes structured HMM reductions; it does not present K2's arbitrary-family packing inequality. |
| Probabilistic automata / trace metrics | Bounded-error minimization and finite-horizon TV trace approximation are studied. | Results use automaton structure, transition constraints, and trace-equivalence bounds. |

No exact theorem match was found in these sources. The combined evidence
classifies K2 as a generic metric-entropy lemma applied to an established
state-compression problem. It does not support a substantial new KSKBL
contribution.

## K2 predictive-state formulation review: 2026-12-05

| Prior-art category | Relation to K2's mathematical object | Relation to K2's result | Assessment |
| --- | --- | --- | --- |
| Predictive rate-distortion | Compresses histories to preserve conditional future laws under a general predictive distortion; its f-divergence result admits TV by mathematical instantiation, though the inspected full text does not explicitly name TV/L1. | Uses the source-conditioned future law given the representation, while K2 permits a free decoder law; it optimizes expected rate-distortion rather than K2's fixed-horizon worst-case hard state count. | Strong overlap in target and distortion family, but not identical feasible sets or theorem. |
| Predictive state representations | State coordinates are probabilities of future tests; approximate variants study compact predictive states. | Establishes the predictive-state concept and update/error analysis, not K2's generic cardinality inequality. | Established representation prior art. |
| Approximate information states | Compresses history and constrains approximate prediction of successor information states or observations under IPMs, including TV. | Provides recursive planning/performance guarantees, not an unconstrained decoder-codebook packing result. | Adjacent structured-control prior art. |
| Metric packing and covering | Decoder output laws are ε-cover centers for the realized predictive-law family. | A >2ε packing requires distinct centers by triangle inequality. | Exact mathematical source of K2's proposition. |

The checked sources do not establish an equation-level duplicate of K2's
short proposition. They do establish that its prediction-preserving
compression formulation and state interpretation belong to mature prior art.
The originality verdict remains **Rejected as a substantial KSKBL
contribution**; no global novelty conclusion is made.
### K2 finite-state realization comparison: 2026-12-05

| Work family | Shared mathematical object | Material difference from K2 | Classification |
| --- | --- | --- | --- |
| Finite-state epsilon-machine identifiability | Finite block laws and conditional predictive tables distinguish histories/states and identify a structured generator. | Exact equality and isomorphism under synchronization/separation assumptions; no lossy TV codebook or packing lower bound. | Close finite-horizon prediction result, not equation-level overlap. |
| Weighted finite-automaton minimization | State count trades off against approximation of sequence behavior. | Structured automaton transitions; the checked 2024 result is unary and optimizes Hankel spectral-norm error, not conditional-law TV. | Adjacent state-compression theory; metric and model class differ. |
| K2 | Arbitrary family of finite-horizon conditional laws with a decoder codebook. | A >2ε-separated family requires different code states under uniform TV error. | Generic metric packing statement; no realization construction. |

The search found stronger context for the research question, not a matching
K2 theorem. Exact finite-state identification and best approximate automata
are distinct from K2's unconstrained codebook geometry. The verdict remains
**Rejected as a substantial KSKBL contribution**.

### Volterra and next-generation reservoir-kernel direction screen: 2026-12-05

Gonon, Grigoryeva, and Ortega construct a universal Volterra reservoir
kernel for bounded-input fading-memory filters. Its feature map lives in an
infinite-dimensional tensor algebra, while its sequence Gram entries admit
an explicit recursive computation. Grigoryeva, Lim Jing Ting, and Ortega
show that finite-lag, finite-degree next-generation reservoir computing is
equivalent to polynomial-kernel ridge regression and extend that line to
Volterra kernels. These works directly occupy recursive sequence kernels
and high-order ordered history interactions. Their sample-Gram estimators
are not the same object as a fixed-size learned neural recurrence, but the
generic use of kernel recursion or ordered tensor features is not an open
novelty claim. No K8 equation, candidate, or code was created. See
PRIOR_ART.md; the Volterra preprint full text was inspected, not the final
journal text, and no reported experiment was reproduced.

The finite-rank universality constraint is narrowly scoped. Grigoryeva and
Ortega's JMLR 2018 results concern universal families with state dimension
varying across members and include nonlinear readouts. They do not establish
universality for one fixed-H linear kernel feature map and do prevent
generalizing the no-go to every finite-state neural architecture. See
PRIOR_ART.md and DESIGN_SPACE.md.


## Recurrent-state kernel direction screen: 2026-12-05

Tino (2020) explicitly treats a contractive linear reservoir state as a
temporal feature map and its inner product as a sequence kernel, then
analyzes memory motifs as the coupling matrix changes. Al-Shedivat et al.
(2017) define a positive-definite sequence kernel by composing a base kernel
with a recurrent LSTM embedding and jointly train the embedding and kernel
under a GP marginal-likelihood objective. These are direct prior art for the
generic ideas “recurrent state induces a sequence kernel” and “learn a
recurrent sequence kernel.” Their model classes and estimators are not
identical to a complete KSKBL architecture, and no such identity is claimed.
This search created no K8 candidate or code. Full-paper checks and limits are
recorded in PRIOR_ART.md and PITFALLS.md.

## Multi-state recurrent kernel learning with a robust objective: direction screen, 2026-12-05

Zhao, Chen, and Li's *Signal Processing* article on MSRKGMC describes three
components that are directly relevant to future KSKBL proposals: feedback of
kernel hidden-state information from multiple previous moments, a generalized
maximum correntropy objective for non-Gaussian noise, and joint online
adaptation of kernel and recurrent weights. Its abstract reports a Lyapunov
convergence analysis. The article presents the multi-state feedback rule as
an extension of single-state recurrent kernel online learning and discusses
earlier multi-delay output-feedback kernel filters.

This is mechanism-level prior art. It makes “multi-state recurrent kernel
feedback,” “robust correntropy training,” and their generic combination
unavailable as standalone novelty claims. The publisher record lists the
article in a February 2027 issue and was discoverable on 2026-12-05; the
explicit online date was not available in the inspected record. Although
the publisher-indexed abstract and method-section snippets were accessible,
the full equations were not. Therefore this audit does not claim
equation-level identity between MSRKGMC and any complete KSKBL architecture.
It does not assess the reported experiments. A targeted exact-title/PDF
search found no open author copy; the third-party EurekaMag record exposes
the abstract and a paid article-delivery offer, not the paper. The access
search does not establish that no public copy exists elsewhere. This screen
creates no K8 candidate or code. See `PRIOR_ART.md` and P40 in
`PITFALLS.md`.

## Adaptive RKHS subspaces for online filtering: direction screen, 2026-12-05

Li and Príncipe's KAPS paper describes a compact Euclidean representation of
an RKHS formed from dominant eigenfunctions of the kernel operator. Its
iSPEED algorithm incrementally updates the kernel eigenspace from each new
sample using rank-one Gram eigensystem updates and proposes to transfer filter
weights across basis changes. siSPEED adds a novelty criterion to control the
dictionary; the resulting features are used with LMS or RLS filtering.

The authors' related 2025 arXiv v1 paper is available in full and was inspected
equation by equation. Its eigenmap is the normalized Gram-eigenvector feature
map, and the rank-one updates cite established symmetric-eigenproblem and
incremental kernel-PCA methods. The related paper's Algorithm 4 offers zero
padding or a nearest-neighbor approximation for the new dictionary coordinate.
An exact linear-kernel example shows that either option can change predictions
even when the old and new feature maps are identical. This bounds what can be
claimed about exact function-preserving transfer in that version. It does not
invalidate the filtering method or establish that the 2026 journal article
uses the same equations.

This is direct prior art for proposals centered on a data-adaptive kernel
principal subspace, online eigenbasis evolution, novelty-selected support
sets, or this generic combination in an online kernel learner. It is not an
exact-equivalence finding for a vector-valued neural sequence architecture:
the stated task is online scalar-response kernel filtering, not a general
causal history-state update. The official 2026 publisher record and
abstract/introduction were inspected. Exact equations were inspected only in
the related 2025 arXiv v1 paper; the final journal article's equations and
experiments were not independently reviewed or reproduced. The related paper's
weight-transfer limitation is recorded in `KAPS_TRANSFER_AUDIT.md` and P78.
No K8 candidate or code was created. See `PRIOR_ART.md` and P41 in
`PITFALLS.md`.

## K8 basis-transported kernel mean state: 2026-12-05

K8 asks how to keep a causal kernel-feature statistic coherent when its
finite-rank reproducing kernel Hilbert space (RKHS) basis changes online.
Let \(\mu_t=t^{-1}\sum_{i=1}^t\phi(x_i)\), let \(U_t\) be an isometry into the
RKHS, and let \(P_t=U_tU_t^*\). The oracle coordinates are
\(z_t^{\mathrm{oracle}}=U_t^*\mu_t\). They cannot generally be updated from
the previous oracle coordinates alone, because projection discards
\((I-P_t)\mu_t\). K8 instead defines a recursive approximation from
\(z_1=U_1^*\phi(x_1)\), reconstruction \(\widehat{\mu}_t=U_tz_t\), and update

\[
z_{t+1}=U_{t+1}^*\left[\frac{t}{t+1}U_tz_t+
\frac{1}{t+1}\phi(x_{t+1})\right].
\]

For reconstruction error \(e_t=\widehat{\mu}_t-\mu_t\), the exact recursion is

\[
e_{t+1}=\frac{t}{t+1}P_{t+1}e_t-
(I-P_{t+1})\mu_{t+1}.
\]

The two terms are orthogonal, so, for
\(\rho_{t+1}=\|(I-P_{t+1})\mu_{t+1}\|_{\mathcal H}\),

\[
\|e_{t+1}\|_{\mathcal H}^2=
\left(\frac{t}{t+1}\right)^2\|P_{t+1}e_t\|_{\mathcal H}^2+
\rho_{t+1}^2
\leq\left(\frac{t}{t+1}\right)^2\|e_t\|_{\mathcal H}^2+
\rho_{t+1}^2.
\]

The coordinate error relative to the oracle projection is
\(z_{t+1}-z_{t+1}^{\mathrm{oracle}}=\frac{t}{t+1}U_{t+1}^*e_t\).
Unrolling the ambient error recursion gives

\[
\|e_n\|_{\mathcal H}^2\leq\frac{\|e_1\|_{\mathcal H}^2}{n^2}
+\sum_{s=2}^{n}\left(\frac{s}{n}\right)^2\rho_s^2.
\]

This is a deterministic cumulative bound, but it provides no useful uniform
accuracy guarantee unless the projection residuals are controlled. The
expression \(-\frac{t}{t+1}U_{t+1}^*(I-P_t)\mu_t\) is only the one-step error
when the input state is reset to the oracle coordinates; it is not the
general error after a recursive rollout. Orthogonal basis changes preserve
a linear readout by ordinary inverse coordinate transformation.

For a moment-derived basis, the prefixes \((a,b)\) and \((b,a)\) have
identical empirical means and moment-derived subspaces, hence identical
states. A path-dependent basis could encode order, but K8 specifies no such
basis update. KAPS already occupies adaptive RKHS principal subspaces,
incremental eigenspace updates, coefficient transport, and novelty-selected
dictionaries for online kernel filtering. Recursive kernel mean embedding
work occupies the ambient statistic itself. These are mechanism overlaps,
not an assertion that K8 is equation-level equivalent to the complete KAPS
algorithm. The related 2025 arXiv v1 transfer choices do not preserve the
predictor in the counterexample in KAPS_TRANSFER_AUDIT.md; the 2026 journal
equations remain unavailable. K8 also gives no objective or task-level evidence that the
coordinate-change issue is an unmet research problem.
**Decision: Rejected** as a KSKBL core. Full derivation is in
`candidates/K8/DERIVATION.md`. The NumPy script is an isolated
mathematical diagnostic; no KSKBL implementation or pytest suite was made.

## Fixed-state characteristic-history obstruction

The proof recorded in research/FIXED_STATE_CHARACTERISTICNESS.md is a
standard invariance-of-domain argument applied to characteristic kernel
sections. Its closest inspected mathematical prior art is Alvarez (2026),
Lemma 11 / Appendix A.1: any continuous exact encoder of an open,
continuation-distinguishable history family needs at least the family
dimension. Characteristicness supplies a particular way to make distinct
histories distinguishable, so the KSKBL note is a narrow application of the
same dimension obstruction. It does not claim an independent theorem,
algorithm, or new state-capacity result. Alvarez's paper studies specified
cumulative-learning and kernel-attention computations; it does not define
the induced characteristic history kernel used in the note. The preprint
was inspected but not independently reproduced.

## Nonstationary adaptation direction screen: 2026-12-05

The search considered whether adaptive forgetting could supply a fresh
sequence-learning mechanism. The primary sources show established methods for
(a) weighted-majority selection among transformed online predictors in
NonSTOP, (b) adaptive forgetting-factor periodograms and Whittle estimation
for time-varying spectra, and (c) sparse online RKHS prediction with adaptive
kernel dictionaries and covariance structure. These methods address different
prediction and estimation tasks, so the review does not classify them as
equivalent to a complete KSKBL neural sequence layer. They do make generic
forgetting-rate adaptation, expert switching, and online kernel-structure
adaptation insufficient standalone novelty claims.

An equation consistency check of Kazi et al. (2026) found that the adaptive
normalizer is defined as `C_T = Σ_t h_t²`, while the published Eq. (9) gives
`C_(T+1) = λ_T C_T + 1`. From the stated taper, each previous weight is
multiplied by `λ_T`; therefore the sum of squared weights must update as
`C_(T+1) = λ_T² C_T + 1`. For `λ_T = 1/2` and `C_T = 1`, the definition gives
`5/4`, whereas the printed equation gives `3/2`. The same equation appears in
the arXiv v1 and publisher PDF inspected for this review. This source-level
inconsistency is not a KSKBL contribution, and this review does not infer that
the paper's empirical results are invalid. The fixed-factor equations used in
the comparison do not have this issue.

No task-level gap or independently derived operator was identified in this
direction, so no K9 candidate was created. Access details and the bounded
comparison are in `PRIOR_ART.md`; the research constraint is P46–P47 in
`PITFALLS.md`. This targeted screen is not a global originality certification.

## K9 positive exponential-mixture history kernel: 2026-12-05

K9 started from a bounded-state approximation problem for a causal
power-law lag response. For alpha greater than zero, the gamma-integral identity gives

\[
(1+j)^{-\alpha}=
\frac{1}{\Gamma(\alpha)}\int_0^\infty r^{\alpha-1}e^{-(j+1)r}\,dr.
\]

A positive finite quadrature motivates a finite response
\(g(j)\approx\sum_{m=1}^M a_m\lambda_m^j\), with
\(0<\lambda_m<1\), and recurrent states

\[
s_{t,m}=\lambda_m s_{t-1,m}+\sqrt{a_m}\,\psi_\theta(x_t).
\]

For any fixed parameter setting, flattening the mode states into
\(\Phi_\theta(H_t)\) and taking
\(K_\theta(H_t,H'_s)=\langle\Phi_\theta(H_t),\Phi_\theta(H'_s)\rangle\)
is positive definite by the standard feature-map Gram argument. This proves
only the stated kernel property. It does not prove novelty, a useful
finite-mode approximation bound, or learning ability.

The mode update is a diagonal linear state-space system; the single-mode
case reduces to the rejected K0 recurrence. More importantly, Kobyzev et al.'s
FRAC work explicitly derives fractional power-law memory and realizes a
bounded-horizon approximation with a finite log-spaced exponential state
bank. K9's fixed, nonselective bank is a restricted component overlap, not
an equation-level identity with FRAC's entire selective architecture.
FRACTAL independently establishes an adjacent fractional recurrent
state-space direction; only the official record and abstract were inspected,
so no equation-level relation is asserted. Recurrent-state feature kernels
and scan-based sequential/parallel execution are established constructions.
RetNet also assigns fixed exponential decay factors across retention heads
to cover multiple timescales. Its content-dependent key/value writes and
query reads are outside K9's Keyless filter, so this is a timescale-component
overlap rather than equality of the sequence operators.

For an explicit conditional operator comparison, write a fixed-coefficient
FRAC mode bank as

\[
s^F_{t,m}=\rho_m s^F_{t-1,m}+\kappa_m u_t,
\qquad h^F_t=\sum_m d_m s^F_{t,m},
\]

with zero initial state, positive \(\kappa_m,d_m\), and no direct
feedthrough. Let a matching K9 instance use
\(\lambda_m=\rho_m\), \(a_m=d_m\kappa_m\), and
\(s^K_{t,m}=\sqrt{a_m}s^F_{t,m}/\kappa_m\). Substitution gives

\[
s^K_{t,m}=\lambda_m s^K_{t-1,m}+\sqrt{a_m}u_t,
\qquad
\sum_m\sqrt{a_m}s^K_{t,m}=h^F_t.
\]

This is an exact state-coordinate rescaling and input-output equality for
matching fixed coefficients. It proves an intersection between the two
filter families, not equality of their full parameterized model classes:
FRAC ties modes and coefficients to a fractional kernel and a geometric
timescale bank, while K9 leaves quadrature nodes and weights unspecified.
FRAC's token-selective routing and surrounding layer are outside this
restricted comparison. The fixed mode-bank result is sufficient to reject
the mode recurrence itself as an independent K9 contribution.

| Dimension | Finding for K9 |
| --- | --- |
| State/update | Standard diagonal linear state-space mode bank; one mode is K0. FRAC and VORT use finite exponential modes for fractional/power-law memory. A fixed VORT bank has the same mode recurrence under matched rates and writes; this is a component intersection. |
| Kernel | Positive definite because it is an explicit feature inner product; the argument is standard and supplies no new kernel construction. |
| Learning | A next-step loss is specified, but no distinct estimator, objective property, or capability is established. |
| Approximation | VORT also uses positive exponential modes for GL power-law weights, but its finite-lag target differs from K9's and its displayed SOE theorem has equation-level issues (see `VORT_PRIOR_ART_AUDIT.md`). After aligning K9's zero-based lag `w_l = (1 + l)^(-alpha)` with one-based forecast coefficients `a_j = w_(j - 1) = j^(-alpha)`, Song (2026, arXiv:2610.08816v2, Theorem 1) supplies a two-sided root-exponential excess forecast-risk rate and `r = Theta(log^2(1 / tau))` for finite-context `r`-state linear filters in its stable regular-spectrum stationary setting (`alpha > 1`). This is not a uniform coefficient-error bound or a K9 token-learning guarantee. K9 did not select or verify a finite bank for a specified horizon. |
| Parallelism | Affine mode updates compose associatively; scan and chunk composition are covered by existing recurrent/PSM methods. |
| Resource claim | The recurrence has O(BNMDL) interaction work and O(BMDL) recurrent state values per step. No profiling or resource-matched comparison was run. |

**Decision: Rejected before core implementation.** The rejection concerns
the proposed mechanism's lack of a distinct contribution, not equivalence
between the complete K9 sketch and the full FRAC, FRACTAL, VORT, or PSM
methods. VORT's full retrieval uses query-key projections and is not Keyless.
Its displayed SOE theorem is not relied upon because equation-level
inconsistencies are recorded in `VORT_PRIOR_ART_AUDIT.md`.
No PyTorch core, test, benchmark, or learning experiment was made. Full
derivation and limitations are in research/candidates/K9/DERIVATION.md. The relevant
prior-art records and access limits are in PRIOR_ART.md; P48–P50 record the
resulting design constraints. Song's theorem is direct target-specific
state/risk prior art for the aligned power-law filter component; it does not
establish complete-model equivalence, a Mercer-kernel learning rule, or a
result for K9's cross-entropy objective. Its proof and experiments were not
independently reproduced.

## K10 query-free stable weighted pooling: 2026-12-05

K10 tested whether query-free itemwise relevance scores yield a causal,
fixed-memory weighted sequence summary. Given a scalar score \(a_i=g(x_i)\)
and value \(v_i=f(x_i)\), the target prefix output was

\[
p_t=\frac{\sum_{i\le t}e^{a_i}v_i}{\sum_{i\le t}e^{a_i}}.
\]

Subtracting the running maximum \(m_t=\max_{i\le t}a_i\) gives stable
sufficient statistics \(z_t=\sum_{i\le t}e^{a_i-m_t}\) and
\(u_t=\sum_{i\le t}e^{a_i-m_t}v_i\). Their exact updates are

\[
z_t=e^{m_{t-1}-m_t}z_{t-1}+e^{a_t-m_t},\qquad
u_t=e^{m_{t-1}-m_t}u_{t-1}+e^{a_t-m_t}v_t,
\]

with a zero rescaling factor at the first update from the empty state. The
chunk merge is the same rescaled sum at a shared maximum. Its associativity
follows from addition of unnormalized weighted sums, not from a new sequence
algebra.

The equation is established query-free weighted pooling: Long et al. (AAAI
2018) apply it over bidirectional-LSTM video annotations, and Liu et al.
(2024) use itemwise additive scores for hierarchical EHR embedding pools.
The stable normalizer recurrence is given by Milakov and Gimelshein (2018);
FlashAttention (Dao et al., 2022) combines the same online softmax statistics
with weighted values. Exact chunkability is therefore not a novelty basis.

The itemwise terminal summary is invariant to permutations of the paired
scores and values. If order-sensitive contextual embeddings are supplied, the
context encoder rather than this pool carries the order dependence. The
weighted mean does not by itself use a positive-definite kernel in its core
rule; taking a feature inner product after pooling is a generic kernel
construction and not a learned kernel mechanism. **Decision: Rejected as a
KSKBL core.** No KSKBL implementation or learning experiment was made.

The isolated NumPy witness at `research/candidates/K10/verify_pooling_identity.py`
compared direct, tokenwise, and chunked evaluation on one deterministic
finite input and checked associativity and permutation invariance within
floating-point tolerance. This is an equation diagnostic, not a general
correctness suite, learning result, benchmark, or originality test. See the
full derivation and limits in `research/candidates/K10/DERIVATION.md`, source
access details in `PRIOR_ART.md`, and P51–P52 in `PITFALLS.md`.

## “Keyless Attention” terminology and mechanism boundary: 2026-12-05

The name has at least three distinct published uses in the inspected sources.
Long et al. (AAAI 2018) compute a scalar score per bidirectional LSTM
annotation, softmax-normalize across temporal positions, and pool a video
representation. The score-normalize-pool component has the same algebraic
form as K10 under the corresponding score and value maps; the bidirectional
encoder and classification system are not thereby equivalent to K10 or to a
causal KSKBL core. Liu et al. (2024) apply itemwise MLP scores and normalized
weighted sums hierarchically to medical-code and modality embeddings within
visits. This is component-level overlap in query-free pooling, not identity of
the full model or of a causal stream update.

Gao and Xu (2026) use “Keyless Attention” for query-to-value routing:
\(Q'=XW^QW^R\), \(V=XW^V\), with logits \(Q'V^\top\) and softmax-weighted
values. It deletes the independent key projection, but stores token-indexed
values and compares each current query against them. Under the KSKBL
operational definition this is address-based retrieval, not Keyless. Their
Theorem 1 gives exact standard-attention logit matching for a single head
when \(W^V\in\mathbb R^{d\times d}\) is full rank, with
\(\widetilde W^Q=W^Q(W^K)^\top(W^V)^{-\top}\). Their multi-head Theorem 2
requires each \(W_h^V\in\mathbb R^{d\times d_k}\) to have full column rank
and \(\operatorname{col}(\Omega_h^\top)\subseteq\operatorname{col}(W_h^V)\),
where \(\Omega_h=W_h^Q(W_h^K)^\top\). This theorem is conditional
representational equivalence with standard attention; it is not a theorem
about KSKBL and does not make Gao and Xu's complete trained architecture
equivalent to the older pooling models.

The audit therefore separates four findings: shared terminology; exact
overlap of the itemwise weighted-pool component; conditional equivalence
between Gao and Xu's attention logits and standard attention; and no
established full-model equivalence to KSKBL. The project-specific definition
must not be used to erase prior use of the name, and lexical overlap must not
be misreported as mathematical identity.

## K11 RKHS prediction and innovation correction: 2026-12-05

### Hypothesis and KSKBL fit

The screened direction proposed a fixed-size causal history summary in an
RKHS, advanced by a learned transition and corrected using the current
observation's feature residual. A valid kernel over causal state/history
features could satisfy the project-specific Kernel-Based condition if it
participated in the state/read/learning rule. The absence of explicit
Transformer keys would satisfy only one design constraint; it would not be
an originality argument. No concrete task-level gap was established before
screening, so this was treated as a direction hypothesis, not a surviving
candidate.

### Equation-level comparison

An abstract prediction/innovation family is

    m_t^- = T m_(t-1)^+
    S_t^- = T S_(t-1)^+ T^T + Q
    G_t = S_t^- O^T (O S_t^- O^T + R)^(-1)
    m_t^+ = m_t^- + G_t (phi(y_t) - O m_t^-)
    S_t^+ = S_t^- - G_t O S_t^-

The RKHS Kalman gain and innovation correction are derived in Gebhardt et
al. (2019), Eqs. 64 and 67–70. In the empirical basis, their mean update is

    m_t^+ = m_t^- + Q_t (g_(y_t) - G_yy O m_t^-),

and they also propagate the covariance state. Their subspace KKR explicitly
projects the mean and covariance representations to a selected finite
subspace (Eqs. 71–76). Consequently, the proposed generic “kernel innovation
correction” is equation-level component overlap, not an independent core
mechanism. Ke et al. (2025) provide adjacent prior art for spectral learning
of latent RKHS transfer/observation operators and sequential state
estimation. Song et al. (2009) establish the conditional-embedding filtering
foundation.

### Scope of finding

Classification: **Rejected** as a KSKBL core direction due to a
**Substantially Equivalent** component mechanism. This does not assert that
the full KKR or ELTO system is identical to a differentiable neural
next-token sequence architecture. KKR is a probabilistic state-estimation
algorithm with empirical kernel operators and a covariance-bearing belief
state. Its chosen finite subspace can bound inference-state dimensions; thus
“fixed state” alone does not distinguish the screened update. Its use of a
sample kernel basis is also not automatically identical to token-indexed
historical Key/Value retrieval under the repository's operational Keyless
definition. Those differences limit full-model equivalence claims but do not
remove the direct overlap in the state prediction and innovation equations.

No implementation or experiment was warranted: equation-level overlap and
the absence of a specified unmet task already fail the admission gate. The
review does not conclude that all kernel filters are non-Keyless or that no
KSKBL mechanism can exist. It concludes that renaming this filtering pattern,
removing explicit Key matrices, shrinking its basis, or putting it in a
PyTorch block would not be an original KSKBL core. See
`candidates/K11/DERIVATION.md`, `PRIOR_ART.md`, and P53 in `PITFALLS.md`.

## Continuation-sufficient memory and kernel-attention boundary: 2026-12-05

### Primary source and theorems inspected

Alvarez's arXiv preprint *Prediction Is Not a Sufficient Memory State*
(arXiv:2610.13881v1, submitted 2026-10-09) distinguishes a state that
reproduces the current readout from one that supports future updates. The
relevant exact results are scoped to specified update systems:

- For cumulative ridge regression, the exact continuous state requires the
  predictor coordinates plus the symmetric sufficient-statistic matrix;
  on zero-label histories, the predictor is fixed at zero while the matrix
  still contributes `d(d+1)/2` distinguishable coordinates.
- For a stated class of smooth convex residual losses on unrestricted real
  feature and label domains, finite-dimensional continuous exact closure is
  characterized by polynomial losses. The bounded logistic result gives a
  separate non-polynomial obstruction on its specified data family.
- The finite-bit theorem gives matching average squared-error exponents for
  a specific one-update ridge task under random unit-vector probes. Its
  upper code is an offline quantizer; it does not establish an efficient
  streaming quantizer or a language-model memory lower bound.
- For normalized attention with a strictly positive query-key score function
  `kappa` (the paper calls this kernel attention),

      Z_h(q) = sum_i t_i kappa(q, k_i)
      B_h(q) = sum_i t_i kappa(q, k_i) v_i
      f_h(q) = B_h(q) / Z_h(q)

  two alternative one-token continuations with the same appended key and
  values `0` and `e_1` recover the old `Z_h(q)` and `B_h(q)` from their
  outputs. Thus the normalized readout alone is not a continuation state.
  The theorem statement uses score-section span and does not require a
  Mercer positive-definite kernel; do not infer an RKHS from the terminology.
  If the score-section span has finite dimension `r_kappa`, the exact
  continuous state dimension for positively weighted histories is
  `r_kappa * (p + 1)`; an infinite section span admits no fixed finite
  continuous state under the theorem's assumptions. For unweighted
  exponential attention over an open query set and distinct real keys, the
  exact length-`N` state dimension is `N * (d + p)`.

### Relation to KSKBL and candidate disposition

This is a major boundary on generic claims that kernel attention can be
compressed to fixed continuous memory while preserving every query and
continuation. It does **not** provide a KSKBL operator or establish that all
finite-state sequence models fail: finite key dictionaries, restricted
queries, approximate criteria, task-average risk, and different read/write
semantics change the problem.

The attention theorem retains token-indexed keys/values and uses query-to-key
score evaluation. Its general score need not be a positive-definite kernel,
so the theorem is not in itself an RKHS result. The exponential-dot-product
special case is a valid positive-definite kernel on the common real domain.
Neither variant meets KSKBL's
project-specific Keyless rule. It is not a complete-model equivalence result
for KSKBL. K10's query-free itemwise pool is algebraically a fixed-query
weighted-sum restriction (for example, `q = 1`, `k_i = a_i`, and
`kappa(q,k_i) = exp(q*k_i)`), but this restricted pooling identity does not
give K10 a kernel-dependent training rule or order sensitivity. K10 remains
rejected for its existing reasons; no candidate status changes here.

K2's generic fixed-horizon TV packing proposition is also not equivalent to
Alvarez's task-specific exact continuous-state dimension theorem or
randomized average finite-bit ridge law. The resource objects, losses, and
quantifiers differ. The new source strengthens the prior-art boundary around
continuation-aware state capacity but supplies no new KSKBL algorithm.

### Adversarial conclusion and limitations

The strongest challenge to a future keyless sequence-kernel proposal is that
it may preserve only current outputs or a normalized state and silently lose
information required after the next input. The paper supplies concrete
continuation probes for ridge and kernel-attention systems. A future KSKBL
candidate must state its own allowed continuations and prove that its stored
state suffices for them, or quantify approximation error on a declared task
distribution. It cannot transfer Alvarez's bounds to a different sequence
learner without a reduction.

The inspected source is a 35-page arXiv preprint. Relevant body sections and
appendices were inspected, but the results were not independently
reproduced, the supplementary executable checks were not run, and peer-review
status was not verified. See `PRIOR_ART.md`, the K2 record, and P54 in
`PITFALLS.md`.

## Recurrent signature features with adaptive forgetting: 2026-12-05

### Prior-art result

The primary result is Tóth, Adachi, Osborne, and Oberhauser, “Learning to
Forget: Bayesian Time Series Forecasting using Recurrent Sparse Spectrum
Signature Gaussian Processes,” AISTATS 2025 (PMLR 258:4654–4662).
The inspected paper defines random Fourier signature features (RFSF) and
adds channel-wise exponential age weighting to each signature increment.
For signature level \(m\), its RFDSF state has the form

\[
\Phi_m(x_{0:l}) = \sqrt{2^m/D}\sum_{i\in\Delta_m(K)}\frac{1}{i!}
\bigodot_{p=1}^{m}\lambda^{\odot(l-i_p)}\odot
\delta\varphi^{(p)}(x_{i_p}).
\]

The paper gives the recursive update

\[
\Phi_m(l)=\lambda^{\odot m}\odot\Phi_m(l-1)
+\sum_{p=1}^{m}\frac{1}{p!}\lambda^{\odot(m-p)}\odot\Phi_{m-p}(l-1)
\odot\bigodot_{q=m-p+1}^{m}\delta\varphi^{(q)}(x_l),
\]

with \(\lambda\in\mathbb{R}^D\), feature levels through truncation order
\(M\), and \(\Phi_0=1\). The full method also learns a Bayesian linear
readout and random Fourier feature distributions using variational
inference; its objective is a modified predictive-GP objective with a
latent-variance penalty. The authors describe the level recurrence as
parallelizable by scan. They state work complexity
\(O((M+W)MLD+MLDd)\), where \(W\) is the fractional-differencing window;
for fixed \(M,W,D,d\), this is linear in sequence length \(L\). A parallel
scan's depth is not a sublinear-work guarantee.

The main variational factorization lists distributions for the readout,
frequencies, and phases, not for \(\lambda\). The authors' public PyTorch
implementation resolves the parameter treatment: `_feature.py` registers
`raw_decay` as a trainable parameter and constrains its transformed value to
\([0,1]\). This is a deterministic learned decay parameter, not a variational
random variable in the listed posterior. The code was inspected read-only;
none of it was copied or executed. See `PRIOR_ART.md` for the source link.

Under KSKBL's operational definition, the RFDSF feature update is Keyless:
it recursively updates level/channel features and does not query token-indexed
past addresses to retrieve their values. It is also genuinely kernel-based:
the random Fourier signature features approximate a signature kernel and
participate in the Gaussian-process learning rule. This makes RFDSF a close
prior-art architecture for KSKBL's stated mechanism family, beyond a mere
analogy to deleting a Transformer Key projection.

### Adversarial result and remaining question

Any proposal using the same level-wise decayed-signature feature definition
and recurrence is substantially equivalent at the core-operator level and
must be rejected as a new KSKBL core. A different posterior, output head,
feature sampler, decay constraint, or PyTorch implementation does not change
that verdict. The paper's full RS\(^3\)GP objective and posterior also create
direct overlap for a candidate adopting those learning components. This is
not a claim that all possible KSKBL neural architectures are identical to
RS\(^3\)GP; such a judgment requires a concrete candidate and comparison.

No KSKBL candidate was created from this source. A remaining research
question must specify a process family, continuation probes, objective, and
state budget where a positive-definite kernel changes a genuinely keyless
state transition or learning rule, then establish a falsifiable capability
or error result not implied by recurrent signature GPs, predictive kernel
states, RKHS filters, or finite-state prediction results. No such task,
operator, theorem, or empirical result is established here. Do not propose
an equation until the task and resource assumptions are fixed.

The official PMLR paper pages for Eqs. 13–19 and 25–29, Algorithms 1–2, and
the arXiv HTML were inspected. The equations were not independently
re-derived in executable code, the authors' experiments were not reproduced,
and the result is not a global novelty search or originality certification.
No candidate status changed; Phases 1–3 remain in progress and Phases 4–6
remain incomplete.

## Kernel causal-state mechanism screen: 2026-12-05

### Primary-source findings

Read Brodu and Crutchfield, “Discovering causal structure with
reproducing-kernel Hilbert space ε-machines,” Chaos 32, 023103 (2022),
DOI 10.1063/5.0062829. Their causal states are equivalence classes of
histories with identical conditional future laws. A characteristic-kernel
mean embedding maps each such law into an RKHS. The paper also develops an
estimated causal-state evolution operator and a prediction procedure.

Read Jurgens and Brodu, “Inferring Kernel ε-Machines: Discovering Structure
in Complex Systems,” Chaos 35, 033162 (2025), DOI 10.1063/5.0242981,
arXiv:2410.01076. Its empirical estimator forms past windows \(x_i\), paired
future windows \(y_i\), and positive-definite past/future kernels. For a
current history \(x\), one displayed regularized estimator is

\[
\alpha(x)=(G^X+\gamma I_N)^{-1}K_X(x),\qquad
\widehat{\sigma}_x=\sum_{i=1}^N\alpha_i(x)k^Y(y_i,\cdot).
\]

Thus the empirical path compares the current history with a stored library
of past windows and represents the estimated future law by a weighted
combination of stored future features. The paper develops reduced diffusion
coordinates for the empirical causal-state set and states that inferring
the empirical state dynamics for its reported applications is left to future
work. The 2022 paper separately does estimate state evolution; the 2025
scope statement must not be generalized to it.

### Equivalence and limits

The predictive-state semantics are already established: if a KSKBL proposal
defines \(s_t\) as the characteristic RKHS embedding of the conditional law
of the entire future given the full history, then equality of \(s_t\) has
the same predictive-equivalence meaning on the kernel's characterized law
family. A finite-horizon target alone need not remain closed when its
prediction window shifts. Using the induced inner product as a history
similarity is the standard feature-kernel construction. Reusing this state
definition, causal quotient, or generic evolution/readout principle is
direct mechanism overlap.

This finding is not complete-model equivalence. The cited work addresses
causal-state discovery, process prediction, and empirical kernel embeddings;
it does not thereby become identical to a differentiable, supervised,
fixed-state neural sequence layer. The empirical estimator uses a
sample-dependent representation and query-to-window kernel evaluation, so
it is not an O(1)-storage streaming algorithm as written. A diffusion
embedding of empirical states does not prove exact finite-dimensional
recurrent closure. Conversely, fixed storage or neural parameterization
alone would not establish a new learning mechanism.

The Keyless assessment is also scoped. The conceptual causal-state update
has no Transformer-style token-addressed KV read. The empirical estimator
does query stored training histories through a kernel Gram representation.
That is support-sample retrieval rather than token-indexed cache retrieval,
but its storage and read path must be described explicitly under the
project's operational rule.

### Adversarial disposition

Classification: direct prior art for kernel embeddings of predictive causal
states and their prediction/evolution; not a proof that every KSKBL model is
equivalent. No candidate is opened, and no originality status is assigned.
No task-specific gap, new update operator, theorem, implementation, or
learning result follows from this screen. The next research question must fix
a process family, allowed continuation set, state budget, objective, and
testable capability, then compare against kernel ε-machines, predictive-state
models, finite-state predictors, recurrent kernel filters, and sequence
kernels before deriving an operator.

The 2022 and 2025 primary full texts were inspected; their experiments were
not reproduced. See PRIOR_ART.md, KERNEL_CAUSAL_STATE_SCREEN.md, and P58 in
PITFALLS.md. Phase 3 remains open and Phases 4–6 remain incomplete.

### Fixed-dimensional predictive filters: RFF-PSR and RPSP

The AAAI 2018 Predictive State Representation with Random Fourier Features
(RFF-PSR) paper and the ICML 2018 Recurrent Predictive State Policy (RPSP)
paper and supplement were inspected. RFF-PSR represents a controlled process
state through conditional future-observation features given future actions,
and combines random Fourier features (RFFs), kernel embeddings, moment
matching, and recursive filtering.
RPSP employs a linear state-extension map followed by conditioning with
kernel Bayes rule. Its filter is a differentiable recurrent computation;
prediction error is optimized through backpropagation through time. The
reported RFF observation/action features are reduced by PCA to a finite state
dimension (10–30 in the paper's experiments).

This is strong adjacent prior art for fixed-dimensional, kernel-based
predictive state updates that do not query token-indexed past contents, and
for training such a filter with a prediction objective. It means the
combination “kernel feature state + recursive update + prediction loss +
fixed-size storage” cannot be claimed as a KSKBL contribution by itself.

The scope differs: RFF-PSR/RPSP address controlled, partially observed
systems, condition on future actions, and use finite-horizon predictive
states and a policy objective. The finding is therefore not complete-model
equivalence to a generic neural next-token layer. A future candidate must
show a task-level distinction under matched feature/state size, horizon,
parameter count, and learning objective. Their reported experiments were
not reproduced; no new candidate, implementation, test, or performance
claim was made.

## Infinite-memory predictive-state estimation: 2026-12-05

Wieck-Sosa and Shalizi's arXiv v4 model is
\[
X_{t+1}=G(\varepsilon_{t+1},S_t),\qquad
S_t=\tau(S_{t-1},X_t)=R(X_{-\infty:t}),
\]
with a recursively updated state sufficient for the future. Theorem 1 shows
that one-step predictive sufficiency plus recursive closure implies
all-horizon sufficiency. Theorems 2–3 use \(k\geq2p+1\) random Fourier
functions of a finite future block to identify a state space with intrinsic
Hausdorff dimension \(p\) and its one-step conditional law, almost surely under
compact-semialgebraic, state-identifiability, and analytic-characteristic-
function assumptions.
The \(2p+1\) finite-witness step is attributed by the paper to Amir et al.'s
2023 finite-witness theorem for analytic families, a general embedding result
that is not a sequential learning operator.

The finite feature map induces the positive-definite future-block kernel
\(k_\varphi(u,v)=\langle\varphi(u),\varphi(v)\rangle\). Its conditional
feature mean \(Z(h)=\mathbb{E}[\varphi(U)\mid h]\) induces a positive-
definite kernel on histories,
\[
K_\varphi(h,h')=\langle Z(h),Z(h')\rangle
=\mathbb{E}_{U\sim P_h,V\sim P_{h'}}[k_\varphi(U,V)],
\]
with rank at most \(k\). This kernel is not generally characteristic over
unrestricted future-law families; Theorem 2 gives injectivity only on the
specified predictive-state space under its assumptions. The authors frame
the random features as witnesses rather than kernel approximations. The
induced-kernel interpretation is an independent mathematical inference, not
their stated algorithmic interpretation.

Because \(\Phi:s\mapsto Z\) is injective almost surely and the latent state
updates by \(S_{t+1}=\tau(S_t,X_{t+1})\), an exact transition on the image
\(\mathcal{Z}=\Phi(\mathcal{S})\) can be defined by
\[
\widetilde{\tau}(z,x)=\Phi\!\left(\tau(\Phi^{-1}(z),x)\right).
\]
Thus \(Z_{t+1}=\widetilde{\tau}(Z_t,X_{t+1})\) is an abstract state
reparameterization, not a distinct update mechanism. The paper's implemented
estimator instead uses an RNN to estimate witness expectations and an MDN for
the next-observation law;
it does not compute this conjugate map or evaluate \(k_\varphi\) at runtime.
The convergence analysis imposes stationarity, exponential beta-mixing, and
network-class assumptions; widths may grow with sample size. The reported
synthetic and *C. elegans* experiments were not reproduced.

This is strong prior art for finite kernel-feature predictive states and
keyless recurrent generative estimation under the project's broad feature-map
criterion. It does not establish complete-model equivalence to an
unspecified KSKBL architecture. “Predictive state,” “finite witnesses,” and
“recurrent estimation” alone are not novelty claims; a candidate needs a
distinct operator or resource-constrained property beyond this work, PSRNN,
HSE-PSR, RFF-PSR/RPSP, and kernel causal states. No candidate was opened.
See P83–P84 and PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md.

## Recurrent kernel machines for sequence modeling: 2026-12-05

Liang et al. (NeurIPS 2019) derive a sequence model from a recurrent kernel
machine. Their fixed-dimensional memory cell and output are

\[
c_t = \widetilde{X}x_t + q_\theta(c_{t-1}),\qquad
h'_t = q_\theta(c_t),\qquad y_t = A h'_t.
\]

The construction views kernel evaluations through an implicit feature map
and states a Mercer condition. The paper adds recurrent feedback and derives
input/forget/output-gated variants. It uses the output for next-word
prediction and reports Penn Treebank and WikiText-2 perplexity. No reported
experiment was reproduced here.

Under the repository's operational Keyless criterion, this cell carries a
fixed state and does not retrieve token-indexed historical values by
querying stored token addresses. It is therefore direct prior art for the
intended keyless, kernel-based, recurrent sequence-learning category. K0's
restricted recurrence relationship is separately described in PRIOR_ART.md;
the present finding is broader and rules out treating the generic category
itself as unoccupied.

**Classification:** substantial prior-art overlap at the mechanism-family
level; no complete-model equivalence claim is made for an unspecified KSKBL
architecture. Any candidate needs a concrete task and a term-by-term
comparison of kernel construction, state update, feedback, readout, and
resource budget. A different pointwise nonlinearity, gate, parameterization,
or implementation is not enough absent a task-level property. No candidate
or originality status is assigned. The primary paper's experiments were not
reproduced, and this remains a targeted literature screen rather than a
global novelty certification.

## Prefix-Scannable Models and recurrent-kernel parallelism: 2026-12-05

The recurrent kernel machine of Liang et al. (2019) evaluates a memory
recurrence through `q_θ(c_{t−1})`; the paper identifies the resulting hidden
computation as sequential and notes its training-parallelism limitation. This
is a limitation of that recurrence as written, not a lower bound against all
possible RKM reformulations.

Yau et al. (ICLR 2026) define Prefix-Scannable Models (PSMs) over chunk
encodings, a binary aggregator, chunk inference, and an identity. Their
associative affine aggregator covers established scan-compatible families.
Their broader PSM definition also admits non-associative aggregators by
fixing a Blelloch tree; the binary-counter online algorithm reproduces that
same tree using logarithmically many aggregate roots. For non-associative
aggregation, this tree result is not equivalent in general to the ordinary
left-fold recurrence. The elementary identity-bearing witness
`a ⊕ b = a + b + a²b²` gives `(1 ⊕ 1) ⊕ 2 = 41` and
`1 ⊕ (1 ⊕ 2) = 57`.

The PSM abstraction gives no positive-definite-kernel condition and no
project-specific Keyless guarantee. Its generic scan/tree method is prior art
against claiming prefix scan, sequential/parallel duality, or
non-associative tree aggregation as a standalone contribution. Its
non-associative online stack grows as `O(log r)` in the number `r` of chunks,
while associative fixed-dimensional affine recurrences belong to established
scan families. A candidate must separately define its kernel-dependent
operator, exact parenthesization, state budget, and keyless read/write path.

There is a pseudocode/accounting caveat in the online complexity argument.
Algorithm 2 emits each prefix by folding all occupied roots. This costs
`popcount(m)` aggregator calls at prefix length `m`; summing these calls gives
`Θ(R log R)` over `R` chunk prefixes, in addition to the linear total number
of carry merges. A cached fold per occupied root restores linear total `Agg`
calls with `O(log R)` memory while preserving the same MSB-to-LSB fold. The
cache at level `k` stops at that root; when a carry creates a new root at `k`,
the nearest occupied higher-level cache remains unchanged and supplies the
prefix for one new aggregation. This invariant is not shown in the inspected
algorithm. With an array scan, root-level inspections sum to `O(R)` over a
stream: for `R = 2^L`, a gap of `d` between the lowest two set bits occurs
`2^(L-d) - 1` times, giving total probes
`Σ_{d=1}^{L-1} d(2^(L-d)-1) < 2R`; arbitrary `R` is bounded by the next power
of two. This is a unit-cost slot-access argument, not a device benchmark. The
cache is a correction to the displayed pseudocode's operation accounting,
not a refutation of the paper's PSM complexity claim. The standalone
diagnostic `research/diagnostics/psm_prefix_cache_audit.py` matched exact
parenthesizations against a static Blelloch scan through 512 chunks and at
non-power-of-two boundaries padded with identity leaves. It counted 2,816
printed-procedure calls, 1,013 cached calls, and 968 root-level inspections
at 512 chunks. It is a finite
check, not a runtime benchmark. See P62 and P63 in `PITFALLS.md`.

**Classification:** computational-family overlap and a design constraint;
not equation-level equivalence between PSMs and the complete RKM family, and
not equivalence to any unspecified KSKBL candidate. No K12 candidate, new
operator, KSKBL implementation, model test or experiment, or performance
claim was produced. A standalone audit diagnostic is documented above. The
official ICLR 2026 full text was inspected, including Definition 3.1,
Lemma 3.4, Theorem 3.5, Corollary 3.6, and the complexity appendix. The
paper's experiments were not reproduced. See `PREFIX_SCAN_SCREEN.md`,
`PRIOR_ART.md`, and P61 in `PITFALLS.md`.

## K12: group-product state with a kernel readout — 2026-12-05

Let \(G\) be a finite group and let \(w=(x_1,\ldots,x_n)\in G^n\). The
screened state and sequence map are

\[
g_0=e,\qquad g_t=g_{t-1}x_t,\qquad
\Pi(w)=x_1\cdots x_n.
\]

For a feature map \(\psi:G\to\mathcal H\), set
\(k_G(g,h)=\langle\psi(g),\psi(h)\rangle\) and
\(K(w,v)=k_G(\Pi(w),\Pi(v))\). For any finite histories \(w_i\) and real
coefficients \(c_i\),

\[
\sum_{i,j}c_i c_j K(w_i,w_j)
=\left\|\sum_i c_i\psi(\Pi(w_i))\right\|^2\geq 0.
\]

This proves PSD under the stated feature-map assumption. It is the standard
pullback-kernel construction. Fukumizu et al. (NeurIPS 2008) establish
positive-definite group kernels of the form \(\phi(h^{-1}g)\). Marchetti et
al. (ICML 2026) study the finite-group cumulative-product sequence task. Their
Eqs. 19–21 construct a quadratic RNN with a nonlinear hidden state but decoded
prefix outputs equal to the encodings of the cumulative products; the hidden
width is independent of sequence length. Eqs. 22–26 give a balanced
associativity-based parallel construction. Thus the task and computed prefix
map overlap directly, but K12's explicit group-element state is not the same
internal parameterization as the paper's constructed RNN, and the paper does
not analyze whether gradient descent converges to its construction.

For noncommuting \(a=(12)\), \(b=(23)\) in \(S_3\), the recurrence is
order-sensitive since \(ab=(123)\ne(132)=ba\). For chunks \(u,v\),
\(\Pi(uv)=\Pi(u)\Pi(v)\), giving standard associative chunk composition.
Neither property distinguishes the update from the analyzed group task.

The map \(\Pi\) is many-to-one. For example,
\(\Pi((a,b))=ab=\Pi((ab,e))\), yet the last tokens differ. Any deterministic
readout that sees only \(g_n\), including any kernel on \(g_n\), gives the
same result for these histories. Therefore the update cannot represent every
causal sequence target; it is sufficient only for targets constant on the
fibers of \(\Pi\), including cumulative-product prediction itself.

**Classification:** the group-product sequence computation and its decoded
prefix semantics are **Substantially Equivalent** to the published finite-group
composition mechanism. The internal state parameterizations are not asserted to
be identical. The PSD kernel component is established group-kernel / pullback
machinery. This is not a finding that every full architecture with a kernel
readout is equivalent to the cited paper. K12 is **Rejected** as a KSKBL core
because no distinct task, learning rule, or matched-budget capability was
specified. The review did not implement code or run experiments. The inspected
primary full text was the authors' arXiv v2 HTML, cross-checked against the
official PMLR proceedings record; the experiments were not reproduced. See
`candidates/K12/DERIVATION.md`, `PRIOR_ART.md`, and P64/P77 in `PITFALLS.md`.

## Infinite-memory logistic prediction and online Newton state — 2026-12-05

Aggarwal (2026) defines a source class with exogenous independent sign
inputs and binary marks whose conditional log-odds are
$\sum_{j=1}^{t}\theta_j U_{t+1-j}$, subject to $|\theta_j|\leq r_j$ and
$\sum_j r_j\leq B$. For each lag, the number of affected prediction rounds
is $n_{T,j}=(T-j+1)_+$. The paper's minimax excess log-loss scale is
$\Gamma_T(r)=\sum_{j\leq T}\log(1+n_{T,j}r_j^2)$, up to its stated
constants. This is a source-specific information/regret result, not a
theorem about arbitrary neural sequence models.

Its known-horizon online Newton construction retains
$S_T=\{j\leq T:n_{T,j}r_j^2\geq1\}$, uses explicit envelope-scaled lag
coordinates, and updates a dense curvature matrix. The paper counts
$O(m^2)$ curvature work per round and $O(m^2+\max S_T)$ storage for
$m=|S_T|$. For any fixed lag with positive envelope radius, the active
condition eventually holds as $T$ increases. Thus, with infinitely many
positive radii, this construction's active dimension is not bounded
independently of horizon. For nonincreasing exponential and polynomial
envelopes, the threshold implies logarithmic and $T^{1/(2s)}$-scale active
windows, respectively, in the regimes analyzed in the source.

The curvature matrix summarizes online parameter adaptation, and the input
buffer holds recent exogenous observations. Neither should be conflated with
a neural architecture's fixed-size learned history state. The source does
not use a Mercer kernel: it is a logistic lag-feature predictor trained with
online Newton steps. We classify it as direct prior art for the stated
long-memory source class and regret objective, but not as a complete-model
equivalence to KSKBL. The predictor uses an established ONS update, so it
cannot supply a novel core mechanism by itself. The regret theorem does not
prove a fixed-state lower bound for neural models. See P65 in
`PITFALLS.md` and `PRIOR_ART.md`.

No K13 candidate, kernel operator, implementation, test, or experiment was
created from this screen. Its role is to sharpen task and state-budget
requirements for a future independent derivation.

## Online approximate Bayes, coordinate truncation, and sparse GP updates — 2026-12-05

Ohn (2026) studies computational approximations to sequential Bayesian
prediction. Two sections are relevant but describe different model classes.

In Section 4, contexts are i.i.d. positive-integer categories `X_t=j`,
responses follow a canonical exponential family with a fixed parameter
coordinate `θ*_j`, and the coordinates lie in a Sobolev ellipsoid. The exact
posterior factorizes across coordinates. Algorithm 2 stores the conjugate
sufficient statistics
`N_(t,j)=Σ_(i≤t) 1{X_i=j}` and `S_(t,j)=Σ_(i≤t)Y_i 1{X_i=j}` for the first
`m` coordinates and retains the prior on the unresolved tail. Under the
paper's oracle smoothness and prior assumptions, `m ≍ T^(1/ζ)`, where
`ζ=a+2s+1`, yields minimax regret order `T^(1/ζ)` with `O(m)` memory and
constant state-update work per observation. The lower bound is on
predictive regret, not on the memory required by all algorithms.

Because these statistics are sums over observed pairs, permuting the same
pairs leaves the terminal posterior and the next prediction unchanged.
The conditional source has no order-dependent transition from one token
history to the next; it is not a causal sequence-history state in the
project's first-stage task definition. It is also not a kernel mechanism.

In Section 5, the paper's random-design GP regression uses the first `J`
population spectral features. Let `φ_i=ψ_(1:J)(X_i)` and let `σ_ξ²` be the
observation-noise variance. Its posterior statistics are
`V_(t,J)^(-1)=Λ_J^(-1)+σ_ξ^(-2)Σ_(i≤t)φ_iφ_i^T` and
`b_(t,J)=Σ_(i≤t)φ_iY_i`. The covariance statistic has the recursive
Sherman–Morrison update

`V_(t+1,J) = V_(t,J) - V_(t,J) φ_(t+1) φ_(t+1)^T V_(t,J) / (σ_ξ² + φ_(t+1)^T V_(t,J) φ_(t+1))`,

and the feature-response statistic is updated additively. This is exact
online computation of the sparse variational posterior in that inducing
family and costs `O(J²)` per observation. The paper chooses
`J ≍ T^(d/(d+2s))` for its regret rate, so the kernel-posterior state is
horizon-growing. Both posterior statistics are sums over the paired
observations, so the terminal posterior and next prediction are invariant
to sample order. The regression target is pointwise in the current
covariate, not a causal transition over ordered token history.

**Classification:** Section 4 is direct prior art for sublinear-memory
online Bayesian prediction in its specified i.i.d.-context model. Section 5
is close kernel-based online-prediction prior art for inducing-feature
compression and recursive covariance updates. Neither is a complete-model
equivalence to an order-sensitive KSKBL sequence architecture. A candidate
that uses coordinate truncation or the sparse-GP posterior update without a
distinct sequence task and a proved capability would have substantial
mechanism overlap. No candidate was created from this screen. The paper
assumes known smoothness, oracle prior/rank choices, and other model-specific
conditions; its regret theorems do not prove a fixed-state neural lower
bound. See PRIOR_ART.md and pitfall P66.

## Predictive sufficiency is target-specific, not a candidate mechanism

For a deterministic state `S=f(H)` and a fixed finite future block `Y`,
strict propriety makes the state-only Bayes prediction optimal exactly when
`P(Y|H)=P(Y|S)` almost surely. Under log loss, the excess Bayes risk is the
expected conditional KL divergence. The statement does not imply equivalence
for a longer horizon, a different loss, or histories outside the process
support. A single-prefix separator example distinguishes one-step and
two-step sufficiency; by contrast, exact one-step conditional laws at every
reachable prefix plus an exact closed state update imply all finite-horizon
laws by induction. The assumptions and proof are in
`PREDICTIVE_SUFFICIENCY_BOUNDARY.md`.

This is a decision-theoretic derivation, not an originality result. Predictive
state representations and computational-mechanics causal states already use
future predictions or continuation laws to represent state; RKHS causal-state
work adds kernel inference to that family. A characteristic kernel on
predictive laws does not establish a finite recursive update or a KSKBL
learning mechanism. No K13 candidate or code was created, and no prior
candidate status changes. See PRIOR_ART.md and P67 in PITFALLS.md.

## Kernel scoring of future paths and prequential training

The kernel-score formula for a forecast law `P` and target `y` is
`E[k(X,X')] - 2 E[k(X,y)]`. Under the true law `Q`, its expectation equals
`MMD_k^2(P,Q) - ||mu_Q||^2`, so the minimizer is the true law only when the
embedding is injective on the stated law class. This is a standard scoring
rule identity, not a new KSKBL objective.

Primary-source review found three relevant layers of prior art: Bonnier and
Oberhauser's signature-feature scoring rules on paths; Pacchiardi et al.'s
prequential scoring-rule training of generative neural forecasters, including
kernel scores; and Dodson and Dutta's signature-kernel score on full future
paths with sliding-window prequential training of a multi-step generative
U-Net. The last work's score acts on generated and observed output paths; its
reported U-Net is not a kernel-updated fixed recurrent hidden state. The
review establishes objective/component overlap, not full-model equivalence
to an unspecified KSKBL architecture. The forecasters and experiments were
not reproduced. No K13 candidate was created. See
`PREQUENTIAL_KERNEL_SCORE_SCREEN.md`, `PRIOR_ART.md`, and P69–P70.

Under any strictly proper loss on the same target-law class, zero excess risk
from history compression requires preservation of the same conditional
future law. A characteristic kernel score therefore changes the divergence
geometry but not the exact predictive quotient; a non-characteristic kernel
may fail to distinguish laws. Approximate state compression can depend on
the selected divergence. This is a standard consequence of propriety, not a
new state-construction result. The signature-kernel score also has
source-reported `O(P M^2)` pairwise path-kernel terms per window before
generation and backward costs; its per-kernel complexity is conditional on
the solver regime. See `PREDICTIVE_SUFFICIENCY_BOUNDARY.md` and P71.

## Predictive-state and predictive-compression overlap

The source equations add two scoped prior-art findings. HSE-PSR's state is a
conditional RKHS operator over future observation/action tests; its causal
update extends the tests with the current action and applies kernel Bayes'
rule to the observed outcome. This is direct mechanism-level overlap with a
candidate whose core is a kernel predictive state and observation update.
Its empirical infinite-RKHS Gram form uses a training-history support, while
the paper separately allows finite low-dimensional RKHSs. It is not claimed
to be a complete-model equivalent of a general KSKBL layer.

NPRD's objective `I(Z; future) - λ I(past; Z)` under the past-to-code-to-
future Markov condition is the predictive information bottleneck already
identified in K1-B. Its recurrent neural encoder/decoder are an established
implementation of that objective, not a kernel transition. This is direct
objective overlap, not full-model equivalence.

Thus generic predictive future embeddings, kernel conditioning, and
predictive memory compression are not available novelty claims. Any later
candidate needs a distinct sequence-kernel state transition, a specified
process and budget, and a falsifiable task-level distinction against these
methods and the recurrent kernel/predictive-state methods already screened.
No candidate was admitted by this review. See
`PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md` and P72.

## K13: truncated path-signature state — 2026-12-05

### Candidate equations

For \(x_t\in\mathbb{R}^d\), interpreted as the increment of a
piecewise-linear path, K13 fixes an order \(m\) and updates the truncated
tensor state by

\[
S_0=(1,0,\ldots,0),\qquad
S_t=S_{t-1}\otimes_m
\left(1,x_t,\frac{x_t^{\otimes2}}{2!},\ldots,
\frac{x_t^{\otimes m}}{m!}\right).
\]

It defines \(k_m(X,Y)=\langle S_m(X),S_m(Y)\rangle\). The Gram matrix is
positive semidefinite because this is an explicit inner-product feature map.
Truncated tensor multiplication is associative, so the chunk law is the
truncated Chen identity. The state has \(H_m=\sum_{j=0}^{m}d^j\) coordinates;
a dense update costs \(O(mH_m)\) per token, with the dimension exponential
in \(m\) for fixed \(d>1\).

### Equation-level comparison

Király and Oberhauser's sequentialized sequence kernels use ordered tensor
moment features and include the signature/path-kernel construction. For
piecewise-linear paths, the K13 levels are precisely the truncated iterated
integrals of that standard signature feature map. Thus K13 does not propose a
new state representation, kernel, or chunk operation. Its exact relation is
feature/state-level overlap; it is not an assertion that the paper's full
learning framework is the same complete model as K13.

The signature-kernel Goursat-PDE work independently establishes the full
path-kernel object. Tóth et al.'s recurrent decayed random Fourier signature
features add a learned predictive system around a closely related causal
signature state. The latter is not complete-model equivalence, but it
precludes presenting recurrent signature features plus a standard readout as
a distinct core mechanism without another proved contribution.

K13 generalizes K3's degree-two signature projection only in truncation
order. It inherits the same Chen-algebra state construction. The feature map
is keyless under the repository's operational definition and can support a
valid kernel; satisfying those conditions does not resolve the direct prior
art overlap. Its fixed-order state also discards information above degree
\(m\), while increasing \(m\) incurs exponential state and update costs.

**Disposition:** Rejected as a KSKBL core before implementation. No code,
tests, or experiments were added. This is not full-model equivalence to any
single cited paper. See `candidates/K13/DERIVATION.md`, `PRIOR_ART.md`, and
pitfall P25.

### Random Fourier signature features — 2026-12-05

Tóth, Oberhauser, and Szabó define Random Fourier Signature Features (RFSF),
including diagonal projection (RFSF-DP) and tensor random projection
(RFSF-TRP). Equation 38 of the full arXiv v2 paper sums elementwise products
of independently projected Fourier increments over strictly increasing
time-index tuples. Partitioning those tuples according to whether they
contain the newest increment gives the exact online recurrence

\[
u_{m,t}=u_{m,t-1}+u_{m-1,t-1}\odot g_{m,t},
\quad u_{0,t}=\mathbf{1},
\]

with degrees updated in descending order. The fixed-width feature has a
positive-semidefinite inner-product kernel, and its sequence-length cost is
linear for fixed truncation and projection dimensions. This recurrence is an
independent derivation from the paper's feature equation; it is not a claim
that the paper presents the method as an autoregressive neural layer.

The overlap is substantive at the feature and kernel component level:
ordered sequence features without query-key lookup, random tensor projection,
finite-dimensional causal state, and linear-in-length construction are
already present. The paper's evaluated predictor is an SVM over fixed
sequence features, so this audit does not assert complete-model equivalence
to a learned autoregressive KSKBL architecture. The finite NumPy check in
RFSF_STREAMING_AUDIT.md validates the derived identity for one seeded
instance only; it does not reproduce the paper's theorem, experiments, or
learning results.

No new candidate was admitted. Randomly projected signature features and
their online recurrence are now explicit exclusions from future novelty
claims unless a separate, falsifiable contribution is established. See P80.

The paper's RFSF-DP branch (Definition 5 and Eq. 31) independently samples
one two-dimensional Fourier feature per level and diagonal sample index, then
uses ordered tensor products. Its dimension is
\(r(2^{M+1}-1)\), with dataset feature cost
\(O(N\ell r(Md+2^M))\). Partitioning its increasing-index tuples at the
newest index gives a tensor recurrence with state \(O(r2^M+d)\), exponential
in truncation order. The DP and TRP branches therefore occupy distinct
state/compute tradeoffs within the same prior-art feature family. The DP
identity and its diagnostic layout correction are recorded in
RFSF_STREAMING_AUDIT.md and PITFALLS.md P81.

## State-space “kernel” terminology audit — 2026-12-05

### Source definition

An anonymous manuscript marked under review at ICLR 2026, *On Structured
State-Space Duality*, defines a time-varying SSM by

\[
h_t=A^t h_{t-1}+b_t x_t,\qquad y_t=c_t^\top h_t,
\]

and names its unrolled input-output coefficients

\[
M_{t,s}=\begin{cases}
c_t^\top A^tA^{t-1}\cdots A^{s+1}b_s,&s\leq t,\\
0,&s>t
\end{cases}
\]

the “SSM kernel.” In context, \(M\) is a lower-triangular causal linear
operator over time indices and its semiseparable rank is bounded by the
state dimension. The source then relates this operator to masked-attention
representations. Its word “kernel” does not by itself assert a Mercer kernel
on a domain of sequence examples.

### Two-step counterexample to positive definiteness

Take a scalar state and two time steps with \(A^2=1\), \(b_1=1\),
\(c_1=0\), \(b_2=0\), and \(c_2=1\). Then the coefficient matrix is

\[
M=\begin{bmatrix}0&0\\1&0\end{bmatrix}.
\]

It is not symmetric. A real positive-definite kernel must produce symmetric
positive-semidefinite Gram matrices, so this valid SSM coefficient matrix is
not such a Gram matrix. It is a causal impulse-response operator. Other
parameter choices might yield symmetric positive-semidefinite matrices, but
that property must be established separately and does not change the general
classification.

**Disposition:** This is a terminology and prior-art boundary, not a new
KSKBL candidate. KSKBL's RKHS kernel gate continues to require a specified
domain and symmetric positive-semidefinite finite Gram matrices (or a proven
equivalent feature map). No implementation or experiment was warranted. See
`FOUNDATIONS.md`, `PRIOR_ART.md`, and pitfall P75.

## Bai–Xue temporal-kernel forecasting screen — 2026-12-05

The official publisher preview for Bai and Xue (2025) describes a forecasting
method that derives a kernel machine from attention, builds a spectral mixed
kernel mapping from spectral and arc-cos components, and trains a nonlinear
temporal-kernel network with Bayesian learning. This is adjacent prior art
for kernel-based sequence forecasting and attention-derived kernel mappings.

The full article and its equations were not accessible in this review. The
available abstract and introduction do not establish whether the method uses
query-indexed token retrieval, whether its kernel meets the Mercer conditions
on its stated domain, or whether it has a fixed-size causal streaming state.
Therefore, neither keylessness nor mathematical equivalence to a KSKBL core
can be decided from the accessible evidence. The result is **Potential
Overlap** at the broad component level, with the exact mechanism pending
full-text access. No candidate was opened and no originality conclusion is
assigned to this source-level screen.

Source: Weimin Bai and Hui Xue, “A temporal kernel for time series
forecasting,” *Knowledge-Based Systems* 320, 113623 (2025),
https://doi.org/10.1016/j.knosys.2025.113623. Only the publisher metadata,
abstract, introduction, and methodology summary were inspected. Code,
experiments, and full-text equations were not inspected or reproduced. See
`PRIOR_ART.md` and pitfall P76.

## Spectral Mean Flows — 2026-12-05

Kim et al. (NeurIPS 2025) embed a fixed-length sequence distribution in a
tensor-product RKHS with product kernel
\(k_N(x,y)=\prod_{n=1}^{N}k(x^n,y^n)\). For an HMM, they approximate the
latent conditional transition operator by a rank-\(r\) spectral expansion,
then contract the induced sequence mean embedding as a tensor network. A
sequence-level MMD vector field is trained using conditional flow matching;
sampling integrates an ODE over the complete sequence. The paper reports
linear dependence on sequence length for its parameterization.

This is substantial adjacent prior art for sequence-product kernels,
conditional-embedding operators, spectral sequence-embedding factorization,
and kernel-based sequence generation. Its equations do not specify a causal
next-observation map, prefix-conditioned state transition, or fixed-size
streaming history state. The ODE flow-time coordinate is not sequence time.
A modeled joint law may be disintegrated into conditional laws under the
relevant regularity conditions, but that does not supply the paper with an
online fixed-size state realization. Therefore this is not equation-level
equivalence to an unspecified KSKBL causal operator, and this audit does not
prove that causalization is impossible. It does rule out novelty claims
based on the listed global sequence-kernel components or their direct
combination. No candidate was opened. The full paper and appendix were
inspected, but code and reported experiments were not reproduced. See
`SPECTRAL_MEAN_FLOW_SCREEN.md` and P85.

**Source:** Kim, Beier, Bevanda, Kim, and Hong, “Sequence Modeling with
Spectral Mean Flows,” NeurIPS 38 (2025),
https://doi.org/10.52202/085713-4422.

## Memory-bounded online kernel selection — 2026-12-05

Li and Liao (2025) study a supervised stream \((x_t,y_t)\) and a finite
family of RKHSs induced by positive-semidefinite kernels. Their online kernel
selection procedure keeps one optimistic-mirror-descent predictor per
kernel, combines expert predictions, and controls stored training examples
with adaptive sampling and buffer removal. The paper gives data-dependent
regret bounds for hinge and smooth losses, including a logarithmic buffer
regime under the smooth-loss theorem's assumptions when comparator loss is
sublinear.

This is direct prior art for memory-bounded online kernel selection, not a
causal sequence-state algorithm. Its buffer contains supervised examples
used in kernel expansions; its memory-budget unit is abstract and does not
measure recurrent-state bytes or sequence activations. Substituting a history
kernel \(\kappa(H_i,H_t)\) yields support-vector retrieval over stored
histories, a standard kernel-prediction construction rather than a new
KSKBL update. Whether a particular support representation meets the
project-specific Keyless rule depends on what history data it stores and how
the read is performed. Reuse of its buffer and expert framework is not
available as an originality claim. No KSKBL candidate or equivalence claim
was created. See `ONLINE_KERNEL_SELECTION_MEMORY_SCREEN.md` and P86.

**Source:** Li and Liao, *Journal of Computer Science and Technology* 40
(2025), 73–84, https://doi.org/10.1007/s11390-024-2896-z; arXiv:2407.00916.

## Selective SSMs, Linear CDEs, and rough-path features — 2026-12-05

Cirone et al. (NeurIPS 2024) cast a family of input-controlled linear
recurrences as Linear CDEs driven by gated transforms \(\omega^X\) and
\(\xi^X\). Their state solution expands as a linear combination of ordered
signature terms of the gated path and integrated signature terms. Theorem
4.2 gives target-wise random-matrix approximation by a trainable linear
readout, under Theorem 4.1's compact-domain and gate assumptions; Theorem 4.3
characterizes a narrower diagonal closure, and Proposition 4.5 recovers the
specified target class by chaining diagonal CDEs.

For fixed parameters \(\theta\), the explicit state feature
\(\varphi_\theta(X,t)=Z_t^X\) induces the PSD kernel
\(K_\theta((X,t),(X',t'))=\langle Z_t^X,Z_{t'}^{X'}\rangle\), by the
finite-feature Gram-norm identity. This kernel interpretation is an
independent inference; the paper presents Linear CDEs, selective SSMs,
reservoirs, and rough-path expressivity rather than a new explicit kernel
evaluation algorithm. Under KSKBL's current feature-map gate, this directly
occupies the broad category of keyless causal recurrent features with a
kernel-equivalent linear readout. It does not establish complete-model
equivalence to an unspecified KSKBL design. Novelty cannot rest on the
generic CDE recurrence, gated signature interactions, random fixed reservoir
features, or their feature-kernel pullback. See
`SELECTIVE_SSM_ROUGH_PATH_SCREEN.md`; results were not reproduced.

**Source:** NeurIPS 37 (2024),
https://doi.org/10.52202/079017-4041; official proceedings full text.

## Kernel occupation readout for oscillatory RNNs — 2026-12-05

Inui et al. (JSAI 2026) define the empirical occupation measure of a hidden
trajectory as \(\rho_T=T^{-1}\sum_t\delta_{h_t}\), then apply a kernel mean
embedding \(\mu_T=T^{-1}\sum_t\phi(h_t)\) and a learned linear classifier.
For a Gaussian state kernel, they approximate \(\phi\) with fixed random
Fourier features and train the recurrent model and classifier end to end.
The induced sequence kernel between two trajectories is
\(K_{\mathrm{occ}}(h,h')=(TS)^{-1}\sum_{t=1}^{T}\sum_{s=1}^{S}k(h_t,h'_s)\).

This is direct prior art for kernelized recurrent-trajectory readouts. The
kernel domain is a hidden state, and its mean embedding summarizes a complete
trajectory for classification; the paper does not introduce a causal
next-token state transition. For every permutation of the hidden-state list,
\(\rho_T\) and \(\mu_T\) are unchanged. Thus this readout loses temporal
ordering among the hidden states, although the RNN's state trajectory can
encode order in the state values. A prefix-wise RFF sum is an exact
finite-feature online realization of the same empirical mean, not a new
mechanism. It is not complete-model equivalence to a KSKBL architecture or
to K10's itemwise pooling. The official four-page paper was inspected; its
reported experiments were not reproduced. See
`KERNEL_OCCUPATION_READOUT_SCREEN.md`.

**Source:** Proceedings of the 40th Annual Conference of the Japanese Society
for Artificial Intelligence (2026), DOI
https://doi.org/10.11517/pjsai.JSAI2026.0_4M4GS2e03; official J-STAGE paper.

## K-prop temporal filters and RKHS kernel terminology — 2026-12-05

Liu et al.'s K-prop (arXiv:2611.12530; accepted at NeurIPS 2026) studies
online gradient propagation in feed-forward leaky networks. It calls the
causal exponential low-pass impulse response
`g_tau(t) = Theta(t) exp(-t/tau) / tau` a temporal kernel and decomposes
nested filters into single-filter components with scalar gains. This is a
temporal-filter and gradient-credit-assignment mechanism.

Under the interpretation `k(t, s) = g_tau(t - s)`, the two-point Gram
candidate has `k(0, 1) = 0` and `k(1, 0) = exp(-1/tau) / tau > 0`; therefore
it is asymmetric and not a Mercer kernel. A distinct filter-derived
autocorrelation could be positive definite, but K-prop does not define that
as its operative kernel. The paper does not specify a kernel-based causal
sequence state or next-token readout. Classify it as adjacent component-level
prior art for filter decomposition and online gradient propagation, not
complete-model equivalence to KSKBL. This audit is a terminology and scope
check, not an originality finding. See
`TEMPORAL_FILTER_KERNEL_SCREEN.md`.

## kVNN learned-center polynomial Volterra atoms — 2026-12-05

Yun, Krim, and Bao (arXiv:2604.15141; listed at NeurIPS 2026 as kVNN)
define homogeneous polynomial kernels `K_r(x, x') = (x^T x')^r` and use
finite expansions
`F(x) = sum_{r=1}^p sum_{i=1}^{M_r} gamma_{r,i} K_r(x, w_{r,i})`
with learned centers. Distinct order branches instantiate truncated
Volterra filters. The paper proves PSD for nonnegative weighted sums of
order kernels and gives a finite-atomic representation of truncated
Volterra polynomials.

This is direct component-level prior art for learned-center polynomial
kernel atoms, order-separated higher-order filtering, and their compact
parameterization. Replacing local input `x` with a recurrent state `h_t`
does not by itself change that operator. The learned centers are not
token-addressed historical keys, but Keyless compatibility is not a
novelty claim. The complete kVNN model is presented as image/video
convolutional layers; the source does not define a causal prefix-state
update or a sequence kernel over histories. Therefore this screen does not
establish complete-model equivalence to KSKBL. No candidate was opened and
no originality conclusion was made. See `KVNN_PRIOR_ART_SCREEN.md`.

Bloch et al.'s EWS (2026) is direct mechanism-family prior art for causal,
keyless, learnable memory-weighted path signatures, truncated ordered tensor
states, causal clocks, and associative scans. Its finite feature map induces a
PSD path kernel, although the paper presents a feature layer and readout
rather than pairwise dual kernel regression. Hager et al.'s Volterra
signature (2026) provides general kernel-weighted iterated path features,
their induced path kernel, and a tensor-state representation for
finite-mode temporal kernels. The EWS and Volterra signature coincide at
depth one for exponential kernels but differ above level one: terminal-time
weighting versus next-vertex-gap weighting. These findings constrain the
mechanism family; neither is asserted equivalent to an unspecified full
KSKBL architecture. See `EWS_PRIOR_ART_SCREEN.md` and
`VOLTERRA_SIGNATURE_PRIOR_ART_SCREEN.md`.

## Kernel state-space sequence-model screen — 2026-12-05

The KSS model in Siyahjani et al. (2014) and Motiian et al. (2017) is a
direct family-level predecessor for the project-specific combination of
causal sequence state and an operative kernel. Its defining equations are
\(x_{t+1}=Ax_t+v_t\) and \(\phi(y_t)=Cx_t+w_t\), where
\(\phi\) is the feature map of a Mercer observation kernel and \(C\) maps
a finite-dimensional state into the RKHS. The 2017 source estimates \(C\)
through kernel PCA, estimates/updates \(A\), derives kernel parity-space
residuals for online detection, and uses a Binet–Cauchy construction to
compare KSS trajectory models. Under its stability condition, a weighted
infinite sum is computed through a Sylvester equation.

This is not simply a Transformer with its Key projection removed: it has no
token-addressed key/value retrieval and instead uses a latent linear state
with RKHS observations. Under the repository's operational definition it
passes the Keyless sequence-history criterion. It therefore rules out broad
priority language such as “first keyless kernel-based causal sequence model.”
The standard observation kernel and KSS model-comparison kernel are distinct
objects and must not be conflated. A proposal with the same state-space/RKHS
observation equations is exactly the same model subfamily under matching
assumptions, but the published human-interaction system as a whole is not
equivalent to an unspecified KSKBL learner. No new candidate was opened.
See `KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md`.

## Weighted-automata sequence-kernel screen — 2026-12-05

Bellaouar et al. (2017, 2021) report representing string subsequence
features with weighted automata and computing pairwise sequence-kernel
values through an intersection automaton. The journal article formalizes and
generalizes the earlier conference framework. This is prior art for
automata-based sequence-kernel evaluation. Only the ACM and Elsevier
publisher records and abstracts were available; a public pre-proof preview
was corrupted by placeholder text. The kernel's precise
positive-definiteness conditions, feature weights, state growth, and
complexity could not be checked equation by equation. The abstracts do not
specify a fixed-width causal recurrence, next-observation objective, or
streaming state interface. This is a scoped mechanism-family finding, not
complete-model equivalence to KSKBL. No candidate was opened.
See `WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md`.

## Finite-rank prefix-feature closure

The criterion in `KERNEL_FEATURE_CLOSURE_CONSTRAINT.md` characterizes when a
finite-dimensional PSD prefix feature admits an exact affine append update.
The lifted transitions are linear representations of strings and overlap
structurally with weighted automata and Hankel realization. This does not
show complete-model equivalence to the weighted-automata sequence-kernel
papers or to any unspecified KSKBL learner. It is not a candidate and carries
no originality status. A PSD feature kernel and closed recurrence still need
an order-sensitive task argument, a learning objective, and comparison with
recurrent kernel models. The count-feature example `k(p,q)=n(p)^T n(q)`
collapses permutations and cannot distinguish `AB` from `BA` at readout.

## Kernel feature-space dynamics

Ralaivola and d'Alché-Buc's KDM already defines causal time-series dynamics
in an RKHS observation feature space, estimates an affine transition, and
learns a preimage predictor. This is direct mechanism-family overlap for
kernel-driven recurrent state proposals, not a complete-model equivalence to
an unspecified KSKBL model. Its input is a vector or fixed-delay embedding;
its finite feature basis comes from the observed training trajectory, and its
output uses a separately learned SVR preimage. A KSKBL distinction must
specify and test its prefix domain, width scaling, transition, decoder, and
learning rule. No candidate was opened. See
`KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md`.

## Kernel Kalman filter (GRETSI 2003): 2026-12-05

Ralaivola and d'Alché-Buc map latent states and observations through a
Mercer feature map, then apply Kalman state/covariance prediction and an
observation-innovation correction in feature space. For a finite feature
span, the paper expresses operators using kernel evaluations and uses
Woodbury identities to avoid direct infinite-dimensional matrix operations.
This is direct prior art for the generic kernel-state filtering component
screened as K11. The 2019 Kernel Kalman Rule is a later related development,
not the earliest source in this screened family.

The source's objective is latent-state filtering, smoothing, and parameter
identification under a Gaussian state-space model. That is a component-level
overlap, not complete-model equivalence to an end-to-end neural token
predictor. Its finite landmark basis is not automatically token-indexed
history retrieval; its Keyless classification depends on the concrete basis
and deployment use. No KSKBL candidate or implementation was added. See
`KERNEL_KALMAN_FILTER_2003_SCREEN.md` and `candidates/K11/DERIVATION.md`.

## Kernel analog forecasting for non-Markovian time series: 2026-12-05

Gilani, Giannakis, and Harlim (Physica D, 2021) formulate future-observable
prediction as conditional-expectation regression from delay-embedded
covariates. They use Nyström projection or a Markov-kernel smoothing
estimator, and connect the regression map with delay-embedding theory and
projected Mori–Zwanzig dynamics. This establishes kernel-based forecasting
for partially observed, non-Markovian time series. Its history is a fixed
delay window and its fitted representation is sample/eigenfunction based;
the paper does not define a learned recurrent prefix-state update or a
general variable-length sequence kernel. Sample-based kernel similarity is
not Transformer self-attention, but Keyless classification depends on the
representation and storage contract. This is prior-art family overlap, not
complete-model equivalence to KSKBL. No candidate or experiment was added.
See `KERNEL_ANALOG_FORECAST_PRIOR_ART_SCREEN.md`.

## Streaming kernel analog forecasting: 2026-12-05

Giannakis et al. (SIAM Journal on Mathematics of Data Science, 2023) replace
sample-indexed kernel regression at inference with a finite random Fourier
feature model. They accumulate feature covariance and covariate/response
cross-covariance statistics, use randomized Nyström/streaming PCA to form a
low-rank predictor, and evaluate it as \(W\varphi(y)\). For fixed feature
and truncation dimensions, forecast cost and model storage are independent
of the number of training samples. The manuscript's prototype uses two data
passes while the equations are algebraically equivalent to a one-pass
streaming method.

This is strong prior art for kernelized streaming dynamical forecasting
without inference-time training-sample lookup. Its kernel acts on current
covariate/state vectors; it does not define a learned recurrent transition
over arbitrary token prefixes or a general variable-length sequence kernel.
This narrows broad resource and keyless-forecast claims but does not establish
complete-model equivalence to KSKBL. No candidate or experiment was added.
See `STREAMING_KERNEL_ANALOG_FORECAST_SCREEN.md`.

## Low-rank recurrent-state compression

Wan, Zheng, and Chen's SPARE (arXiv:2611.07552v3, 2026) estimates a fixed
low-rank subspace from recurrent-state calibration data and carries compact
state coefficients through recurrent reads and writes. Its Mamba-2
instantiation meets the operational no-token-address-lookup condition; its
Gated DeltaNet instantiation uses projected keys and queries. This is
component-level prior art for low-rank fixed-state storage and computation,
not for a kernel on sequences or a kernel-based learning objective. The
paper gives a conditional exactness result when the initial state and all
write directions lie in the retained subspace; otherwise it is a lossy
compression scheme. Do not infer a Mercer-kernel contribution from an
orthogonal projection or call it a full KSKBL equivalent. See
`SPARE_PRIOR_ART_SCREEN.md`.

## Rank, subspace, and runtime compression of recurrent states

The combined screen in RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md adds
ten relevant works: Nazari and Rusch's linear-attention rank analysis and
key/query pruning; Sun et al.'s empirical state-rank dynamics and
post-training pruning; GHOST's state-activity/readout coordinate scores;
BASS/SPAR's full write/read subspace reduction and layer-wise rank allocation;
Gwak et al.'s LAST layer-adaptive \(\mathcal{H}_\infty\)-based pruning;
SinkState's adaptive online low-rank serving representation; Ezoe and Sato's
balanced truncation for S4/DSS; Sakamoto and Sato's finite-time H2 reduction
for deep diagonal SSMs; Schwerdtner et al.'s train-time Hankel singular-value
regularization; and Sakamoto and Sato's layer-weighted,
finite-horizon output-error bound for deep-SSM model-order reduction. These
results rule out broad novelty claims for low-rank recurrent state, state
rank diagnostics, coordinate pruning, balanced state subspaces, per-layer
rank allocation, online SVD state compression, neural SSM balanced
truncation, finite-time H2 reduction for deep diagonal SSMs, training-time
Hankel-spectrum regularization, and layer-coupled output-error-based
state-order allocation in the paper's LQO setting.

The papers do not constitute complete-model equivalence to an unspecified
KSKBL learner. Their screened contribution is state analysis, compression,
or serving of existing recurrent architectures. None defines the required
learned positive-definite kernel on causal sequence histories. In particular,
projection, Gramians, and SVD are not themselves a sequence kernel. Mamba-2
branches satisfy only the repository's operational no-token-address
condition; this scope does not imply that selective state-space recurrence
is structurally unrelated to linear attention. The Hankel operator in SSM
control theory maps input sequences to output sequences; its singular values
do not constitute a positive-definite similarity kernel on histories. The
Sakamoto–Sato bound is not a minimax prediction-risk result; its theorem
assumptions and proof require separate review before reuse. No candidate is
admitted.

## K14 — predictive-law quotient kernel

K14 defines a future-path kernel from all finite cylinder-prefix indicators,
embeds each conditional future law as its cylinder-probability vector in a
weighted Hilbert direct sum, and applies a Gaussian kernel to the resulting
embeddings. The cylinder mixture is positive definite, the embedding
separates future laws on a finite alphabet, and the Gaussian transform is
positive definite. These claims follow from the displayed feature map and
the standard Hilbert-space Gaussian-kernel result; they establish validity
of this kernel construction, not originality.

The state semantics are predictive equivalence, already represented by
kernel ε-machines. HSE-PSRs likewise represent conditional embeddings of
future tests and update them after observations. K14's conditioning-and-shift
equation is a direct update of the same conditional future law. The reviewed
papers' complete estimation procedures are not asserted to be algebraically
identical to K14, and K14's particular cylinder-prefix kernel is not claimed
to equal their empirical kernels. The finding is substantive mechanism-family
overlap, not full-model equivalence. Applying a Gaussian radial transform
does not add a new transition or learning rule.

There is also exact component-level overlap in the base kernel: Hamzi and
Hutter (2026, Eq. 16) give the shared-prefix indicator feature sum with
weights \(2^{-|u|}\). K14 drops the empty-prefix term and extends the same
convergent formula to infinite paths. This is an exact kernel-component
relation, while their complete framework is not equivalent to K14.

The squared distance between the two conditional embeddings is the standard
MMD squared under the cylinder kernel, by the RKHS mean-embedding identity.
Thus the outer Gaussian is a radial kernel on a standard distribution
discrepancy. Gretton et al. (2012) give this identity and its expectation
expansion. This adds no distinct predictive-state update or fitting rule.

There is a separate exact-memory obstruction: the all-cylinder feature is
infinite, while truncation at horizon m fails exact recursive closure for
unrestricted processes. Uniform even- and odd-parity laws on m+1 bits agree
on every proper marginal but induce different remaining m-bit laws after
conditioning on the first bit. No restricted process family, finite-state
approximation theorem, or measurable task advantage was established.

For a sharper but narrowly scoped resource statement, let \(q\geq2\) and
consider a state encoder for every length-\(m\) future law over the q-symbol
alphabet. These laws form \(\Delta_{q^m-1}\). If the encoder is continuous
and must exactly recover the law (or induce a characteristic kernel over all
such laws), it must be injective. Restricting to the simplex interior and
applying invariance of domain gives \(H\geq q^m-1\) real state coordinates.
The bound is not for a fixed process family, approximate prediction, or
recursive closure. It is a standard topological corollary, closely related
to the argument in `FIXED_STATE_CHARACTERISTICNESS.md` and Alvarez (2026,
Lemma 11), not a KSKBL result. K14's \(\sum_{n=1}^m q^n\) feature coordinates
include dependent shorter-prefix marginals; the finite-horizon feature has
affine dimension \(q^m-1\).

The finite cylinder truncation also has a direct uniform kernel-value bound.
For probability vectors \(p_P^{(n)},p_Q^{(n)}\),
\(\|p_P^{(n)}-p_Q^{(n)}\|_2^2\leq2\). Summing the omitted weights gives
\(0\leq d^2-d_m^2\leq2^{1-m}\), and the outer Gaussian therefore satisfies
\(0\leq K_{\gamma,m}-K_\gamma\leq\gamma2^{1-m}\). This bounds scalar
kernel approximation only. It gives no prediction-risk, statistical, or
recursive-closure guarantee, and the number of raw feature coordinates
still grows as \(\sum_{n=1}^m q^n\). This is an elementary tail estimate,
not an independent learning mechanism.

**Disposition:** Rejected before implementation. No code, tests, benchmark,
or experiment was added. Human review remains pending. See
`candidates/K14/DERIVATION.md`, `KERNEL_CAUSAL_STATE_SCREEN.md`, and P105 in
`PITFALLS.md`.

## HiPPO Functional Memory: kernelized coordinate-readable history state

Guo and Feng (2026) define kernel-smoothed shifted-Legendre features over
time coordinates, write projected values into \(M\)-dimensional
coefficients, apply a regularized feature Gram solve, and read the resulting
function at requested coordinates. The source identifies the Gram matrix as
\(\mathsf H^\ast\mathsf H\succeq0\), so its finite-rank geometry has a
specific RKHS interpretation. A state inner product would also induce a
positive-semidefinite kernel on encoded histories by the standard feature-map
argument; that observation is generic and is not a KSKBL contribution.

The source's pointwise theorem bounds read error by a sum of (1) a
kernel-subspace coverage term and (2) the learned-memory coefficient error
amplified by the regularized read norm. Its assumptions concern a target
function in the specified RKHS and do not establish next-token risk or a
streaming guarantee. The theorem and its scope are transcribed in
research/HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md.

For fixed parameters, the retained matrix \(B_H\) induces the history kernel
\[
k_{\mathrm{state}}(H,H')=
\langle\operatorname{vec}(B_H),\operatorname{vec}(B_{H'})\rangle.
\]
Its Gram matrices are positive semidefinite by the usual squared-norm
argument. This is an audit-derived consequence of the finite-state feature
map, not a separate learning objective claimed by Guo and Feng. Because the
base time kernel changes the retained state, it changes this induced history
kernel and is load-bearing in the functional-memory operator.

The complete encoder first performs masked query-key self-attention. The
functional-memory component uses time-coordinate features rather than
content-addressed retrieval of individual past tokens, but its complete
encoder therefore does not meet KSKBL's operational Keyless criterion.
This is component-level prior art for kernelized finite-rank functional
memory, not equation-level equivalence to an unspecified causal KSKBL
learner.

In isolation, the functional-memory write/read operator is compatible with
the operational Keyless criterion: it reads a function at a time coordinate
and does not compare a content query against token-indexed stored addresses.
It is also genuinely kernel-dependent because the
positive-semidefinite time kernel changes the write and read feature
geometry. This makes the component a close
mechanism-level precedent even though the full encoder and the operator's
offline support formulation differ from a KSKBL causal append learner.

OHSVGP (Chen et al., NeurIPS 2025) supplies adjacent equation-level prior
art for streaming this family of kernelized projections. Define
\(q_n^{(t)}=([K_{fu}^{(t)}]_{n,:})^\top\); in dimensionally consistent
column-vector notation, the cross-covariance evolves as
\[
\frac{d}{dt}q_n^{(t)}=A(t)q_n^{(t)}+B(t)k(x_n,t).
\]
The paper prints the cross-covariance equation and its discretization with
an indexed row and left multiplication, which is ambiguous under standard
row-vector dimensions; this audit states the dimensionally consistent
column-vector interpretation. The paper also derives a Lyapunov-form
evolution for inducing covariance \(K_{uu}^{(t)}\), with recurrent RFF
integrals in its practical route. Appendix B.2.2 reports the direct
covariance ODE as empirically less stable than RFF and attributes this to
the Lyapunov operator's eigenvalue sums and resulting stiffness; these
results were not reproduced here.

Although OHSVGP does not use the term “Keyless,” its temporal online setting
meets the repository's broad operational Keyless, Sequence,
Kernel-Based, and Learning predicates by equation-level inference: no
token-indexed query retrieval, time-ordered HiPPO updates, kernel-dependent
GP state and prediction, and variational posterior learning. This does not
make it a deterministic neural architecture or establish complete-model
equivalence to an unspecified KSKBL model. It does occupy the broad
keyless sequence-kernel-learning category, so a neural model-class
distinction alone cannot support a broad first-of-category claim.
The GP covariance acts on process inputs (time coordinates in the scalar
time-series case), while history enters through the evolving inducing
functionals; OHSVGP does not explicitly define a Mercer kernel between
complete sequence histories. This scopes the overlap without erasing its
kernel-dependent causal state computation. An explicit pairwise kernel over
observed complete histories is not required for the broad prior-art label
when a method instead uses explicit causal kernel functionals; the stricter
candidate-admission and model-equivalence questions remain separate.

The online learning mechanism is explicit in Eq. 3: the new-batch expected
log likelihood is combined with KL terms for the current inducing posterior
and for \(\widetilde q_{t_2}(u_{t_1})=
\int p_{t_2}(u_{t_1}\mid u_{t_2})q_{t_2}(u_{t_2})du_{t_2}\), the current
posterior transported into the previous inducing coordinates. For one
output with \(M\) inducing variables, a full Gaussian covariance and kernel
covariance each require \(O(M^2)\) retained storage. This is bounded in
history length when \(M\) is fixed, but it is not an \(O(M)\) state.

There is also a source-equation caveat. Under a joint Gaussian with covariance
blocks \(K_{ij}\), standard conditioning requires
\(\widetilde m=K_{12}K_{22}^{-1}m_2\) and
\(\widetilde S=K_{11}-K_{12}K_{22}^{-1}K_{21}
+K_{12}K_{22}^{-1}S_2K_{22}^{-1}K_{21}\). Appendix E, Algorithm 2, in
the inspected arXiv v4 source appears to omit inverse factors in its printed
mean and covariance transport formulas. The objective's main-text
definition still specifies the transported distribution. Without inspecting
the released implementation, the audit treats this as an apparent
pseudocode inconsistency, not as proof that the entire OHSVGP method is
invalid. See `HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md` and P112.

There is a streaming complication in the published parameterization:
\(a_P(t)=(t-t_{\min})/s_P\) depends on the observed support. When a new
observation changes \(s_P\), previous coordinates and their kernel-smoothed
features change, so a simple additive feature update is not exact. The paper
specifies an encode-then-query operator over a supplied support and does not
give an append recurrence for this normalization. This is not a general
impossibility result; other coordinate systems or state representations may
avoid the complication. See
`HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`.

## Kernel Ridge Attention: equation-level screen — 2026-12-05

The primary KRA text defines a finite Fourier feature kernel and an OU time
kernel. Their product prefix Gram is positive semidefinite by the Schur
product theorem. The recurrent state \((\Theta_t,P_t)\) applies OU
prediction, a rank-one recursive-ridge write, and a query read. Proposition 2
states the exact dual identity
\[
o_t^\top=d_t^\top(C_{1:t,1:t}+\lambda I)^{-1}V_{1:t},
\]
where \(C_{ij}=a_i^\top a_j e^{-|u_i-u_j|}\) and
\(d_{t,i}=b_t^\top a_i e^{-(u_t-u_i)}\). The paper's recurrent primal
state does not retain an explicit token-key table. The dual identity shows
that the represented output remains query-addressed kernel regression over
historical values, so KRA fails the repository's full function-level
Keyless condition while passing the narrower explicit-storage check. This
does not assert that KRA materializes the dual Gram during inference.

The covariance block map is a Riccati map and the coefficient update is
affine. KRA cites Särkkä and García-Fernández's associative Bayesian
filtering/smoothing operators for the former composition; affine-map
composition and prefix scans are also generic established tools. KRA's
model-specific block statistics and explicit joint adjoints are recorded as
method-specific, not as evidence that generic scanability is a new sequence
mechanism. This is a prior-art classification, not complete-model
equivalence to an unspecified KSKBL core. No code or source implementation
was copied, and no reported result was reproduced. See
`KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`.

## K15 circular Fourier-filter screening: 2026-12-05

K15's moments follow from rotating a circular posterior and multiplying it
by a trigonometric likelihood. Pfaff, Kurz, and Hanebeck (Fusion 2015)
already study finite Fourier representations in recursive circular filtering
and use square-root-density coefficients to preserve positivity. Their
representation is not equation-level identical to K15's moments. K15's
positive kernel weights can be removed by an invertible change of coordinates,
and a stated pair of priors proves finite-moment nonclosure for its chosen
task. These findings support rejection as a KSKBL core without claiming that
all circular filters are equivalent. See `candidates/K15/DERIVATION.md`.
For any specified finite-moment update, the kernel-weighted and raw-moment
state maps are conjugate by the invertible diagonal feature scaling. This is
a coordinate-equivalence proof; it does not imply that an exact update exists
for the unrestricted prior family or that weighted kernel distances coincide.
The standalone NumPy witness `research/diagnostics/circular_moment_witness.py`
checks the retained-moment collision and update for orders 2–8; it is a
numerical diagnostic of this counterexample, not an implementation of a
filter or evidence of learning ability.
For one fixed uniform initial law with \(\omega=0\), the restricted reachable
process has an exact count-statistic predictor. The count state is an ordinary
Bayesian sufficient statistic with growing bit width and no kernel learning
rule; it shows why the unrestricted-prior counterexample must not be
generalized to every process family. See `candidates/K15/DERIVATION.md`.
The same diagnostic checks 511 short histories from this fixed uniform-prior
process and reports a maximum count-filter discrepancy of 3.55e-15; this is
a finite arithmetic check, not a new statistical result.

## Finite-feature Bayesian likelihood closure constraint

For all prior measures on a compact metrizable latent domain, an exact update
of a finite vector of linear expectations under repeated multiplication by a
positive continuous likelihood with infinite image would require a finite-
dimensional invariant subspace of the likelihood multiplication operator
containing the constant function. This applies to a linear update of
unnormalized moments and, by a separate fiber-perturbation argument, to any
deterministic update of normalized moments. The powers \(1,L,L^2,\ldots\)
are linearly independent because \(L(X)\) is infinite. The proof
and all assumptions are recorded in
`FINITE_FEATURE_BAYES_CLOSURE.md`.

For finite-image likelihoods, the level-set masses form an exact finite
normalized state. This is the boundary control for the infinite-image
obstruction, not a KSKBL candidate.

This is a scoped elementary obstruction, not an original algorithm or a
global finite-filter impossibility result. Sawitzki (1981) gives an earlier
finite-dimensional discrete-time filtering characterization in terms of
exponential families under regularity conditions; its publisher abstract
was reviewed, but the article full text was unavailable. Ferrante and
Runggaldier (1990) give related necessary conditions; only the publisher
abstract was available. Exact theorem equivalence for either source remains
unresolved. Hazewinkel et al. (1983) analyze a specific
stochastic model, while Brigo (1997/2000) gives selected exact
finite-dimensional families. Runggaldier and Spizzichino (2001) explicitly
study closure of a selected finite-parameter filter family under dynamic
Bayes updates and give sufficient constructions. Their restricted-family
setting is relevant prior art, not an equation-level match to the all-priors
finite-moment obstruction. The K15 fixed-uniform-prior count predictor
remains a restricted-family exception to any broader reading. No K16 was
opened and no candidate originality status changed.

Barndorff-Nielsen and Pedersen (1968) provide adjacent finite-sample
sufficiency theory: under their assumptions, a continuous `k`-dimensional
sufficient statistic for an IID sample of size `n > k` forces an
exponential-family class (with the stated smoothness condition for general
`k`). Their statistic maps the whole fixed sample to Euclidean coordinates;
the present obstruction instead concerns exact Bayesian updates of a finite
vector of linear prior moments for every prior. The objects and quantifiers
differ, so this source is related theory rather than a matching theorem.
The full-text theorem scope was obtained from an OCR-indexed reproduction
because the publisher PDF is scanned; bibliographic fields were checked on
the publisher page. See `PRIOR_ART.md` for the source-access detail.

The fixed-likelihood moment obstruction also extends observation by
observation to a finite likelihood family: every likelihood must preserve
the same feature space. This is an elementary consequence of the existing
invariance proof, with the constant-only normalized state excluded as
uninformative. For a finite joint likelihood-profile image, profile-cell
masses give an exact quotient update, not a full posterior or arbitrary
latent readout. Ferrante and Runggaldier (1990) are close prior art for
finite-dimensional discrete-time filters; the publisher abstract covers
finite state, observation, and filter dimensions, but the full equations
were unavailable for equation-level comparison. No K16 was opened.

## Orthogonal-polynomial and moment-filter direction: 2026-12-05

No KSKBL candidate was specified or registered. At the mechanism-family
level, a finite-degree inhomogeneous polynomial-kernel mean on a
full-dimensional domain is an invertible diagonal reparameterization of
monomial moments through its degree. Recursive moment filtering already
uses moment-based quadrature and likelihood reweighting; polynomial-chaos
filters already recurse coefficients by Galerkin projection and projected
innovation updates. Hence a polynomial basis, quadrature rule, or kernel
Gram matrix alone does not identify a distinct causal learning mechanism.
The exact all-priors closure limitation is scoped in
`FINITE_FEATURE_BAYES_CLOSURE.md`; it does not exclude approximate filters or
restricted reachable families. No full-model equivalence is assessed because
there is no complete candidate computation graph. See
`MOMENT_FILTER_PRIOR_ART_SCREEN.md` for source and access details.

## Canonical predictive quotient and state-induced kernel: 2026-12-05

Grigoryeva and Ortega (2021) define continuation equivalence for causal,
time-invariant filters with input forgetting. The quotient history classes
form a canonical realization with append-induced dynamics; for an existing
state-space model, canonicalization restricts to reachable states and
quotients states indistinguishable by every future continuation. Their
state-induced kernel `K(u, v) = <H^F(u), H^F(v)>` is positive semidefinite,
and its RKHS readout is isometric to the reachable-state span. Thus minimal
predictive states and a recurrent-state pullback kernel are established
components. This is not full-model equivalence to any KSKBL candidate and does
not establish finite state or bounded streaming cost. A generic pullback
kernel/readout does not create a new state transition. See
`CANONICAL_RECURRENT_REALIZATION_SCREEN.md`.

## Stable kernel prediction and operator-learning screen: 2026-12-05

Scandella, Bin, and Parisini's finite-lag nonlinear kernel predictor uses
past input/output windows, an RKHS predictor, a shift-register simulation,
kernel viability constraints, and a norm bound to guarantee stability
properties. Van Waarde and Sepulchre learn causal input-output operators in
operator-valued RKHSs under nonexpansiveness and incremental dissipativity
conditions. These are strong prior-art overlap for generic stable kernel
sequence prediction and causal kernel operator learning. The first is not
shown equivalent to a kernel-driven compressed recurrent state update; the
second does not specify a fixed-size recurrent neural layer. No new candidate
was supplied, so no full-model equivalence classification or candidate
disposition is assigned. See STABLE_KERNEL_SEQUENCE_SCREEN.md.

## Kernel learning over fading-memory histories: 2026-12-05

Huo, Chaffey, and Sepulchre directly learn a causal memory functional from
entire past input histories in a fading-memory Hilbert space. Their
positive-definite kernel defines the history similarity, regularized RKHS
readout, and an incremental small-gain guarantee under stated conditions.
This is direct mechanism-level prior art for kernel-based sequence-history
learning and is closer to the KSKBL name and causal readout requirement than
generic kernel system identification. The published model is not a
fixed-size recurrent, support-independent streaming implementation: its
representer expansion is indexed by training histories and its domain is the
weighted entire past. A proposed finite-state recurrent kernel update could
differ in resource realization, but that difference requires a derived
update and a bounded approximation or capability result. No candidate was
registered and no complete-model equivalence is claimed. Boyd–Chua fading-
memory approximations and the state-space fading-memory results further
show that finite-window or stable-state realizations are established
approximation families. See STABLE_KERNEL_SEQUENCE_SCREEN.md.

## Recursive temporal kernel screen: 2026-12-05

Wang (arXiv:2610.34430v1, 2026) derives a paired-history kernel recurrence
\(\kappa_t=b(u_t,v_t)+a(u_t,v_t)\kappa_{t-1}\) in a specified quantum
reservoir model's large-dimension limit. The local functions \(a\) and \(b\)
are positive-semidefinite, making the scalar recurrence a valid kernel on
sequence histories. Evaluation is \(O(L)\) per pair of length-\(L\) histories
once local coefficients are available. Finite-dimensional RMS error is
reported as \(O(D^{-1})\) for fixed length, with constants that may depend on
length. This is direct prior art for input-conditioned recursive sequence
kernels and memory-retention modulation. Supplementary equations also give
an exact finite quantum-reservoir state update in at most \(D^2-1\) real
coordinates, a linear readout, and primal feature solvers. The fixed
reservoir therefore supplies support-independent prediction after fitting.
The generic explicit Haar feature width is \(3^L-1\) for the reported local
feature ranks, so it is not a bounded-width state as \(L\) grows. These are
stronger family-level overlaps than the scalar dual recurrence alone, but do
not establish equivalence to an unspecified trainable classical KSKBL core.
A future candidate using the paired-history recurrence, the finite
reservoir-state/readout mechanism, or a reparameterization must be classified
against the corresponding level of overlap. The arXiv experiments were not
reproduced. Under the project's current broad definition, the finite QRC
system is a concrete keyless sequence learner whose state Gram determines a
linear inference readout. This occupies the descriptor-level category; it
does not establish equation-level equivalence to an unspecified KSKBL core.
See STABLE_KERNEL_SEQUENCE_SCREEN.md.

## Kernel gamma filters and recursive RKHS filtering: 2026-12-05

Camps-Valls et al. (2009) define a fixed `P`-tap gamma-filter recurrence,
an SVM kernel readout over filtered histories, and sum, tensor-product, and
cross-information composite kernels over time scales. This is direct
mechanism-family overlap for finite multiscale causal state plus nonlinear
kernel sequence learning. The kernel readout uses support vectors, so its
per-token evaluation cost is distinct from and generally larger than the
fixed tap-state update. The source's experiments were not reproduced.

Tuia et al. (2011) define an RKHS gamma-filter and per-tap recursive Gram
kernels. Van Vaerenbergh et al. (2017) give the corrected Gram recurrence,
note a missing sum in Tuia et al.'s 2014 journal equation, and adaptively
combine the resulting time-scale kernels in batch and online learning. This
is equation-level prior art for those mechanism families. It does not
establish equivalence to an unspecified KSKBL neural model, a different state
recursion, or a different learning objective. The gamma-filter state update
does not retrieve token-indexed contents, but the prediction readout compares
current filtered states with stored training states or a kernel dictionary.
Under the repository's operational Keyless criterion, review this read as
query-conditioned example-addressed retrieval. The state update alone does
not establish a Keyless KSKBL core. The 2014 journal follow-up remains
abstract-level only. Its statement that dot products can be computed without
a training dataset raises a possible fixed-memory overlap, but its learned
state and readout are unspecified in the available abstract. Its detailed
differences from the accessible 2011 precursor are unresolved.
Mouattamid and Schaback (2009) recursively construct RKHS kernels for
interpolation subspaces; that recursion is not temporal. No K16 or candidate
was opened, and no complete-model equivalence or originality claim is
assigned. See `KERNEL_GAMMA_FILTER_SCREEN.md`.

## Finite-rank prefix-state and Hankel-rank boundary: 2026-12-05

For a finite alphabet, an affine append state \(z(px)=z(p)A_x+b_x\) with a
linear scalar readout \(f(p)=z(p)c+d\) homogenizes to a weighted-automaton
representation. Therefore its Hankel matrix \(H_f(p,s)=f(ps)\) factors
through at most \(H+1\) coordinates. Carlyle–Paz/Fliess characterize the
converse for finite alphabets: finite Hankel rank is equivalent to finite
weighted-automaton realizability, with rank equal to minimal exact state
dimension. A direct residual-function proof extends the algebraic
realization statement to any token set; it does not ensure continuity,
measurability, or efficient parameterization of the token-indexed matrices.
This rules out finite-rank affine closure and a post-hoc state Gram kernel as
stand-alone novelty claims. It does not establish Mercer-kernel
participation, a learning objective, or equivalence for nonlinear updates or
readouts. No candidate was opened; no originality certification is made.
Details and source-access limits are in
FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md.

## Kernelized LPV/bilinear identification: 2026-12-05

Verdult and Verhaegen (2005) use sample-indexed Gram matrices and
regularized least squares to recover an affine-scheduled LPV or bilinear
state-space model from finite data. The kernel implementation avoids forming
the large expanded regression matrices and reconstructs a state sequence up
to a similarity transform; the resulting inference model is the identified
state-space recurrence. This is prior art for kernel-assisted system
identification and affine input-conditioned state models, but it is not
complete-model equivalence to a KSKBL core whose specified positive-definite
kernel operates during inference. No candidate was opened. The source-access
scope and equation comparison are in
KERNEL_LPV_SUBSPACE_PRIOR_ART_SCREEN.md.

## Tobar et al. (2015): RKHS state-transition model

Tobar, Djurić, and Mandic represent an unknown latent transition as a finite
sum of Gaussian-kernel sections over latent-state support points. The online
method samples time-varying mixing-weight posteriors with particle filtering
and pseudo-marginal MCMC and adds a support point when a new state estimate
falls outside the current dictionary. This is direct prior art for the
kernelized causal state-transition family. Its dictionary can grow, and its
probabilistic filtering model is not complete-model equivalence to a neural
KSKBL layer. The support points are latent-state basis centers rather than
token-indexed key/value history, though the transition does evaluate the
current state against those centers. No KSKBL candidate was compared at the
full-model level; this record therefore does not assign an equivalence class
to a nonexistent candidate. See
`KERNEL_TRANSITION_STATE_SPACE_PRIOR_ART_SCREEN.md`.

## K2 log-loss conversion check: 2026-12-05

The finite-block log-loss corollary in `candidates/K2/RESOURCE_BOUND.md`
uses the identity between excess log loss and KL divergence, Pinsker's
inequality, and the already-screened metric packing argument. These are
standard mathematical components; their combination does not create a new
sequence mechanism or novelty claim. The threshold assumes a per-history
worst-case excess in nats and a shared decoder for histories in the same
state. Average-risk and autoregressive-generation claims remain unsupported.

## LRKOL-MCC equation-level family screen: 2026-12-05

Inspected Wang et al.'s institutional full text for *Kernel Adaptive Filters
With Feedback Based on Maximum Correntropy*. Equations 20–21 define a
sample-indexed Gram computation with delayed output feedback; Eqs. 36–44 give
the single-feedback MCC update and append a coordinate to the learned
coefficient vectors as each sample arrives. The paper's Table 1 reports
per-step `O(i)` updates for the LRKOL-MCC vectors and related update terms.
This is direct family-level prior art for online recurrent kernel filtering,
but its sample support grows with time and its task is not a fixed-width
neural sequence layer. It is an MCC extension, not equation-level access to
the original 2014 LRKOL paper. No KSKBL candidate was compared at the
complete-model level; no equivalence label is assigned. See `PRIOR_ART.md`
and P34.

## Recurrent RKHS transition and online gradient learning — 2026-12-05

Equation-level review of Zhu's 2013 dissertation Appendix E reconstructed the
KRS transition in a product RKHS, its support expansion W_H = Ψ_i C_i, and the
induced current-to-past-support product-kernel similarity vector. KRTRL
propagates recurrent sensitivities and appends support-indexed coefficient
coordinates. Although the numeric hidden vector has fixed width, support and
sensitivity storage grow with sample count; the dissertation reports per-step
complexity linear in that count. This is direct mechanism-family prior art for
kernel-dependent recurrent transitions and online recurrent learning. The
support lookup is not a clear pass under the project's strict Keyless criterion,
despite having no Transformer QKV projection. No complete-model equivalence or
conclusion about an unspecified KSKBL core is assigned. The source's stability
and experimental results were not reproduced. See
research/KERNEL_RTRL_PRIOR_ART_SCREEN.md and P140.

## KeRNL: temporal eligibility filter versus inference kernel — 2026-12-05

Inspected Roth et al.'s ICLR 2019 KeRNL equations and Marschall, Cho, and
Savin's JMLR 2020 equation-level analysis. KeRNL approximates the recurrent
influence tensor by a sensitivity matrix times a temporally filtered eligibility
trace; the original exponential filter is K(τ, γ) = exp(−γτ). The term is a lag
filter in the training rule, not a specified symmetric positive-definite
pairwise sequence kernel, and it leaves the RNN's inference recurrence
unchanged. The JMLR analysis classifies it as an implicit RTRL approximation
with O(n²) memory and compute for hidden width n. This is adjacent learning-rule
prior art, not complete-model equivalence to a KSKBL core. The original paper
reports that KeRNL did not perform well on Penn Treebank next-word prediction;
no results were reproduced. See KERNL_PRIOR_ART_SCREEN.md and P141.

## Orthogonal state recurrence — 2026-12-05

Karami, Pascanu, and Mirrokni's Lattice (arXiv:2504.05646v2) derives a
normalized-column memory update from online reconstruction loss. Its gradient
uses the projector $I-s_i s_i^\top/\|s_i\|^2$ for each slot, and its sequence
computation also uses a latent key code and query/retrieval read. This is
direct prior art for per-slot orthogonal residual updates and fixed-slot
compression. The same equation does not guarantee orthogonality to the joint
slot span: for another slot $s_j$, the inner product with the projected
update is generally nonzero. The paper does not specify a Mercer sequence
kernel as an inference operator, and it does not meet the repository's strict
Keyless criterion. This is mechanism-family overlap for those components,
not complete-model equivalence to an admitted KSKBL candidate; no such
candidate exists. No KSKBL candidate or originality certification is created.
See `ORTHOGONAL_STATE_RECURRENCE_PRIOR_ART_SCREEN.md` and P142.

## Dynamical kernel attention — 2026-12-05

Racioppo's DKA (arXiv:2610.24026v2) derives robust pairwise attention scores
from stationary linear SDE transport and observation uncertainty. It uses
explicit query, key, and value projections, a causal query-to-past-key score,
and a value update with a null prior slot. Its memory-window proposition gives
an exponential evicted-update bound for a stable isotropic head under bounded
values and at most one token per integer lag; this bounds a truncated KV read,
not a query-free recurrent state. The paper describes two N-by-N matrix
products for its pairwise attention. The displayed causal score is not
specified as a symmetric PSD kernel on histories. DKA is direct prior art for
dynamics-derived attention weighting and cache eviction, but is not a strict
Keyless sequence kernel or complete-model equivalent to KSKBL. No KSKBL
candidate is compared at the complete-model level. See
`DYNAMICAL_KERNEL_ATTENTION_PRIOR_ART_SCREEN.md` and P143.

## Algebraically periodic RNN cells — 2026-12-05

Yotov's AP-D/AP-Q families constrain the recurrent matrix to a similarity
class of a finite-order base P, with W^k = I. AP-Q uses orthogonal
conjugation and Givens-rotation parameters; for an orthogonal P, it
preserves orthogonality and unit spectral norm as well. This is direct prior
art for trainable finite-order fixed-state recurrent operators and their
invariant-preserving parameterization. Its matrix W, called a recurrent
“kernel” in the paper, is not a symmetric PSD function on sequence examples.
The model is keyless under the project's no-token-addressed-retrieval test,
but it does not satisfy the separate Mercer-kernel gate. No full-model
equivalence to KSKBL is asserted; no candidate is admitted. See
`ALGEBRAICALLY_PERIODIC_RNN_PRIOR_ART_SCREEN.md`.

## Constant-memory linear attention — 2026-12-05

Liu, Du, and Eriksson (2026) use a decayed or gated feature state
`S_t = gamma * S_(t-1) + phi(k_t) v_t^T` and read
`phi(q_t)^T S_t`. Unrolling yields
`sum_(j<=t) gamma^(t-j) <phi(q_t), phi(k_j)> v_j`, so the fixed-size
primal is exactly a query-to-historical-key read. This is linear-attention
prior art, not a strict Keyless KSKBL operator. The paper's feature map
applies LayerNorm after softplus. Standard centered LayerNorm can map two
positive vectors to opposite mixed-sign vectors, making their feature inner
product negative even though the induced Gram matrix remains PSD. Thus the
stated positive-coordinate and positive-normalizer implication does not
follow from the displayed map. The paper's reported experiments were not
reproduced. No KSKBL candidate was opened. See
`CONSTANT_MEMORY_LINEAR_ATTENTION_SCREEN.md` and P145.

## Hit-and-run random-feature dynamical maps — 2026-12-05

Mandal and Gottwald fit a one-step map from complete, noise-free physical
states to next states using data-informed fixed tanh features and ridge
regression; the fitted readout is exactly finite-feature kernel ridge
regression on those states. Their skip, sequentially fitted deep, and
localized variants are prior art for those components. Repeated forecasting
uses the current modeled physical state and does not introduce a separate learned
history state for arbitrary input sequences. The finite feature inner product
is a PSD state-domain kernel; this is close prior art for Markov
state-to-next-state forecasting, but it is not thereby a kernel on general
sequence histories. No complete-model equivalence or admission verdict is
asserted. The results were not reproduced. No KSKBL candidate was opened. See
`HIT_AND_RUN_RANDOM_FEATURE_MAP_PRIOR_ART_SCREEN.md` and P146.

## RNN NTK limits on ergodic data — scoped component comparison

The screen of Lam, Sirignano, and Spiliopoulos (arXiv:2308.14555v4) found a
training-limit NTK bilinear form coupled to an infinite-dimensional ODE for
an output functional. The forward computation remains a recurrent neural
network state transition. This is partial component overlap in
kernel-based training theory, not a comparison showing that any KSKBL
candidate is equivalent. The source kernel has a declared test-function
domain and a positive-semidefinite bilinear form under its stated moment
condition; the scope distinction is its training role versus a
KSKBL-defined inference-time sequence operator. No candidate is admitted or
rejected by this screen. See
`RNN_NTK_ERGODIC_DATA_PRIOR_ART_SCREEN.md` and P147.

## Tensor-power recurrence — K3/K13 transition-component comparison

Qiu et al. (AISTATS 2021, Eq. 3) define degree-\(p\) polynomial state
updates of the current input and prior hidden state. For \(p=2\), their
parameterization contains any quadratic coordinate update after constant
augmentation. K3's antisymmetric pair-state recurrence and K13's
order-two-signature recurrence each have degree at most two in the current
input and previous state, so they are restricted transition maps in this
family; attaching the same linear readout yields function-class containment
for the sequence-to-output map. This is not identity of the training
algorithms or kernel interpretations. Qiu et al. do not define the K3/K13
positive-definite feature kernels or analyze their induced kernel-learning
views. Their Theorem 3 proves an unbounded Jacobian under a stated
nonzero state-only block on the full, unbounded domain; bounded-domain
stability is not settled by that statement. K3/K13 remain rejected under
their existing signature-kernel findings. See
`TENSOR_POWER_RNN_PRIOR_ART_SCREEN.md` and P148.

## Fixed-state recall-capacity proof audit — 2026-12-05

Zhou's *The Impossibility Triangle of Long-Context Modeling* is relevant
information-theoretic prior art for arbitrary associative recall, but the
official arXiv record marks v2 as withdrawn. Its v1 proof omits conditioning
on the query key in a data-processing step and uses a coarse information
lower bound whose denominator can be nonpositive within the stated accuracy
range. The official withdrawal note acknowledges both issues. Conditioning
on all value-independent task randomness and applying exact conditional
Fano yields a valid finite-state bound for the specified independent-value
recall task. This is standard information theory, not a new KSKBL result.

The paper does not define a KSKBL kernel operator or a sequence-learning
algorithm. The scoped capacity constraint does not rule out learning or
prediction on structured sources. No candidate status changes. See
`LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md` and P149.

## FRACTAL fractional-measure SSM — equation-level comparison and proof audit

The official arXiv v1 defines a normalized endpoint-singular measure
\(d\mu^{(t)}(x)=(1-\alpha)t^{\alpha-1}(t-x)^{-\alpha}dx\), projects history
onto Jacobi polynomials, derives an LTV HiPPO-style state, then relaxes it to
an LTI SSM and diagonal mode bank. It is direct prior art for fractional
power-law memory and recurrent projection-state construction. In the
unaugmented scalar LTI setting, every diagonal mode has real decay
\(\exp(-\Delta(n+1))\); its fixed-coefficient impulse response is therefore
within the general finite positive-real-pole, fixed-readout filter form
allowed by K9 when rates and readouts match. This is a restricted linear
filter intersection, not equivalence of the LTV projection, multi-channel
FRACTAL layer, optional complex-augmented modes, or full models.

The state update uses no current-query comparison against token-indexed
historical keys, so it is operationally Keyless under the repository rule.
The paper does not define a positive-definite kernel on prefix histories as
its learning mechanism. The temporal measure is not itself a Mercer sequence
kernel. Its finite projection coefficients can be interpreted as a feature
map on continuous histories and induce a finite-rank PSD Gram function, but a
post-hoc state-feature Gram interpretation is insufficient under
`research/FOUNDATIONS.md`. Since the paper does not formulate that kernel or
show the project's operative-kernel learning conditions, this screen leaves
formal Kernel-Based eligibility unresolved rather than inferring a pass or a
failure from terminology alone.

The arXiv v1 matrix derivation is internally unresolved as printed. Main-text
Eq. (8) uses \(\mathcal L_0=P_n+(1+\eta)P_n'\); Appendix F Eq. (47) adds
\(\alpha(1+\eta)(1-\eta)^{-1}P_n\), but Eq. (9) points to Eq. (8). If the
Appendix F operator is intended, Eq. (48)'s ordinary weighted inner product
contains an endpoint term proportional to
\((1-\eta)^{-1-\alpha}P_n(1)P_k(1)\), which diverges for \(\alpha>0\).
The paper notes a diagonal singularity but does not define a regularized
pairing for all entries. Its proof that the rational operator preserves
polynomial degree, hence yields a lower-triangular matrix, does not follow
from the displayed operator. The main-text ZOH formula also uses the opposite
sign for \(\bar B\) from Appendix H Eq. (59) and the direct ODE integral.
These observations are scoped to arXiv v1;
they do not disprove every possible regularized fractional projection or
reduce the work's prior-art relevance. No equations were copied into code and
no result was reproduced. See `FRACTAL_PRIOR_ART_AUDIT.md`, K9's audit, and
P152. No candidate status changed.

## K16 kernel-smoothed renewal-age hazard — 2026-12-05

K16 starts from a restricted binary renewal-process task. For an
interarrival \(Q\in\{1,2,\ldots\}\), its next-event probability at age
\(a\) is the discrete hazard
\(h(a+1)=\Pr(Q=a+1\mid Q\ge a+1)\), with scalar update
\(a_{t+1}=(1-z_t)(a_t+1)\). These definitions are standard renewal-process
quantities. Under the stated iid-interarrival assumption, the sequence
Bernoulli negative log likelihood is the usual discrete hazard likelihood.

The proposed age-smoothing estimate
\[
 \widehat h(a+1)=\frac{\sum_i K(a,a_i)z_i}{\sum_i K(a,a_i)}
\]
is a kernel-weighted empirical conditional event rate. Gámiz and Lindqvist
already use kernel smoothing in nonparametric trend-renewal estimation;
Chen's JMLR 2024 Eq. (2.2) gives the kernel-weighted event-risk ratio for a
discretized survival hazard. The age-feature estimator is in that established
estimator family. This is component/estimator overlap, not a claim that the
full models are equivalent or that the exact age-domain specialization is
printed verbatim in either paper.

The Mercer kernel acts in the hazard prediction readout, so this restricted
model does satisfy the project's operative-kernel predicate; it should not
be rejected solely because its scalar age transition is deterministic. It
also does not retrieve token-addressed history: its support records are
training-derived age examples, though retaining them adds deployed model
storage and per-step work. The sequence class remains binary renewal data,
and the kernel-hazard estimator has direct prior art. No distinct KSKBL
contribution was established. Decision: **Rejected** as a novel core before
implementation. The primary texts for Türkmen et al. and Chen were
inspected; the Gámiz–Lindqvist publisher record was available as an abstract
and bibliographic page only. No third-party code, data, or reported
experiments were copied or reproduced. A separate standard-library
diagnostic checks the hazard likelihood identity and age reset; it does not
implement or train a model. See `candidates/K16/DERIVATION.md` and
`research/diagnostics/renewal_hazard_identity.py`.

## K16 recursive and streaming hazard follow-up — 2026-12-05

Douma, Mokkadem, and Pelletier (2018) establish recursive kernel hazard
estimation for right-censored IID samples; only the publisher abstract and
indexed introduction were accessible, so their exact estimator was not
compared equation by equation. Aurouet and Patilea (2025/2026) develop
recursive kernel smoothing for conditional hazard estimation. Musta and
Patilea (2026 preprint) develop one-pass, time-uniform inference using
recursive kernel and other learners. These are prior-art constraints on
generic recursive or streaming hazard claims, not complete-model equivalents
to a token-level causal neural architecture. In the latter work, one-pass
estimators can retain a growing number of averages; online processing alone
does not establish fixed-size recurrent state. K16 remains Rejected. No new
candidate, code, test, or learning experiment was made. See
`K16_STREAMING_HAZARD_PRIOR_ART_SCREEN.md`.

## Scoped Gaussian age-kernel feature-rank result — 2026-12-05

For distinct ages `a_1,…,a_m` and gamma > 0, the Gram matrix for
`k(a,b)=exp(-gamma(a-b)^2)` is strictly positive definite. The quadratic
form has a positive Gaussian-weighted Fourier integral of
`|sum_j c_j exp(i omega a_j)|^2`; if this integral is zero, the
exponential polynomial vanishes identically, and its first `m`
derivatives yield a nonsingular Vandermonde system, forcing `c=0`.
Consequently, the kernel has no exact finite-dimensional dot-product feature
map over all nonnegative integer ages. For ages capped at `A_max`, the
exact feature dimension is `A_max+1`; a per-age event/exposure count
table computes the smoothed ratio exactly using 2(A_max+1) counter slots,
O(A_max log(n+1)) bits after n observations, and O(A_max) readout operations
under fixed-cost arithmetic.

Scope limitation: this is an impossibility result only for exact finite
feature maps of that specified Gaussian kernel on the unbounded age domain.
It does not exclude nonlinear finite-state predictive representations,
approximations, restricted data processes, or other kernels. The count table
is standard bookkeeping and yields no novel mechanism. K16 remains Rejected
for the independently documented kernel-hazard prior-art overlap. See
`K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md`; primary source: Micchelli
(1986), DOI 10.1007/BF01893414.

## Associative kernel-state composition boundary — 2026-12-05

No candidate was opened. RKM is direct prior art for a causal, keyless
recurrent kernel memory. EWS supplies finite-truncation causal weighted path
features with a modified Chen identity supporting scans and an induced PSD
feature kernel. Volterra signatures supply kernel-weighted ordered path
features, a Volterra–Chen concatenation identity, and an induced path kernel.
RFSF supplies finite-truncation streaming sequence-kernel features. These
are mechanism-family overlaps; no complete-model equivalence among them or
with a hypothetical KSKBL model is asserted. The broad combination
“keyless sequence state + kernel features + finite truncation + scan” is
established mechanism-family prior art, not a KSKBL contribution by itself.
The separate scalar recurrence
(T_x(c)=x+c^2) has composed-map degree (2^n), which only rejects bounded-
degree polynomial summaries for that family. It is not a general lower bound
or an originality finding. K0–K16 remain Rejected, and human review remains
pending. See `ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md` and P157.

## Nonlinear parallel-training routes — 2026-12-05

Lim et al. (ICLR 2024) introduced DEER for parallel nonlinear sequence
evaluation using a fixed-point formulation and parallel Newton method;
Gonzalez et al. (NeurIPS 2024) analyze scaling and stability and propose
quasi-Newton and stabilized variants. ParaRNN (ICLR 2026) uses Newton-style
iterations and parallel linear solves for nonlinear recurrent training.
GTF-DEER applies this family to dynamical-system reconstruction. Parallel Recursive LSTM defines
tree-composed nonlinear semantics rather than preserving a left fold. These
methods do not specify a positive-definite sequence kernel and are not
complete-model equivalents to a KSKBL learner; they are direct prior art for
generic parallel training of nonlinear recurrence. Their reported results
were not reproduced; only the PR-LSTM abstract was inspected. No candidate
or originality claim follows. See
`NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md` and P158.

## Recurrent signature-RKHS representation — 2026-12-05

Fermanian et al. (NeurIPS 2021) represent a broad class of recurrent-model
outputs as linear functionals of time-augmented path signatures in an RKHS,
under explicit assumptions and with an `O(1/T)` discretization bound. This
is prior art for the generic “recurrent predictor as a sequence-kernel
method” claim. It does not implement a fixed-size online kernel state, so no
complete-model equivalence is asserted. A KSKBL candidate must distinguish
an operative inference-time kernel from an induced feature-space
interpretation. See `RNN_SIGNATURE_RKHS_PRIOR_ART_SCREEN.md`.

## Post hoc induced-kernel boundary — 2026-12-05

Any scalar sequence predictor induces the rank-at-most-one PSD kernel
`k_f(u, v) = f(u) f(v)`, and any finite-dimensional recurrent state induces
an inner-product PSD kernel. This is an algebraic consequence of feature-map
definitions and does not establish kernel-based computation. No candidate
was assessed by this observation. The admission rule now requires an
explicit kernel dependency in the causal update or inference read and an
audit of query-conditioned retrieval; see `KERNEL_OPERATIONALITY_GATE.md`
and P160.

## Feature-coordinate conjugacy boundary — 2026-12-05

A kernel feature map of an existing recurrent state can be operational while
still yielding only a coordinate-conjugate machine. For an injective map on
the reachable states, the transformed update and readout reproduce the
original input-output function exactly. For a non-injective map, exact
quotienting requires both readout consistency and successor-feature
consistency on every fiber. This finding is not a complete-model comparison
to any KSKBL candidate, and it changes no candidate disposition. See
`STATE_FEATURE_CONJUGACY_BOUNDARY.md` and P162.

## Sparse online Koopman operator learning — 2026-12-05

Hou et al.'s arXiv v4 learns a kernelized Koopman/conditional-mean-embedding
operator online from Markov transition pairs. Its estimate is a double
expansion over a retained sample dictionary, and a projection-error threshold
decides whether each new transition pair is added. The kernel is operative
in the learned operator, so this is stronger prior art than a post-hoc state
Gram interpretation. The support dictionary is adaptive and has no hard
capacity limit; it is not a fixed-width recurrent state for arbitrary token
histories. In its native setting the input is a physical Markov state, while
interpreting the support as past sequence states yields query-to-support
kernel evaluation. This is direct family-level overlap for kernelized online
operator learning, not exact equivalence to an unspecified KSKBL architecture
or proof about its originality. No results were reproduced. See
`KOOPMAN_SPARSE_ONLINE_PRIOR_ART_SCREEN.md` and P163.

## Finite-window history shift-append

HS-FNO (Shikhman, arXiv:2605.09523v2, 2026) defines a history-space state
for delay PDEs and computes one step by learning a new future slice and
exactly shifting the previously observed slices. This is direct prior art
for explicit finite-window shift-append evolution. It uses a Fourier neural
operator predictor, not a specified Mercer kernel on sequence prefixes; its
window size depends on the history horizon and discretization. Therefore it
is not complete-model equivalent to a fixed-state KSKBL kernel learner, but
shift-append itself cannot be claimed as a new core mechanism. See
`HISTORY_SPACE_SHIFT_APPEND_PRIOR_ART_SCREEN.md` and P164.

## Recurrent state migration information bounds

Qureshi (arXiv:2611.19345v2, 2026) studies causal summaries that preserve
what a later affine recurrent-model replacement would compute from the
already streamed history. Its reachable-coefficient-space theorem and
finite-query tolerance result are prior art for that migration problem, not
for ordinary fixed-model sequence prediction. The source specifies neither
a Mercer sequence kernel nor a KSKBL learning rule. Its continuous-coordinate
bound, finite-query bit bound, and real-input assumptions must not be
transferred to token-sequence capacity without a separate derivation. See
`REPLAY_FREE_STATE_MIGRATION_PRIOR_ART_SCREEN.md` and P165.

## Fixed-matrix associative recall

Larson's DeltaNet variant stores learned key/value associations in two
recurrent matrices and reads them using the current query vector. It reports
high accuracy on a restricted 32-binding episode task, but its query-
addressed retrieval is outside KSKBL's strict Keyless criterion and the
paper does not define a Mercer sequence kernel. The reported 32 KiB covers
only the recurrent matrices; fixed key-bias tables and other inference memory
are excluded. This is adjacent component/task prior art, not a complete-model
equivalence to a KSKBL candidate. It neither establishes a keyless-kernel
capability nor contradicts a worst-case predictive-law packing result, whose
quantifiers and guarantee differ from the empirical task. No result was
reproduced. See FIXED_MATRIX_ASSOCIATIVE_RECALL_PRIOR_ART_SCREEN.md and P166.

## Weighted-automata sequence-kernel access update

Bellaouar's 2018 doctoral thesis provides an additional source lead for the
GASWA weighted-automata framework described in the 2017 conference and 2021
journal work. Search-indexed chapter excerpts identify all-subsequence
features with gaps and pairwise kernel evaluation by automaton intersection.
The HAL document endpoint was denied, and an author-uploaded public copy has
corrupted text extraction. These excerpts do not support an equation-level
equivalence claim. The existing family-level prior-art classification
remains; no complete KSKBL model equivalence is asserted. See
WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md and P167.

### KAPS 2026 publisher-indexed PDF excerpt update — 2026-12-05

A recheck of the official publisher's indexed PDF record exposes method
prose about iSPEED rank-one Gram-eigensystem updates, filter-coefficient
transfer across changing bases, siSPEED novelty-based dictionary control,
an exact eigensystem update option, and a finite-data LMS well-posedness
result. The PDF itself could not be opened. These excerpts do not verify the
journal article's equations or proof and do not establish that its update
matches the 2025 arXiv version. The prior-art boundary remains at the
mechanism level for the 2026 article; equation-level analysis and the
coefficient-transfer counterexample apply only to the 2025 arXiv paper.

## Recurrent process composition and endpoint semantics — 2026-12-05

Hu's Proc-to-Spec paper defines a temporal graph update
z_(t+1) = F(Phi(G_(t+1)), z_t) and argues that a generic recurrent model
fails functorial identity and composition. The composition argument compares
two recurrent updates along a path with one update using only the final graph.
These are different input paths, but the paper's state-pair category
explicitly identifies the direct endpoint arrow with the composite path. A
recurrent update instead gives a representation of the free observation-word
monoid: each word maps to the ordered composition
of its per-observation transitions, the empty word maps to identity, and
concatenation maps to function composition. Thus the paper's theorem concerns
whether the recurrent map factors through its endpoint-only state-pair
category; it does not show that recurrent sequence models fail to compose
their actual inputs.
This source defines no KSKBL kernel or learning mechanism. No KSKBL candidate
or novelty claim follows. See FUNCTORIAL_PROCESS_SEQUENCE_AUDIT.md and P168.

## Mamba-3: state-space component boundary — 2026-12-05

The Mamba-3 paper gives a selective exponential-trapezoidal recurrence with
both previous-step and current-step input writes, a complex SSM whose real
form uses data-dependent two-dimensional rotations, and a rank-R MIMO state
update with chunked SSD computation. These are direct prior art for those
individual recurrence, rotation, and multi-input/output components. The
paper's parallel SSD form identifies C with Q and B with K; this is an
algebraic factorization whose exact parallel expression weights historical
values by C/Q–B/K interactions. It therefore fails the repository's strict
function-level Keyless rule, although the recurrent execution does not
materialize a token-indexed key cache. This does not make the full model
equivalent to standard softmax attention. The inspected method does not
define a Mercer sequence kernel or use one as its learning mechanism.
Therefore the source narrows K9 and related state-recurrence directions but
does not establish full-model equivalence to a KSKBL candidate. No candidate
status changed. See
`MAMBA3_PRIOR_ART_SCREEN.md` and `PRIOR_ART.md`.
## PrO filtering via kernel mean embedding dynamics — 2026-12-05

Wang and Nüsken's 2024 KME-dynamics already match an RKHS mean-embedding
rate to a kernelized continuity equation for transporting samples along a
tempered Bayesian path. Maurais and Marzouk's 2024 KFR flow provides a
related RKHS velocity construction along a geometric Fisher-Rao path; the
KME paper gives a parameter setting under which its dynamics reduce to KFR
flow. Wang, Nüsken, and Oates (arXiv:2611.34809v1) apply KME-dynamics to a
PrO filtering homotopy with a time- and law-dependent likelihood-ratio
potential, then discretize the flow over a particle ensemble. The kernel is
operational in online state evolution, so generic claims to kernel-driven
particle transport are occupied. The state is a particle approximation to
a latent posterior under supplied transition and likelihood models. These
papers do not define a token-history Mercer kernel or neural sequence
learning rule, and the screen establishes no equivalence to a KSKBL
candidate. This is adjacent mechanism-family prior art, not a novelty
verdict on an unspecified KSKBL architecture. See
PRO_FILTERING_KMED_PRIOR_ART_SCREEN.md.

## Finite-state kernel prediction problem screen

An operative kernel predictor whose complete persistent state has at most
2^S encodings is a subclass of the unrestricted deterministic 2^S-state
transducer class, provided the update and readout are deterministic
functions of the encoded state and current symbol. The resulting minimax
inequality is elementary class inclusion and does not classify any K0–K16
mechanism. It is not a new kernel result and does not cover exact-real states,
compute, model description, or sample budgets. Cifuentes et al. (2026) is
adjacent prior art for finite-state prediction under 0–1 miss rate, not an
equivalence to KSKBL log-loss learning. No candidate status changed. See
`FINITE_STATE_KERNEL_PREDICTION_PROBLEM_SCREEN.md` and P172.

## Primitive-recursive superpredictor boundary

Leshem's computable PR-superpredictor aggregates a countable class of
primitive-recursive forecasters under individual-sequence zero-one loss.
Its fixed-expert regret guarantee is a general universal-prediction result,
not an operative sequence kernel or a KSKBL-equivalent update. A fixed
finite-state, rational-output recurrent predictor over binary inputs falls
within the expert class under the stated assumptions, but the master uses
growing computation and is not a matched-resource comparator. The result limits unqualified
universal-prediction claims; no K0–K16 mechanism is classified by it. See
`PRIMITIVE_RECURSIVE_SUPERPREDICTOR_PRIOR_ART_SCREEN.md` and P173.

## K17: RKHS projection transition — 2026-12-05

K17 defines \(f_t=(I-\beta_tP_{x_t})f_{t-1}\), where \(P_{x_t}\) projects
onto the normalized section of a token-domain positive-semidefinite kernel.
Its norm bound follows from the standard projector spectrum, and overlapping
non-collinear sections can produce noncommuting updates. Neither fact is a
novel result here.

For a finite feature map, the transition is exactly
\(h_t=(I-\beta_tu_tu_t^\top)h_{t-1}\). This is the one-factor, zero-write
transition contained in DeltaProduct and matches SRM's separate tracking-
channel equation for matched feature and strength maps. These are restricted
transition/component matches, not complete-model equivalences. An exact
infinite-RKHS state can require growing section support; no fixed-size exact
realization was shown. The induced sequence-state kernel is post hoc, and
the candidate established no distinct task or learning rule.

Dynamic Compression in Recurrent Networks is separate prior art for
reprocessing selected raw history after a later task is known. It retains
the raw prefix, so fixed active recurrent width does not mean fixed total
history memory. None of these records proves global equivalence or
originality. Decision: **K17 Rejected before implementation**. No code or
tests were made. See `candidates/K17/DERIVATION.md`,
`DELTAPRODUCT_PRIOR_ART_SCREEN.md`,
`STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md`,
`DYNAMIC_COMPRESSION_PRIOR_ART_SCREEN.md`, and P174–P175.

## Adaptive kernel dictionary centers: 2026-12-05

Saide et al. (2015) update selected kernel support centers by a gradient of
the instantaneous supervised prediction error. A pairwise coherence bound
constrains the adapted dictionary, and the method is combined with KRLS,
KAPA, and KNLMS. This is direct component-level prior art for adaptive
kernel centers. It does not define a causal kernel over arbitrary prefixes
or a recurrent hidden-state transition. The paper's support expansion
compares the current filter input to dictionary centers; it is not a
Transformer KV cache, and no blanket Keyless pass or failure is inferred.

This does not establish equation-level equivalence to K8's moving-subspace
coordinate transport or K17's RKHS projection transition. The full-model
relation to an unspecified KSKBL learner is not established. The source's
tracking and error claims were not reproduced. See
`KERNEL_DICTIONARY_ADAPTATION_PRIOR_ART_SCREEN.md`, `PRIOR_ART.md`, and P181.

## Functional Wiener Filter and finite-lag RKHS prediction

Colburn et al.'s 2026 FWF defines a data-dependent PSD second-moment
operator over finite lagged Gaussian-kernel features. Its stationary MMSE
solution is \(w^*=U^\dagger\rho\), and its readout is a nonlinear finite-lag
difference equation. This is direct prior art for the broad keyless,
kernel-based finite-history filtering category: no query-to-token-address
retrieval is used, and fixed tap sizes require only bounded raw input
history. The method is not a learned compressed recurrent state; its kernel
domain is feature-time covariance, not a single similarity over arbitrary
complete prefixes. The earlier 2023 FWF preprint is included as lineage, but
only its arXiv abstract was reviewed. No exact equivalence to K0–K17 was
established, and this screen is not a global originality determination. See
`FUNCTIONAL_WIENER_FILTER_PRIOR_ART_SCREEN.md` and P182.

## K18: discounted finite-history kernel regression — 2026-12-05

K18 uses an explicit finite feature map \(q_t=\Psi(h_t)\) for an ordered
causal history and fits a scalar predictor by discounted squared loss. The
normal equations give \(G_t=\lambda G_{t-1}+q_tq_t^\top\) and
\(b_t=\lambda b_{t-1}+y_tq_t\) when the ridge prior is discounted; the
inverse is then the standard exponentially weighted recursive least-squares
(EW-RLS) update. With fixed ridge, \(G_t\) instead receives the correction
\((1-\lambda)\alpha I\), so that rank-one inverse equation cannot be used
unchanged. This correction preserves the standard discounted least-squares
objective and is not a distinct learning principle.

Van Vaerenbergh et al.'s KRLS Tracker provides kernel RLS with forgetting
and a finite dictionary budget, and explicitly relates its linear-kernel
case to EW-RLS. DynaPOLK and Zhang–Li provide adjacent nonstationary RKHS
online-learning mechanisms. Their model classes and support-addressed reads
are not thereby identical to K18's explicit finite history features. The
relation is estimator-level standardness and family-level prior art, not
complete-model equivalence to one source. K18 is rejected before
implementation because no distinct sequence operator, capability, or
resource-constrained guarantee was established. No experiments or code were
added. Human review remains pending. See `candidates/K18/DERIVATION.md`,
`NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md`, and P183.

## Finite-dimensional LTI lag-response direction — 2026-12-05

For the explicitly scoped causal LTI system
\[
s_{t+1}=As_t+Bu_t,\qquad y_t=Cs_t+Du_t,
\]
the Markov parameters are \(\Gamma_0=D\) and
\(\Gamma_\ell=CA^{\ell-1}B\) for \(\ell\geq1\). Its strictly proper block
Hankel matrix satisfies
\[
\mathcal{H}_{i,j}=\Gamma_{i+j+1}
=(CA^i)(A^jB),
\]
so its rank is at most the state dimension. Classical minimal-realization
theory identifies the minimal dimension with this Hankel rank under the
standard finite-dimensional LTI assumptions, and the transfer function is
rational. Finite exponential lag banks are a diagonal special case.

These are established systems-theory results, not KSKBL theorems. A
post-hoc state inner product is PSD but does not change the LTI input-output
operator. Even when an explicit kernel feature map participates in
computation, the fixed-coefficient linear filter must be compared with this
realization family. This does not imply that nonlinear or input-dependent
KSKBL mechanisms are equivalent to LTI systems. No K19 was opened, and no
candidate, code, test, or experiment was added. See
`RATIONAL_LAG_FILTER_PRIOR_ART_SCREEN.md` and P184.

## Ordinary word-Hankel rank versus nonlinear state width — P185

For a specified linear realization class, Hankel rank can characterize
minimal linear state dimension. It does not characterize the coordinate
count of every nonlinear state machine. The one-coordinate recurrence and
nonlinear readout in `NONLINEAR_REALIZATION_HANKEL_BOUNDARY.md` yield
arbitrarily large full-rank ordinary word-Hankel submatrices. Generalized
Hankel constructions and nonlinear minimal-realization results are prior
art, so this is a scope correction rather than a new theorem or candidate.
It supplies no positive-definite sequence kernel, learning mechanism, or
KSKBL originality evidence. No K19 was opened; K0–K18 remain rejected.

## Decay-aware recurrent-state quantization — 2026-12-05

DAMP (arXiv:2608.27513v2) estimates state-quantization risk from sampled
per-channel quantization error and a finite-horizon decay product, then
assigns a fixed high-precision budget to the highest-scoring key channels.
Its exact recurrence for quantization error includes products of the full
transition matrices \(A_t=(I-\beta_t k_tk_t^{\mathsf T})\Lambda_t\); the
scalar score omits cross-channel transfer and is an empirical heuristic,
not a proven bound. The GDN/KDA predictor reads key–value associations with
the current query, so the full system is not Keyless under the repository
definition. The source is relevant component prior art for recurrent-state
precision allocation, not a KSKBL sequence kernel or learning rule. No
source code or experiment was reproduced. See
`RECURRENT_STATE_QUANTIZATION_PRIOR_ART_SCREEN.md` and P190.

## Contracting recurrent observer boundary — 2026-12-05

Andrieu et al.'s 2026 observer paper proves that a contracting latent flow
can encode an observable physical state injectively under differential
observability and filter-rank assumptions. This is adjacent recurrent-state
prior art, not an operative positive-definite sequence-kernel mechanism. The
result does not contradict the project's contraction–recall bound: its
contraction comparison holds for shared observation paths, while the bound
requires a shared arbitrary input suffix. No equation-level equivalence to
K0–K18 is claimed, and no candidate disposition changed. See
`CONTRACTING_RNN_OBSERVER_PRIOR_ART_SCREEN.md` and P194.

## Causal embedding and recurrent history pairs — P199

Manjunath et al. prove that, for a driven system with the unique solution
property (USP), a universal history functional, and state-input invertibility,
consecutive states can represent
left-infinite input histories; for homeomorphic input dynamics, their pair
map embeds the inverse-limit history space. This is prior art for causal
recurrent history representation and state-pair forecasting. The source has
no operative positive-definite sequence kernel, and its deterministic
forecasting task does not make it a complete-model equivalent to an
unspecified KSKBL learner. No K0–K18 equivalence is claimed. See P199 and
`CAUSAL_EMBEDDING_PRIOR_ART_SCREEN.md`.
