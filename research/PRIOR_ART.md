# Prior-art investigation

## Recursive TensorSketch of the third signature level — E4

Tóth, Dela Cruz, and Oberhauser (2025), Section 3.5, equations 31–36 of
*A User's Guide to KSig*, already define TensorSketch by circular convolution
and apply it recursively to signature features. E4's third-level recurrence
is the ordinary Chen update followed by that established linear projection
identity. E4 does not claim the recurrence, TensorSketch map, convolution, or
the PSD/unbiasedness properties as project contributions.

E4 keeps levels zero through two exact and sketches only level three, then
maintains that projected block online. The inspected KSig section does not
state this exact level allocation in the same ordinary-signature state
representation. This is an attributed engineering specialization; its
novelty is unestablished. See
RECURSIVE_SIGNATURE3_TENSORSKETCH_PRIOR_ART_SCREEN.md and
candidates/E4_RECURSIVE_TENSORSKETCH_STATE.md.

## CountSketch compression of a third-order signature level — E3

E3 applies the established sparse CountSketch map to the flattened
third-level tensor-signature block while retaining levels zero through two
exactly. CountSketch itself, KSig's recursive sketching of signature
features, random Fourier signature features, and randomized-signature
reservoirs are prior art for the inherited sketch and projection mechanisms.
E3 is an attributed readout-compression experiment, not a new projection
principle. Its mapping-held-out task result is scoped to a four-key synthetic
recall problem and has no runtime or total-memory measurement. See
SIGNATURE_LEVEL3_COUNTSKETCH_PRIOR_ART_SCREEN.md and
candidates/E3_LEVEL3_COUNTSKETCH_READOUT.md.

## Selective TensorSketch of a depth-two signature term — E2

The symmetric degree-two feature in E2 is a rank-one tensor \(a\otimes a\).
TensorSketch for tensor-product features is established, and KSig applies a
recursive TensorSketch construction to signature features. Random Fourier
Signature Features also studies random projections of signature tensors.
Weighted Signature Kernels establish degree-wise reweighting, while
Convolutional Signature and pathsig provide related signature compression
and projection mechanisms. The E2-specific allocation—keeping the
antisymmetric path-area coordinates exact while sketching only the symmetric
endpoint term—is an attributed specialization of these components. Across
three fixed path samples and path dimensions 2, 4, and 8, results showed a
dimension-dependent crossover. E2 was lower at some intermediate budgets
for dimensions 4 and 8, while the whole-level sketch was lower at the largest
tested width for dimension 2. The finite sweep uses Gaussian paths and does
not establish a budget-dependent error guarantee. The inherited fixed-input
TensorSketch variance bound is recorded in the candidate screen. These
sources do not by themselves settle whether the allocation has independent
engineering value; human review remains pending. A separate five-seed
event-order task gave E2 1.0 test
accuracy on four held-out sequences per seed, matching K13 and E1 on the same
20-sequence universe. This is a limited capability check, not an accuracy
advantage. See the E2 candidate and
SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md.

Ghanem and Finkbeiner (2026), *The Shape of a Program: Path Signatures for
Trace-to-Program Induction* (arXiv:2611.13005v1), explicitly identify the
depth-two symmetric signature term as the shuffle-determined product of
first-level increments and the antisymmetric term as Lévy area. Their
signature-versus-log-signature ablation reports little task-accuracy change
from retaining the redundant symmetric coordinates on three program-
induction domains. This is direct prior art for E2's mathematical partition
and cautions against assuming exact area retention has a general utility
advantage. The paper does not use TensorSketch or evaluate E2's hybrid
feature map, so the comparison does not establish full equation-level
equivalence. E2 remains an attributed adaptation with Potential Overlap;
the exact allocation's research value remains unproven.

Primary source: https://arxiv.org/abs/2611.13005.

Randomized-signature work also establishes random low-dimensional projections
of signature-derived state/features as a sequence-learning and reservoir
family (Cuchiero et al., 2021; Compagnoni et al., 2023). Algebraically, E2 is
a block-structured linear projection of the depth-two signature in
orthogonal coordinates: it applies identity maps to the constant, endpoint,
and Lie-area blocks and TensorSketch to the symmetric rank-one block. The
inspected randomized-signature sources do not specify this exact block map,
but they preclude presenting projected signature features as a new general
mechanism. E2's exact allocation remains an attributed specialization.
See `SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md`.

E2's targeted fixed-feature probe used 30 paired seeds at dimensions 2, 4,
and 8, with a synthetic label depending on both a normalized endpoint
quadratic and normalized path area. At equal feature width, selective E2
features had higher mean accuracy than the whole-level CountSketch at every
tested dimension/budget pair, although two dimension-2 intervals included
zero. Exact signature features remained strongest. Since the teacher is
deliberately aligned with E2's component allocation, this demonstrates only
a scoped, task-specific engineering signal. It does not alter the attributed
status or establish novelty, general sequence-learning gains, or speed. See
`research/E2_AREA_ENDPOINT_ALLOCATION.md` and
`results/area_endpoint_allocation.json`.

Primary sources:

- Tóth, Dela Cruz, and Oberhauser (2025), *A User's Guide to KSig*:
  https://arxiv.org/abs/2501.07145
- Pham and Pagh (2013), *Fast and Scalable Polynomial Kernels via Explicit
  Feature Maps*: https://doi.org/10.1145/2487575.2487591
- Charikar, Chen, and Farach-Colton (2002), *Finding Frequent Items in Data
  Streams*: https://doi.org/10.1007/3-540-45465-9_59
- Tóth, Oberhauser, and Szabó (2025), *Random Fourier Signature Features*:
  https://doi.org/10.1137/23M1620478
- Cass, Lyons, and Xu (2024), *Weighted Signature Kernels*:
  https://doi.org/10.1214/23-AAP1973
- Min and Ichiba (2023), *Convolutional Signature for Sequential Data*:
  https://doi.org/10.1007/s42521-022-00049-7
- Nygaard (2026), *pathsig: A Python Package for Signature and
  Logsignature Computation*: https://arxiv.org/abs/2602.24066
- Cuchiero et al. (2021), *Discrete-time Signatures and Randomness in
  Reservoir Computing*: https://doi.org/10.1109/TNNLS.2021.3076777
- Cuchiero et al. (2021), *Expressive Power of Randomized Signature*,
  NeurIPS 2021 DLDE workshop: https://openreview.net/forum?id=KWWFPULvmVw
- Anonymous authors (2022), *Randomized Signature Layers for Signal
  Extraction in Time Series Data*, anonymized ICLR 2022 submission PDF:
  https://openreview.net/pdf/75b4c6689df2e158b4470f48a13f943aadbb9af8.pdf
- Compagnoni et al. (2023), *On the Effectiveness of Randomized Signatures
  as Reservoir for Learning Rough Dynamics*:
  https://arxiv.org/abs/2201.00384

## Step-two log-signature feature kernel — E1

E1 uses the standard step-two log-signature in free-Lie coordinates and an
explicit Euclidean feature inner product. It inherits the signature/log-
signature mathematics and does not claim a new recurrence or kernel.

Direct relevant prior art includes:

- Király and Oberhauser (2019), for signature sequence features and
  positive-definite signature kernels:
  https://jmlr.org/papers/v20/16-314.html
- Liao et al. (BMVC 2021), for differentiable log-signature interval
  features combined with RNNs:
  https://www.bmvc2021-virtualconference.com/assets/papers/0724.pdf
- Nygaard (arXiv:2602.24066v1, 2026), for PyTorch-native signature and
  log-signature computation, Lyndon projections, and arbitrary word-set
  projections:
  https://arxiv.org/abs/2602.24066
- Oury, Calvo Peiro, and Tanaka (arXiv:2610.05051v1, 2026), for multi-scale
  log-signature tokenization followed by a selective SSM:
  https://arxiv.org/abs/2610.05051

The complete model graphs differ from E1's explicit causal prefix feature
kernel, but this scoped distinction is not a novelty finding. See
LOGSIGNATURE_FEATURE_KERNEL_PRIOR_ART_SCREEN.md and
candidates/E1_LOGSIGNATURE_FEATURE_KERNEL.md.

## Implemented baseline: truncated signature features

The repository includes an attributed PyTorch implementation of the standard
truncated path-signature recurrence for small sequence-learning experiments.
It is not a new KSKBL mechanism. Its update, induced PSD feature kernel, and
chunk product are established signature-method constructions; see K13's
derivation and docs/SIGNATURE_BASELINE.md. The implementation was written
from the recorded equations. No third-party source code or experimental
results were copied.

## Context-conditioned SSM operator modulation

Syed Ibrahim Omer, Ginny Y. Wong, and Xiangyu Zhao, “MaRK:
Markov-adapted Recurrent Kernels for Dynamic Operator Conditioning in State
Space Models,” arXiv:2610.09092v3 (2026-10-18), modulate a frozen Hydra BERT
SSM using a diffusion-timestep context and Hypernet, Chebyshev, or DCT
parameterizations. The paper's Markov parameter sequence is a control-system
input-output response, and its “kernel” adapters map context into parameter
modulations; the inspected equations do not define a Mercer kernel on
sequence prefixes. The evaluated backbone is bidirectional, and the work
does not establish a causal streaming core. Its CART loss also uses a
position-distance geometric weighting, which is a training objective
component. This is adjacent prior art and a terminology boundary, not
complete-model equivalence to K0–K18. Reported theory and experiments were
not independently verified or reproduced. See P215 and
MARK_PRIOR_ART_SCREEN.md.

## Address-free MinMax recurrence

Alessandro Ronca, [“MinMax Recurrent Neural Cascades”](https://arxiv.org/abs/2605.06384),
arXiv:2605.06384v4 (2026-11-25; the arXiv record lists NeurIPS 2026
acceptance), defines recurrent units over max/min algebra with an
associative scan form. The paper reports bounded-state and gradient
properties, regular-language expressivity, long-sequence synthetic tasks,
and next-token training. This is adjacent prior art for address-free
recurrent sequence learning and scan evaluation, not a Mercer sequence
kernel or KSKBL core. Reported experiments were not reproduced. See P214 and
`MINMAX_RNC_PRIOR_ART_SCREEN.md`.

## Kernel-attention capacity and symmetric-cone features

Vicente Opazo, [“Three Tokens Force Exponential Feature Rank in Nonnegative
Kernel Attention”](https://arxiv.org/abs/2608.11427), arXiv:2608.11427v2
(2026-09-29), proves an exponential feature-rank lower bound for a specified
normalized, nonnegative kernel-attention head on three-token Boolean
minimum-inner-product retrieval with worst-case error below 1/2. Its
finite-alphabet communication result and unrestricted exact-real escape
make the resource model part of the theorem. It is not a lower bound for
arbitrary keyless recurrent sequence learners.

Ayoub Ghriss and Sourav Chakraborty, [“Kernelized Linear Attention: Breaking
the Capacity Wall with Symmetric Cones”](https://arxiv.org/abs/2607.17419),
arXiv:2607.17419v1 (2026-07-19), derive cone-constrained token features and
associative-recall capacity bounds. Their causal state stores key-feature /
value associations and reads them with a current query; the token-pair
feature kernel does not meet KSKBL's complete-prefix kernel requirement or
strict Keyless rule. The authors' Triton and hardware results were not
reproduced. These are direct prior art for kernelized attention geometry,
not complete-model equivalence to K0–K18. See P213 and
`KERNEL_ATTENTION_CAPACITY_PRIOR_ART_SCREEN.md`.

## Generalized Residual Closure

DongXu Li, [“Generalized Residual Closure: A Unified Theory of Continual
Learning and Recursive Self-Improvement”](https://arxiv.org/abs/2612.04596),
arXiv:2612.04596v1 (2026-12-02), presents a contract-relative continual-
learning framework around a backend-agnostic residual-closure procedure.
Its “callable relation kernel” is not defined as a Mercer function on
complete sequence prefixes. The positive-semidefinite stable–plastic matrix
is a constrained response-space operator, with the NTK as a stated special
case. Its finite Hankel–Schur rank test is adjacent to predictive-state,
system-identification, and weighted-automata methods; the paper makes those
connections explicitly. This is scoped component overlap, not complete-model
equivalence or an assessment of the paper's overall originality. No KSKBL
candidate is admitted. See P212 and
`GENERALIZED_RESIDUAL_CLOSURE_PRIOR_ART_SCREEN.md`.

## Streaming Recurrent Memory

Mohamed Elsayed, Minh Pham, and A. Rupam Mahmood,
[“Streaming Recurrent Memory”](https://arxiv.org/html/2610.34833),
arXiv:2610.34833v1 (2026-10-26), studies recurrent learning from a stream
with one-step backpropagation through time. It combines a fixed content-time
key-value write and learned query read with a separate Householder tracking
state. The memory read explicitly scores current queries against stored
(decayed) keys, so SRM fails KSKBL's strict Keyless criterion. It does not
define a positive-definite kernel over complete prefixes. This is adjacent
prior art, not full-model equivalence or an originality review of SRM. See
P209, P211, and `STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md`.

## Query-conditioned delta updates: Q-Delta

Sumin Park, Seojin Kim, and Noseong Park, [“Q-Delta: Beyond Key–Value
Associative State Evolution”](https://proceedings.mlr.press/v306/park26f.html),
ICML 2026, PMLR 306:96722–96739; arXiv:2606.08804v1 (2026-06-07). Q-Delta
adds a learned query-feedback term to the residual used by a gated delta
write. Its update is equivalent to a delta recurrence with mixed direction
\(x_t=k_t+\lambda_tq_t\), while the write remains along \(k_t\). The
paper's unrolled prior-state read uses current-query inner products with
time-evolved historical keys. It is direct prior art for query-conditioned
state writes, but it does not pass KSKBL's strict Keyless criterion and does
not define a Mercer kernel on complete prefixes. This is not a complete-model
equivalence claim or an audit of Q-Delta's own originality. See P210 and
`Q_DELTA_PRIOR_ART_SCREEN.md`.

## Hadamard higher-order and polynomial attention

Hanno Ackermann, Hong Cai, Mohsen Ghafoorian, and Amirhossein Habibian,
[“HLA: Hadamard Linear Attention”](https://arxiv.org/html/2602.12128v1),
arXiv:2602.12128v1 (2026-02-12), defines an F-factor Hadamard product of
separable query–key scores, with one shared query feature map and potentially
distinct key feature maps. Its sequential form accumulates the lifted key
tensor with values. For F=2, this is the tied-query subfamily of the
two-query factorized tensor score used in TLA when features and normalization
are aligned; this does not imply full-model equivalence. The mechanism uses
query-key value retrieval, fails KSKBL's strict Keyless gate, and does not
establish a Mercer kernel over ordered prefixes.

The same authors' [“HOLA: Hadamard Higher-Order Attention”](https://arxiv.org/html/2602.12128v2),
arXiv:2602.12128v2 (2026-11-25), gives a later factor-untied formulation
and a tied-query score-rank analysis. HLA v1 predates TLA v1 (2026-09-29)
for the shared-query F-factor operator and additive lifted state; HOLA v2
postdates TLA for the factor-untied formulation. This chronology is scoped to
the inspected equations and does not imply copying or author relationship.
The current arXiv abstract metadata still shows the v1 HLA title. See P206–P208
and `HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`.

Simran Arora et al., [“Simple Linear Attention Language Models Balance the
Recall–Throughput Tradeoff”](https://arxiv.org/abs/2402.18668),
arXiv:2402.18668v2 (2025). Its Taylor feature map implements the full
second-order exponential polynomial \(1+q^\top k+(q^\top k)^2/2\), with a
fixed recurrent feature state. The quadratic term has a tied Kronecker
factorization; that term is component-level prior art, not equivalence of
the full Taylor attention to an isolated two-factor score. Its read remains
query-key attention, not a Keyless sequence-history operator. See P207 and
`HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`.

Tobias Christian Nauen, Sebastian Palacio, and Andreas Dengel,
[“TaylorShift: Shifting the Complexity of Self-Attention from Squared to
Linear (and Back) using Taylor-Softmax”](https://arxiv.org/abs/2403.02920),
arXiv:2403.02920v2 (2024; published at ICPR 2024). Its efficient form
factorizes the second-order Taylor score into constant, linear, and
quadratic components. The quadratic term uses the tied identity
\((q^\top k)^2=(q\otimes q)^\top(k\otimes k)\). This is component-level
prior art for lifted higher-order interactions, not complete equivalence
to a pure two-factor tensor-memory operator. The method uses
query-addressed attention and does not establish KSKBL's required
Keyless sequence kernel. See P207 and
`HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`.

Praneeth Kacham, Vahab Mirrokni, and Peilin Zhong,
[“PolySketchFormer: Fast Transformers via Sketching Polynomial
Kernels”](https://proceedings.mlr.press/v235/kacham24a.html), *Proceedings
of Machine Learning Research* 235, ICML 2024, 22748–22770; first posted as
arXiv:2310.01655 (2023). It studies high-degree polynomial attention,
randomized/sketched polynomial feature maps with approximation guarantees,
and block-based causal masking. This is prior art for polynomial-kernel
query-key attention and linear-time/sketched evaluation, not equation-level
equivalence to the exact finite F=2 TLA/HOLA lifted state. Its score still
retrieves historical values through query-key similarities and is not a
Keyless sequence-history core. HOLA's analysis further notes that
PolySketchFormer separates query and key maps but repeats its query map
across Hadamard factors, so query/key untying alone does not remove the
factor-symmetry rank ceiling. See
`HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`.

## Kernel Bayes filters and conditional embedding states

Kenji Fukumizu, Le Song, and Arthur Gretton, [“Kernel Bayes’ Rule: Bayesian
Inference with Positive Definite Kernels”](https://www.jmlr.org/papers/v14/fukumizu13a.html),
*Journal of Machine Learning Research* 14(82), 3753–3783 (2013). The paper
represents prior and posterior distributions by RKHS mean embeddings,
derives a conditional-operator form of Bayes’ rule, and applies it to
filtering in a nonparametric state-space model.

Liyuan Xu, Yutian Chen, Arnaud Doucet, and Arthur Gretton, [“Importance
Weighted Kernel Bayes’ Rule”](https://proceedings.mlr.press/v162/xu22a.html),
*Proceedings of the 39th International Conference on Machine Learning*,
PMLR 162, 24524–24538 (2022). The paper estimates posterior feature means
from training pairs with an importance-weighted conditional kernel update
and applies it recursively to latent-state filtering. Its posterior is a
weighted sum over latent training features; the latent-transition
conditional operator propagates weights to the next step. This is direct
family-level prior art for causal kernel belief-state updates. The current
observation is queried against fixed training supports, so support storage
and Gram operators must be counted separately from live-stream state. It is
not a generic autoregressive predictor or a support-independent fixed-width
neural state, and no complete-model equivalence to K0–K18 is asserted. See
P198 and `KERNEL_BAYES_FILTER_PRIOR_ART_SCREEN.md`.

## Online kernelized KKL state maps

Wentao Tang, [“Data-driven state observation for nonlinear systems based on
online learning”](https://doi.org/10.1002/aic.18224), *AIChE Journal*
69(12), e18224 (2023). For state-unlabeled nonlinear-system observation,
the paper drives a fixed-dimensional KKL observer with measured outputs and
maps the current observer state through online kernel PCA. Its Gaussian
Mercer-kernel read evaluates the current state against a support dictionary
grown from the active stream; a novelty residual controls insertion, the
inverse Gram matrix receives a block update, and KPCA coefficients follow a
gradient-flow update. This is direct mechanism-family prior art for an
online causal kernelized state map. Its support read is query-to-history,
but the output combines basis coefficients rather than historical
observation values, so this audit marks project-specific Keyless compliance
Potential Overlap pending review. It is not claimed equivalent to a generic
sequence predictor or any K0–K18 candidate. See P196 and
`KERNEL_KKL_KPCA_ONLINE_PRIOR_ART_SCREEN.md`. This is a specific KKL-KPCA
construction within the broader causal kernel state-space sequence-model
family already documented below and in
`KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md`.

Paul Honeine, [“Online kernel principal component analysis: a reduced-order
model”](https://doi.org/10.1109/TPAMI.2011.270), *IEEE Transactions on
Pattern Analysis and Machine Intelligence* 34(9), 1814–1826 (2012). The
paper gives an online KPCA algorithm with model-order control and recursive
principal-axis updates. Tang (2023) cites this work for its online KPCA
dictionary-control method. This establishes the adaptive KPCA component as
prior art; it does not establish equivalence to Tang's complete observer or
to a KSKBL learner.

## Causal KKL observer with kernel readout

Wentao Tang, [“Data-Driven State Observers for Measure-Preserving
Systems”](https://arxiv.org/abs/2509.20596), arXiv:2509.20596v2 (submitted
2025-09-24, revised 2026-08-12; the arXiv record says submitted to IEEE
Transactions on Cybernetics, with acceptance not verified). The paper uses a
fixed-dimensional causal KKL observer state and learns its inverse state map
with inference-time kernel ridge regression over dataset-level support
states. Composing the observer-state map with the state-space Mercer kernel
induces a PSD kernel on observed prefixes. This is broad mechanism-family
prior art under the repository's operational criteria for causal state,
kernel-dependent readout, and no token-addressed retrieval of current-stream
past values. It is not a generic sequence predictor. This entry does not
claim equation-level equivalence to any individual K0–K18 candidate. Its
support set is learned-data memory and must be counted separately from
per-stream state. The full arXiv HTML was inspected;
the authors' Lorenz results and code were not reproduced or audited. See
`KERNEL_KKL_OBSERVER_PRIOR_ART_SCREEN.md` and P195.

At order one, the observer's scalar recurrence is K0's
\(s_{t+1}=\lambda s_t+x_t\) update after scaling the observer state by
\(1/(1-\beta)\), with \(\lambda=\beta\) and input \(x_t=y_t\). This
restricted update match does not equate the KRR state-estimation readout to
K0's identity readout; see `candidates/K0/DERIVATION.md`.

## Variable-order fractional recurrent dynamics

Rajchakit et al., [“Learnable-order fractional recurrent networks: Structured
identification of memory in non-stationary sequences”](https://doi.org/10.1016/j.neunet.2026.109537),
describe a state/input-conditioned order for a type-I Caputo recurrent
history operator. The publisher assigns the article to *Neural Networks*
205 (January 2027), while Crossref records an August 2026 DOI deposit and a
secondary abstract page is dated 2026-08-22; the exact publisher
online-first date is unresolved. The abstract reports direct untruncated
history cost \(O(N^2d)\). NvoFDE (Cui et al., AAAI-25, 2025) already makes a
fractional order depend on time and hidden features and integrates past
hidden features. Huang et al. (2020) study variable-order fractional
discrete-time recurrent neural networks. These are adjacent mechanism-family
prior art, not complete-model equivalence to KSKBL. A fractional lag
operator is not automatically a Mercer kernel over ordered sequence
histories; the accessible records do not establish that KSKBL requirement.
NvoFDE's differential and integral branches are also not interchangeable
under variable order; see P193.
LOFT-RNN's full text was inaccessible, so its complete architecture and
Keyless status remain unaudited. See P192 and
`LOFT_RNN_PRIOR_ART_AUDIT.md`.

## Echo: constant-state kernel-ridge retrieval

Sridhar and Johansen, [“Echo: KV-Cache-Free Associative Recall with Spectral
Koopman Operators”](https://doi.org/10.1145/3786335.3813146), CAIS 2026,
pp. 964–989; [arXiv:2605.06997v1](https://arxiv.org/abs/2605.06997).
Echo accumulates fixed-size key Gram, adjacent-key cross-temporal, and
value-key covariance statistics, solves a ridge regression, and applies a
whitened Koopman power filter. This is strong adjacent prior art for
constant-state online kernel-ridge retrieval. Its learned key and query
projections are central to the history read, so Echo fails KSKBL's strict
Keyless criterion. The paper uses the finite-dimensional linear kernel on
projected keys rather than a core Mercer kernel over complete histories.
No complete-model equivalence to K0–K18 is asserted. The equation-level
causality and normalization-scale audit is recorded in
`ECHO_PRIOR_ART_CAUSALITY_AUDIT.md` and P191.

## Sensitivity-derived sequence kernels

Graves, *Supervised Sequence Labelling with Recurrent Neural Networks*
(Springer, 2012, Section 3.2.5), defines a sequential Jacobian of recurrent
outputs with respect to time-indexed inputs to analyze context use. The text
cautions that sensitivity does not directly measure contextual importance.
This is an RNN sensitivity diagnostic, not a pairwise sequence kernel.

Tino, [“Dynamical Systems as Temporal Feature Spaces”](https://jmlr.org/papers/v21/19-589.html), *JMLR* 21(44):1–42 (2020), treats recurrent states as temporal features and the readout as a kernel machine. Alemohammad et al., [“The Recurrent Neural Tangent Kernel”](https://openreview.net/forum?id=3T9iFICe0Y9), ICLR 2021, define a kernel from parameter gradients of recurrent outputs on sequence inputs. These works establish adjacent state-feature and Jacobian-Gram sequence-kernel families. The initial-state Jacobian feature screened in P188 is not equation-level equivalent to either construction. In an additive LTI recurrence it is content-blind for fixed-length sequences, and no learner or inference operator was specified. See `INITIAL_STATE_SENSITIVITY_KERNEL_SCREEN.md`, P147, and P188.

## Online RKHS learning over prefix examples

Kivinen, Smola, and Williamson, [“Online Learning with Kernels”](https://papers.nips.cc/paper_files/paper/2001/file/bd5af7cd922fd2603be4ee3dc43b0b77-Paper.pdf), NIPS 2001, derive online RKHS updates for classification, regression, and novelty detection. Their representer expansion can grow with the number of examples; under bounded loss-gradient and kernel-section assumptions, their truncation proposition bounds the tail error geometrically.

Cheng et al., [“Implicit Online Learning with Kernels”](https://proceedings.neurips.cc/paper_files/paper/2006/file/a92c274b8be496fb05d95033552eeddd-Paper.pdf), NeurIPS 2006, derive implicit RKHS updates and a sparse bounded-memory variant (SILK) that truncates observations with insignificant weights. He and Kwok, [“Simple Randomized Algorithms for Online Learning with Kernels”](https://doi.org/10.1016/j.neunet.2014.07.006), *Neural Networks* 60 (2014), 17–24, analyze randomized support-budget policies. These are direct prior art for online RKHS optimization and bounded support management, but they do not define a recurrent sequence-prefix state operator. See ONLINE_RKHS_PREFIX_LEARNING_BOUNDARY.md and P187; see also the bounded-classifier screen P106.

## Polynomial fingerprints and hash-based sequence kernels

Karp and Rabin, [“Efficient Randomized Pattern-Matching Algorithms”](https://doi.org/10.1147/rd.312.0249), *IBM Journal of Research and Development* 31(2), 249–260 (1987), use polynomial fingerprints for randomized string matching. The Horner prefix recurrence screened in P186 is in this established fingerprint family.

Shi et al., [“Hash Kernels”](https://proceedings.mlr.press/v5/shi09a.html), AISTATS 2009, study hashing to compute kernels efficiently for data streams and sparse feature spaces, including string and graph applications. Király and Oberhauser, [“Kernels for Sequentially Ordered Data”](https://www.jmlr.org/papers/v20/16-314.html), JMLR 2019, give a general PSD-preserving sequentialization of domain kernels. Wu et al., [“Efficient Global String Kernel with Random Features: Beyond Counting Substructures”](https://doi.org/10.1145/3292500.3330923), KDD 2019, define PSD global string kernels with random string embeddings for linear classifiers.

These works occupy important components and adjacent sequence-kernel learning families. The targeted P186 screen found no evidence of exact complete-model equivalence between one of them and the proposed polynomial collision kernel. It also found no distinct learner, update property, or resource-matched theorem that would support registering the combination as K19. This is not a global novelty determination. See ROLLING_FINGERPRINT_SEQUENCE_KERNEL_SCREEN.md and P186.

## Scope and method

This investigation uses primary papers or publisher records for causal
sequence models, filters, predictive states, and memory-capacity questions
relevant to K0, K1, and K2, defined in candidates/K0/DERIVATION.md,
candidates/K1/DERIVATION.md, and candidates/K2/RESOURCE_BOUND.md. The
2026-12-04 review inspected accessible paper text for sequence-kernel-derived
recurrent networks, recurrent kernel machines,
recurrent kernel networks, sequential and signature kernels, kernel-ridge
recurrent memory, kernel memory networks, Average Attention Network, S4,
S4D/DSS, diagonal linear RNNs,
exponential smoothing, Mega, Linear Transformers, fast-weight formulations,
Mamba, RetNet, Mamba-2, DeltaNet, Gated Delta Networks, keyless attention,
interdomain kernel attention, global-context priority attention, and compact
key-value memory. The RWKV, GLA, Transformer, LSTM, and GRU entries were
checked against primary records or abstracts; their full texts were not
independently inspected in this pass.

This follow-up adds recursive-kernel formulations, recurrent kernel machines,
kernel-derived memory, sequence-kernel theory, and fixed-point parallel RNNs.
The current pass also checks orthogonal memory compression, online recurrent
Gaussian-process memory, context-conditioned state-space operators, and
portable input-gated LTI models. This remains a targeted search, not an
exhaustive literature or patent search. The K1 pass also checks predictive
state representations, conditional kernel embeddings, causal-state
equivalence, and predictive rate-distortion. This follow-up checks
positive-transition HMM filtering, recursive filter quantization, and
differentiable HMM learning for K7.

The current 2026-12-05 pass also reviews the global sequence-kernel generator
Spectral Mean Flows (NeurIPS 2025), including its product sequence kernel,
HMM-operator spectral factorization, and sequence-level MMD flow matching.
See `SPECTRAL_MEAN_FLOW_SCREEN.md` for its distinction from causal prediction.
This pass also inspects the primary 2026 EWS and Volterra-signature papers,
which establish learnable and kernel-weighted ordered path features,
respectively. Their equations and boundaries are documented in
`EWS_PRIOR_ART_SCREEN.md` and `VOLTERRA_SIGNATURE_PRIOR_ART_SCREEN.md`.
It also screens kernel analog forecasting for delay-embedded, partially
observed non-Markovian series; see
`KERNEL_ANALOG_FORECAST_PRIOR_ART_SCREEN.md`.
The streaming KAF formulation is also reviewed because it produces a
fixed-feature kernel forecaster with finite streaming statistics; see
`STREAMING_KERNEL_ANALOG_FORECAST_SCREEN.md`.

## Related work

| Work | Contribution and mechanism | Relation to K0 | Conflict |
| --- | --- | --- | --- |
| Vaswani et al., 2017, [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | Transformer with query-key-value self-attention and position-wise feed-forward layers. | K0 has no pairwise attention matrix or QKV projections. | Context only; not an exact K0 match. |
| Brown and Meyer, 1961, [The Fundamental Theorem of Exponential Smoothing](https://doi.org/10.1287/opre.9.5.673) | Formalizes recursive exponential smoothing with a constant smoothing coefficient. | With per-channel α = 1 − λ and mₜ = α ⊙ sₜ, K0 becomes mₜ = α ⊙ xₜ + (1 − α) ⊙ mₜ₋₁. K0's output differs only by an invertible per-channel scale. | Direct prior art for K0's core one-pole accumulation mechanism; decisively not a novel filter. |
| Lei, Jin, Barzilay, and Jaakkola, 2017, [Deriving Neural Architectures from Sequence and Graph Kernels](https://proceedings.mlr.press/v70/lei17a.html) | Derives recurrent neural modules from string and graph kernels; the sequence module uses decayed recurrent kernel-feature states and reports a learned constant-decay vector. | Its first-order state is c₁[t] = λ ⊙ c₁[t−1] + W⁽¹⁾xₜ. With n = 1, W⁽¹⁾ = I, and identity output activation, this is exactly K0's recurrence and channelwise decay organization. | Direct and decisive overlap: K0 is a restricted parameter case of a published sequence-kernel-derived neural module. The complete deep String Kernel NN is richer and is not identical to K0. |
| Hermans and Schrauwen, 2012, [Recurrent Kernel Machines: Computing with Infinite Echo State Networks](https://doi.org/10.1162/NECO_a_00200) | Extends reservoir computing's spatiotemporal kernel view to recursive kernels and recursive support vector machines. | Not K0's finite learned recurrence. It establishes prior art for recursively defined kernels over temporal input and reservoir-induced sequence features. | Relevant to any broad claim that recursive sequence kernels or kernelized recurrent computation are themselves new. |
| Al-Shedivat et al., 2017, [Learning Scalable Deep Kernels with Recurrent Structure](https://www.jmlr.org/papers/v18/16-498.html) | Defines closed-form recurrent Gaussian-process kernels that encode LSTM inductive biases (GP-LSTM) and develops scalable learning. | Not K0's deterministic state update. It connects recurrent neural dynamics and kernel methods at the sequence-model level. | Relevant to broad claims about introducing recurrent structure into sequence kernels; the GP model and K0 are not mathematically identical. |
| Liang, Wang, Li, Henao, and Carin, 2019, [Kernel-Based Approaches for Sequence Modeling: Connections to Neural Methods](https://proceedings.neurips.cc/paper/2019/hash/7e9e346dc5fd268b49bf418523af8679-Abstract.html) | Defines recurrent kernel machines (RKMs) for sequences. Its memory-cell form is `c_t = X̃ x_t + q_θ(c_{t−1})`, `h′_t = q_θ(c_t)`, followed by a learned readout. The paper imposes Mercer conditions on the kernel construction; its linear-kernel special case has static input/forget weights, while dynamic gates derive RKM-LSTM/CIFG. It also derives n-gram CNN, gated CNN, and RAN cases. | K0's scalar-decay recurrence is a restricted RKM memory-cell case when the recurrent input feedback is disabled and maps are matched; K0's diagonal vector decay is not claimed identical to the full RKM-LSTM. More broadly, the paper is direct prior art for finite recurrent state, recursively evaluated sequence kernels, and learned sequence prediction without token-indexed query-to-history retrieval. | Substantial mechanism-family overlap with the intended keyless kernel-sequence scope. This does not prove equivalence to every possible KSKBL core. Any future candidate needs an equation-level distinction from the RKM memory cell, kernel construction, feedback, and readout, plus a task-specific property not supplied by simply changing `q_θ`, gates, or projections. The authors report language-model perplexity on Penn Treebank and WikiText-2; their experiments were not reproduced here. |
| Chen, Jacob, and Mairal, 2019, [Recurrent Kernel Networks](https://proceedings.neurips.cc/paper_files/paper/2019/hash/d60743aab4b625940d39b3b51c3c6a78-Abstract.html) | Generalizes convolutional kernel networks to gappy sequence motifs. A recurrent dynamic program computes a learned finite-dimensional approximation to a relaxed substring kernel. | Not the K0 recurrence. It is direct prior art for learning sequence representations by kernel-derived recurrent computation. | High relevance to any proposed KSKBL mechanism that derives recurrence from subsequence, gap, motif, or kernel dynamic-programming structure. |
| Király and Oberhauser, 2019, [Kernels for Sequentially Ordered Data](https://www.jmlr.org/papers/v20/16-314.html) | Defines a framework for sequentializing kernels while preserving positive definiteness; its feature map uses ordered sample moments. Remark 4.10(i) gives a strict ordered-subsequence construction without first differences. | For K3's linear token feature, the degree-two strict-index feature is T = sum_(i<j) x_i tensor x_j. K3's full (s, T-T^T) state is exactly a fixed linear projection of the first two piecewise-linear path-signature levels; the K3 chunk law is Chen concatenation followed by the same projection. | Exact restricted-feature overlap for K3, not identity with the paper's full kernel or learning procedure. K3 is rejected as a novel core. The equation-level derivation is in candidates/K3/DERIVATION.md. |
| van Breugel and Worrell, 2006, [A Behavioural Pseudometric for Probabilistic Transition Systems](https://doi.org/10.1016/j.tcs.2006.05.021) | Defines behavioral pseudometrics for probabilistic transition systems and gives an approximation algorithm for finite systems. | K4's finite-horizon distance is the maximum of pullback TV distances over shared finite input continuations. This is a behavioral-distance construction; no exact identity with the paper's full coalgebraic metric is claimed. | Strong overlap at the semantic state-distance level. It is not a learned sequence model or KSKBL kernel. K4 is rejected as a core mechanism. |
| Bian and Abate, 2017, [On the Relationship between Bisimulation and Trace Equivalence in an Approximate Probabilistic Context](https://arxiv.org/abs/1701.04547) | Relates approximate probabilistic bisimulation to finite-horizon trace equivalence and gives tight total-variation bounds for bounded trace lengths. | K4 defines bounded continuation comparisons for deterministic shared input words and output laws. The settings and exact metrics differ, but both target preservation of finite-horizon behavior under state comparison. | Substantial adjacent prior art; K4's semantic objective is not a new sequence-learning mechanism. |
| Arrivault, Benielli, Denis, and Eyraud, 2016, [Sp2Learn: A Toolbox for the Spectral Learning of Weighted Automata](https://proceedings.mlr.press/v57/arrivault16.html) | Describes finite-rank Hankel representations, minimal weighted automata, symbol-transition recovery from a complete Hankel basis, and empirical SVD spectral learning. | K5's state (z(u)=\alpha^T A_u), update (z(ua)=z(u)A_a), and finite-rank sufficiency are the weighted-automaton realization described by the paper. | Direct overlap in the defining state/update principle. K5 is rejected; it also specifies no positive-definite kernel. |
| Quattoni, Carreras, and Gallé, 2017, [A Maximum Matching Algorithm for Basis Selection in Spectral Learning](https://proceedings.mlr.press/v54/quattoni17a.html) | Selects compact informative sub-blocks of sequence Hankel matrices to scale spectral learning. | Relevant to any K5 extension claiming a novel data-driven Hankel basis or low-rank sequence-state learner. | Direct prior art for algorithmic Hankel-basis selection; a new basis heuristic alone would need a distinct theorem or capability. |
| Song, Deng, and Cai, 2007, [Towards Automatic Measurement of Probabilistic Processes](https://www.cs.cmu.edu/~yuxin/publications/measure.pdf), QSIC 2007, pp. 50–59 | Defines a metric for finite probabilistic processes whose zero set is trace equivalence and computes the metric to a prescribed discount factor. | K6 compares continuation output behavior with a discounted sum of total-variation terms. Its deterministic-input endpoint-output setup is not asserted to be the same as the paper's full pCSP metric. | Directly relevant prior art for discounted probabilistic trace/process metrics; K6's behavioral-distance idea is not a new sequence-learning objective. |
| Banse, Abate, and Jungers, 2025, [Comparing Labeled Markov Chains: A Cantor-Kantorovich Approach](https://arxiv.org/abs/2511.18103) | Shows a Cantor-Kantorovich distance for labeled Markov chains as a discounted sum of finite-horizon total-variation distances and studies computation and approximation. | This directly overlaps K6's discounted finite-horizon behavior-comparison principle, though K6 uses deterministic input continuations and endpoint output laws. | Strong mathematical overlap at the behavioral-distance level. K6's exponential transform is a generic application of Schoenberg's theorem, not a learned sequence mechanism. Preprint status at review date. |
| Schoenberg, 1938, [Metric spaces and positive definite functions](https://doi.org/10.2307/1968644), *Annals of Mathematics* 39(4):811–841 | Establishes the general relationship between negative-type metric spaces and positive-definite functions, including exponential transforms. | Gives the standard mathematical basis for K6's claim that exponentiating a conditionally negative definite distance yields a positive-definite kernel. | General mathematical tool, not sequence-specific prior art; applying it does not by itself establish a novel architecture or learning rule. |
| Salvi, Cass, Foster, Lyons, and Yang, 2021, [The Signature Kernel Is the Solution of a Goursat PDE](https://doi.org/10.1137/20M1366794) | Develops a PDE characterization and numerical method for a positive-definite kernel on continuous sequential paths. | K0 is a finite-dimensional neural recurrence, not the signature kernel or its PDE solver. | Related sequence-kernel prior art; no exact K0 equivalence asserted. |
| Iatropoulos, Brea, and Gerstner, 2022, [Kernel Memory Networks: A Unifying Framework for Memory Modeling](https://proceedings.neurips.cc/paper_files/paper/2022/hash/e55d081280e79e714debf2902e18eb69-Abstract-Conference.html) | Derives feed-forward and recurrent memory models from kernel classification or interpolation with minimum weight norm; includes Hopfield-type and Kanerva memory models as special cases. | Not K0's additive causal filter. It is relevant if a future KSKBL candidate is framed as kernel-based associative memory or pattern storage. | Substantial adjacent prior art for kernel-derived recurrent memory and associative retrieval; no exact K0 equivalence asserted. |
| Zhang, Xiong, and Su, 2018, [Accelerating Neural Transformer via an Average Attention Network](https://arxiv.org/abs/1805.00631) | A causal average layer and gating layer replace decoder self-attention. | Uniform cumulative average is the normalized boundary case of a cumulative-sum accumulator. | Strong overlap for the λ = 1 normalized special case; this variant is not the implemented λ < 1 recurrence. |
| Katharopoulos et al., 2020, [Transformers are RNNs](https://proceedings.mlr.press/v119/katharopoulos20a.html) | Kernel feature maps and associativity express linear attention as recurrent feature statistics. | K0 is a narrower diagonal recurrence, not the paper's query-key-value kernel attention. | Related recurrence family; no exact architectural identity asserted. |
| Schlag, Irie, and Schmidhuber, 2021, [Linear Transformers Are Secretly Fast Weight Programmers](https://proceedings.mlr.press/v139/schlag21a.html) | Relates linearized attention to fast-weight memories updated by additive outer products. | K0 has no matrix-valued fast-weight state, but a future kernel-feature accumulator could enter this established family. | Relevant to screening fixed-state kernel and outer-product proposals; not an exact K0 match. |
| Hochreiter and Schmidhuber, 1997, [Long Short-Term Memory](https://doi.org/10.1162/NECO.1997.9.8.1735) | Gated memory cell designed to support long-range gradient flow. | K0 has one fixed per-channel linear decay and no input, forget, or output gates. | Broad recurrent-memory prior art; not an exact match. |
| Cho et al., 2014, [Learning Phrase Representations using RNN Encoder-Decoder](https://arxiv.org/abs/1406.1078); Chung et al., 2014, [Empirical Evaluation of Gated Recurrent Neural Networks](https://arxiv.org/abs/1412.3555) | Encoder-decoder recurrence and empirical evaluation of gated recurrent units. | K0 has a linear, input-independent transition, without GRU reset/update gates. | Broad recurrent prior art; not an exact GRU match. |
| Gu, Goel, and Ré, 2021, [Efficiently Modeling Long Sequences with Structured State Spaces](https://arxiv.org/abs/2111.00396) | Structured state-space parameterization and efficient long convolution computation. | K0 is exactly a first-order diagonal discrete LTI state-space system with A = diag(λ), B = I, C = I, D = 0. | Substantive exact overlap at the mathematical model-family level; decisive for rejecting K0 as a new core. |
| Gupta, Mehta, and Berant, 2022, [Simplifying and Understanding State Space Models with Diagonal Linear RNNs](https://arxiv.org/abs/2212.00768) | Defines diagonal linear recurrent sequence models and analyzes their relation to state-space models and expressivity. | K0 is a bank of independent real diagonal recurrences with fixed input and output maps; identity maps recover its update exactly. | Exact recurrence-family overlap, although K0 is a narrower parameter choice and not the full DLR architecture. |
| Gu, Gupta, Goel, and Ré, 2022, [On the Parameterization and Initialization of Diagonal State Space Models](https://arxiv.org/abs/2206.11893) | Studies diagonal state-space parameterizations and initialization; introduces S4D. | The diagonal transition and exponential-kernel view contain K0's transition as a one-real-mode-per-channel special case. | Strong family-level prior art; S4D includes richer modes, parameterizations, and layer construction than K0. |
| Peng et al., 2023, [RWKV: Reinventing RNNs for the Transformer Era](https://aclanthology.org/2023.findings-emnlp.936/) | Recurrent formulation of a linear-attention-inspired architecture with parallelizable training. DOI: 10.18653/v1/2023.findings-emnlp.936. | K0 does not reproduce RWKV's receptance, key, value, time-mixing, or channel-mixing mechanism. | Related efficient recurrence; not an exact match. |
| Ma et al., 2023 (2022 preprint), [Mega: Moving Average Equipped Gated Attention](https://openreview.net/pdf?id=qNLe3iq2El) | ICLR 2023 architecture that combines a multidimensional damped exponential moving average with gated attention. | Both use exponentially weighted causal histories; Mega's moving-average component is related, while the complete gated-attention architecture is not equivalent to K0. | Directly relevant prior use of EMA-style history in sequence modeling; no claim that K0 reproduces full Mega. |
| Sun et al., 2023, [Retentive Network](https://arxiv.org/abs/2307.08621) | Retention mechanism with parallel, recurrent, and chunkwise forms. | Both use decayed causal state aggregation, but K0 lacks RetNet's projections, value-key products, multi-head structure, and normalization. | Meaningful mechanism-level proximity; no claim of equivalence to full RetNet. |
| Gu and Dao, 2023, [Mamba](https://arxiv.org/abs/2312.00752) | Makes state-space parameters input-dependent to selectively propagate or forget information, with a hardware-aware recurrent algorithm. | K0 uses constant diagonal transitions and has no selective parameter generation. | A new input-conditioned transition or gate would need a substantive distinction from this selective-SSM family, not only a different scalar gate. |
| Yang et al., 2023, [Gated Linear Attention Transformers](https://arxiv.org/abs/2312.06635) | Data-dependent gates and a hardware-aware linear-attention training algorithm. | K0 has no key-value matrix state, data-dependent gates, or chunk algorithm. | Related efficient causal aggregation; not an exact match. |
| Dao and Gu, 2024, [Transformers are SSMs: Structured State Space Duality](https://arxiv.org/abs/2405.21060) | Derives connections between SSMs and attention through structured semiseparable matrices; introduces Mamba-2. | K0 lies in the simple diagonal SSM family, not the paper's Mamba-2 architecture. | Reinforces that recurrence/attention equivalence must be examined mathematically. |
| Aakash Lahoti, Kevin Y. Li, Berlin Chen, Caitlin Wang, Aviv Bick, J. Zico Kolter, Tri Dao, and Albert Gu, 2026, [Mamba-3: Improved Sequence Modeling using State Space Principles](https://arxiv.org/abs/2603.15569), ICLR 2026 | Adds exponential-trapezoidal discretization with previous/current-input writes, complex-valued SSM states equivalent to data-dependent rotations, and rank-R MIMO state updates. The paper derives recurrent and chunked/SSD computations. | Component-level prior art for selective decayed recurrences with a two-endpoint input write, rotation-based state evolution, finite recurrent matrix state, MIMO updates, and recurrent/chunked computation. Relevant to rejected K9 and other fixed-state recurrence directions, but no equation establishes equivalence to a KSKBL Mercer sequence kernel or kernel-dependent learning rule. The exact SSD expression weights historical values through C/Q–B/K interactions, so this SSM mixer fails the repository's strict function-level Keyless gate even though recurrent inference does not materialize a token-indexed K cache. This is not complete-model equivalence to standard softmax attention. | Full arXiv HTML inspected, including §§2.2–3.4, Propositions 1–4, and MIMO recurrence/chunk equations. Experiments and code were not reproduced. See `MAMBA3_PRIOR_ART_SCREEN.md`. |
| Yang et al., 2024, [Parallelizing Linear Transformers with the Delta Rule](https://arxiv.org/abs/2406.06484) | Delta-rule memory updates and sequence-parallel training for DeltaNet. | K0 has no key-conditioned correction or delta-rule update. | Adjacent fixed-state linear-time work; not an exact match. |
| Yang, Kautz, and Hatamizadeh, 2025, [Gated Delta Networks](https://arxiv.org/abs/2412.06464) | ICLR 2025 paper combining adaptive decay gating and delta-rule memory updates; first arXiv version appeared in 2024. | K0 uses only constant decay and an additive input; it has no delta update or content-dependent gate. | Adjacent mechanism; no exact equivalence asserted. |
| Haowei Chen, Yichen Wang, and Congfu Xu, 2026, [Kernel Ridge Attention: Nonlinear Memory with Selective Forgetting](https://arxiv.org/abs/2611.23896) | arXiv:2611.23896v1, posted 2026-11-18. Uses learned finite Fourier features, content-dependent OU forgetting, a covariance-guided recursive ridge write, and an exact product content-time kernel interpretation. Its block covariance maps are Riccati maps; coefficient maps are affine and have explicit adjoints. | Direct prior art for recurrent kernel ridge regression, covariance-guided writes, selective forgetting, product temporal kernels, recurrent/dual ridge equivalence, and associative block computation. Its recurrent primal has fixed \(\Theta,P\) state and no explicit token-key table, but its exact dual function is query-to-key kernel regression over past values. Under the repository's full, function-level operational rule, it does not pass the Keyless criterion; this is not a claim that it materializes the dual Gram at inference. Not complete-model equivalent to an unspecified KSKBL core. | Full arXiv HTML, Sections 2–5 and Appendices A–E, inspected equation by equation. Reported experiments use one model seed and were not reproduced. The source reports a 31.77 ms eight-GPU step and 1.03M tokens/s versus 27.97 ms and 1.17M for Gated DeltaNet; these are source-reported, configuration-specific results. The paper cites Särkkä and García-Fernández (2019/2021) for associative filtering maps. See `KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`. |
| Särkkä and García-Fernández, 2021, [Temporal Parallelization of Bayesian Smoothers](https://doi.org/10.1109/TAC.2020.2976316) (2019 preprint: [arXiv:1905.13002](https://arxiv.org/abs/1905.13002)) | Defines associative operators for Bayesian filtering and smoothing and formulates their evaluation as all-prefix-sums operations; the journal version appeared in *IEEE Transactions on Automatic Control* 66(1), 299–306. | Not a sequence-kernel learner or a K0 recurrence. KRA explicitly cites this filtering framework for composition of its Riccati covariance maps. | Establishes the generic associative filtering/scan principle. It does not establish full equation-level equivalence to KRA or any KSKBL core; KRA-specific block statistics and joint adjoints require separate comparison. |

## Extended screening: recurrent kernels and adjacent models

Pfaff, Kurz, and Hanebeck, [*Multimodal Circular Filtering Using Fourier
Series*](https://publikationen.bibliothek.kit.edu/1000051023), Fusion 2015,
711–718, use finite Fourier coefficients of the square-root density for
recursive circular filtering. This is direct prior art for K15's circular
Fourier-filter direction; it is not a claim that their square-root state is
the same as K15's raw moment vector. The primary paper was inspected and
its results were not reproduced. See `candidates/K15/DERIVATION.md`.

These works do not all implement the K0 recurrence. They constrain broader
claims about kernel-based sequence learning, recurrent memory, or parallel
state updates.

| Work | Mathematical mechanism | K0 relation and design implication |
| --- | --- | --- |
| Gao and Xu, 2026, [Keyless Attention: Value-Space Routing and Value-Only Caching for Efficient Transformers](https://arxiv.org/abs/2606.21848) | Computes query-to-cached-value logits \(XW^QW^R(XW^V)^\top\). Its single-head theorem matches standard-attention logits for square full-rank \(W^V\) using \(\widetilde W^Q=W^Q(W^K)^\top(W^V)^{-\top}\). For each multi-head \(h\), exact logit matching requires full column rank of \(W_h^V\) and \(\mathrm{col}(\Omega_h^\top)\subseteq\mathrm{col}(W_h^V)\), where \(\Omega_h=W_h^Q(W_h^K)^\top\). | Direct prior art for key-projection removal and value-space routing. Query-to-cached-value matching remains address-based retrieval under the KSKBL definition; this is not a keyless recurrent sequence core. The theorem is conditional and is not a KSKBL equivalence claim. Full arXiv v3 text inspected; results not reproduced. |
| Xiang Long, Chuang Gan, Gerard de Melo, Xiao Liu, Yandong Li, Fu Li, and Shilei Wen, 2018, [Multimodal Keyless Attention Fusion for Video Classification](https://doi.org/10.1609/AAAI.V32I1.12319), AAAI 2018, 7202–7209 | Scores each bidirectional LSTM annotation, normalizes scores over time with softmax, then forms a weighted video representation. | Direct prior art for the term and annotation-wise weighted pooling. Its contextual encoder is bidirectional and the task is sequence-level classification; it is not a causal streaming state operator. Official proceedings PDF and equations inspected; results not reproduced. |
| Zhangdaihong Liu, Xuan Wu, Yang Yang, and David A. Clifton, 2024, [DuKA: A Dual-Keyless-Attention Model for Multi-Modality EHR Data Fusion and Organ Failure Prediction](https://doi.org/10.1109/TBME.2023.3331305), IEEE Transactions on Biomedical Engineering 71(4):1247–1256 | Computes \(h_i=f(e_i)\), \(\alpha_i=\exp(h_i)/\sum_j\exp(h_j)\), and \(z=\sum_i\alpha_i e_i\), then repeats the operation hierarchically over modalities. | Prior art for query-free item scoring and hierarchical weighted pooling. The paper pools codes/modalities from a visit, with contextualized embeddings; it does not define the same causal recurrent update as KSKBL. Author-hosted published PDF and equations inspected; results not reproduced. |
| Maxim Milakov and Natalia Gimelshein, 2018, [Online normalizer calculation for softmax](https://arxiv.org/abs/1805.02867) | Maintains a running maximum \(m_j\) and stable normalizer \(d_j=e^{m_{j-1}-m_j}d_{j-1}+e^{x_j-m_j}\); its paper also defines an associative parallel combine rule for these statistics. | Prior art for stable online softmax normalization. Extending the normalizer with a weighted-value numerator is the standard online-softmax/attention accumulation used by later tiled attention; it is an evaluation schedule for weighted pooling, not a distinct sequence-learning mechanism. Full arXiv v2 text inspected; results not reproduced. |
| Tri Dao, Daniel Y. Fu, Stefano Ermon, Atri Rudra, and Christopher Ré, 2022, [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135) | Computes exact softmax attention with tiled online normalization and weighted-value accumulation, avoiding materialization of the full attention matrix. | Prior art for combining online softmax statistics with weighted values. A causal online implementation of an itemwise softmax pool cannot claim its stable accumulation or chunk-combine arithmetic as a new sequence operator. Full arXiv v2 text inspected; results not reproduced. |
| Kiyohara et al., 2026, [Interdomain Attention: Beyond Token-Level Key-Value Memory](https://arxiv.org/abs/2605.24330) | Maps query and key kernel features into an interdomain space, compresses key features and values through SSM recurrences, and reads recurrent memory with query features. | Not K0; it retains query-conditioned kernel attention and SSM-backed memory. It is highly relevant prior art for candidates combining kernel features, fixed recurrent state, and query-conditioned retrieval. arXiv v2 full text inspected; results not independently reproduced. |
| Zhaodong Guo and Haoyun Feng, 2026, [HiPPO Functional Memory: Coordinate-Queryable Attention for Irregular Time Series](https://arxiv.org/abs/2611.28465) | Smooths shifted-Legendre time features with a positive-semidefinite kernel, writes observed values into a fixed-rank functional state through a Gram solve, and reads at requested coordinates. The complete encoder adds masked query-key self-attention before the write. | The functional-memory component is a kernel-dependent history operator that does not retrieve by token address, so it is direct mechanism-level prior art for that Keyless subset. The full encoder is not Keyless under this repository's criterion, and the inspected equations do not provide an exact append recurrence for support-normalized time coordinates. Full arXiv HTML inspected; results not reproduced. |
| Mengqi Li, Wensheng Lin, Jinshuai Yang, and Lixin Li, 2026, [FRACTAL: SSM with Fractional Recurrent Architecture for Computational Temporal Analysis of Long Sequences](https://arxiv.org/abs/2605.08833v1), ICML 2026, PMLR 306 | Defines a normalized power-law singular measure over continuous history, derives Jacobi/HiPPO projection dynamics, relaxes the LTV system to an LTI SSM, diagonalizes its state matrix, and uses a multi-scale fractional filter bank with parallel scan. | Direct prior art for fractional-measure recurrent memory, Jacobi/HiPPO state projections, and a finite diagonal-mode implementation. The unaugmented real scalar LTI filter intersects K9's general fixed-readout mode family under matched rates and coefficients; this is not full-model equivalence. The state computation is operationally Keyless. The finite projection coordinates can be viewed as a feature map, but the paper does not formulate a Mercer sequence-history kernel as its learning mechanism; this screen leaves formal Kernel-Based eligibility unresolved. Full official arXiv v1 equations were inspected. Eq. (8) and Appendix F Eq. (47) define different operators; the Eq. (48) ordinary weighted inner products diverge for alpha > 0; the polynomial-degree proof does not establish triangularity; and the main-text ZOH input coefficient has the opposite sign from Appendix H Eq. (59). These issues are scoped to v1 and do not establish that a corrected formulation is impossible; the implementation and results were not reproduced. See `FRACTAL_PRIOR_ART_AUDIT.md` and P152. |
| Ben Khaled and Monticolo, 2025/2026, [Contextual Priority Attention Enables Linear Time Sequence Modeling in Transformers](https://doi.org/10.1038/s41598-025-32639-x) | Forms a global context vector, scores each token against that context, applies sparsemax or top-k selection, and aggregates selected value projections. | Not a causal fixed-state recurrence. It is prior art for global-context-driven token prioritization and sparse sequence aggregation; an equivalent global summary plus local priority design is not a distinct principle. Publisher full text inspected. |
| Zhang and Cai, 2022, [Linearizing Transformer with Key-Value Memory](https://aclanthology.org/2022.emnlp-main.24/) | MemSizer projects source sequences into compact representations and uses input-independent parametric memory keys for recurrent-style generation. | Not K0 and it still uses a query/key/value memory formulation. It is prior art for learned compact memory and recurrent generation; replacing explicit token keys with fixed memory keys is not a new general direction. ACL Anthology record inspected. |
| Pandey et al., 2022, [Recurrent Restricted Kernel Machines for Time-series Forecasting](https://www.esann.org/sites/default/files/proceedings/2022/ES2022-120.pdf) | Extends restricted kernel machines with temporal correlations among latent variables and forecasts through latent dynamics. | Not K0's input-driven state recurrence. It is prior art for kernel-based sequence forecasting and temporal latent-variable dynamics. |
| Amin, Marks, and Weinstein, 2025, [Biological Sequence Kernels with Guaranteed Flexibility](https://www.jmlr.org/papers/v26/23-0455.html) | Analyzes hand-crafted and deep kernels on biological sequence spaces and develops kernels with universality and characteristicness guarantees while retaining domain-specific inductive bias. | Not a recurrent neural architecture or K0's filter. It is relevant to sequence-kernel objectives and guarantees; any such claim needs a precisely defined kernel and comparison. |
| Movahedi et al., 2025, [Fixed-Point RNNs: Interpolating from Diagonal to Dense](https://openreview.net/forum?id=KT8y9pFgJE) | Represents dense linear RNNs as fixed points of parallelizable diagonal linear RNNs, trading iteration count against recurrent expressivity. | Not K0's update. It is relevant to claims of new parallel training or additional state-mixing expressivity derived from diagonal recurrence. |
| Wenlong Chen, Naoki Kiyohara, Harrison Bo Hua Zhu, Jacob Curran-Sebastian, Samir Bhatt, and Yingzhen Li, 2025, [Recurrent Memory for Online Interdomain Gaussian Processes](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c402501846f9fe03e2cac015b3f0e6b1-Abstract-Conference.html) | Interprets time-varying HiPPO projections as interdomain GP inducing variables. It derives recurrent cross-covariance and inducing-covariance updates, and uses an online variational objective to transfer posterior information across changing inducing bases. | Direct prior art for recurrent kernel-functional statistics and causal history memory. In the temporal online setting, equation-level review indicates it meets the broad operational Keyless, Sequence, Kernel-Based, and Learning predicates: the GP kernel is over process/time inputs, while explicit causal HiPPO functionals of latent history and their kernel covariances drive posterior updates and prediction. The paper does not define a pairwise kernel over observed complete histories or an arbitrary observed-prefix feature lift; this scopes, but does not erase, the broad prior-art overlap. It is an online variational GP, not complete-model equivalence to an unspecified neural KSKBL. Dense posterior covariance storage is O(M^2); Appendix E Algorithm 2 as typeset appears to omit inverse factors required by its main-text Gaussian definition. The source reports the direct covariance ODE as empirically less stable than RFF (not reproduced); see the full audit for both equation caveats. |
| Karami, Pascanu, and Mirrokni, 2025, [Lattice: Learning to Efficiently Compress the Memory](https://arxiv.org/abs/2504.05646) | Formulates K-V cache compression as online optimization and derives state- and input-dependent memory updates. Its orthogonal update writes components orthogonal to each memory slot's current state, and the paper develops chunkwise parallelization. | Not K0's update. It directly constrains proposals based on orthogonalized writes, novelty residuals, low-rank memory compression, or chunk-parallel updates. The arXiv v2 full text was inspected; results were not reproduced. |
| Gwak, Erichson, and Park, 2026, [Recovering Selectivity with LTI State Space Operators for Portable Long-Context Inference](https://openreview.net/pdf?id=sUzfGWAzOy) | Adds input-dependent sigmoid modulators around an LTI state-space core to recover selective behavior using standard operators. Published in the ICML 2026 AdaptFM workshop. | Not K0's recurrence. This is direct prior art against presenting an LTI recurrence plus lightweight input/output gates as a distinct sequence mechanism. The primary PDF was reviewed in the prior pass; automated retrieval was blocked on the current recheck, so record-level details should be verified by a human before publication. |
| Omer, Wong, and Zhao, 2026, [MaRK: Markov-adapted Recurrent Kernels for Dynamic Operator Conditioning in State Space Models](https://arxiv.org/abs/2610.09092) | Maps context into bounded changes to a frozen SSM's A, B, C, D, and discretization parameters, yielding context-indexed Markov parameter sequences. The arXiv record identifies a NeurIPS 2026 venue. | Not K0's task or architecture. It constrains proposals that condition or adapt the recurrent operator and its temporal kernel from context. The primary arXiv abstract was inspected; the preprint and experiments were not independently reproduced. |

## Predictive-state, conditional-embedding, and bounded-memory prior art

These works are directly relevant to K1. They do not establish that the
complete KSKBL project or K0 is identical to any of them. They do establish
that predictive state, RKHS conditional state, and predictive-memory
compression are occupied mathematical ideas.

| Work | Contribution and mathematical mechanism | Relation to K1 | Conflict |
| --- | --- | --- | --- |
| Littman, Sutton, and Singh, 2001, [Predictive Representations of State](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html) | Represents state by predictions of future observable tests conditioned on history; sufficient predictions can be updated recursively. | K1-C defines state through future-law equivalence; K1-A stores future predictions. | Direct prior art for predictive-state representation and recursive prediction. K1-C is not a new representation. |
| Song, Huang, Smola, and Fukumizu, 2009, [Hilbert Space Embeddings of Conditional Distributions with Applications to Dynamical Systems](https://icml.cc/2009/papers/538.pdf) | Defines a conditional RKHS embedding operator, commonly written \(W_{Y\mid X}=C_{YX}C_{XX}^{-1}\), and uses conditional embeddings as belief states for dynamical systems. | K1-A uses an RKHS representation of a history-conditioned future law. | Direct prior art for conditional kernel embeddings as state in sequential dynamics. The K1 marginal future embedding is narrower and does not define its own update. |
| Shalizi and Crutchfield, 2001, [Computational Mechanics: Pattern and Prediction, Structure and Simplicity](https://doi.org/10.1023/A:1010388907793) | Defines causal states as equivalence classes of histories with identical predictive future laws and establishes minimal predictive representation properties. | K1-C uses the same all-finite-futures equivalence relation. | Direct representational overlap; K1-C is retained as a definition and rejected as a new mechanism. |
| Boots, Gordon, and Gretton, 2013, [Hilbert Space Embeddings of Predictive State Representations](https://proceedings.mlr.press/r11/boots13a.html) | Defines a PSR state as a conditional embedding operator over future observation and action tests and updates it through kernel Bayes' rule. | K1-A's characteristic-kernel embedding of the future law is a restricted view of this predictive-kernel-state principle. | Substantial core overlap. HSE-PSR already supplies a conditional state and update rule; no K1-specific update was derived. |
| Downey et al., 2017, [Predictive State Recurrent Neural Networks](https://proceedings.neurips.cc/paper_files/paper/2017/hash/2bb0502c80b7432eee4c5847a5fd077b-Abstract.html) | Defines state as conditional expectations of features of future observations; presents kernel-embedding PSR filtering and a bilinear neural update. | K1-A's future-feature mean is the same representational construction at a finite feature/block choice. | Direct prior art for learned neural predictive states and recurrent updates. A different feature map or normalization alone would not distinguish K1. |
| Amir et al., 2023, [Neural Injective Functions for Multisets, Measures and Graphs via a Finite Witness Theorem](https://proceedings.neurips.cc/paper_files/paper/2023/hash/84b686f7cc7b7751e9aaac0da74f755a-Abstract-Conference.html), NeurIPS 36, DOI: [10.52202/075280-1845](https://doi.org/10.52202/075280-1845) | Proves a finite-witness theorem for reducing suitable analytic families of equality constraints to finitely many witnesses, and uses it to establish injective moment maps for measures and multisets. | This theorem is the mathematical tool Wieck-Sosa and Shalizi cite for their almost-sure \(2p+1\)-witness predictive-state embedding. It is not itself a sequence model or kernel-based recurrent learner. | Direct prior art for the finite-witness argument and embedding-count tool; no sequential state-update or KSKBL-operator equivalence is claimed. |
| Michael Wieck-Sosa and Cosma Rohilla Shalizi, 2026, [Generative Sequence Modeling for Infinite Memory Processes via Predictive States](https://arxiv.org/abs/2609.38524v4), arXiv:2609.38524v4 (revised 2026-11-17) | Models \(X_{t+1}=G(\varepsilon_{t+1},S_t)\) with recursively updated, one-step predictively sufficient states. Theorem 1 derives all-future sufficiency; Theorems 2–3 identify a state space of Hausdorff dimension \(p\) and its next-observation law using \(k\geq2p+1\) random Fourier witness functions of a finite future block under compact-semialgebraic, injectivity, and analytic-extension assumptions. An RNN estimates conditional witness expectations and an MDN estimates the next-observation density. | Strong prior art for infinite-memory predictive states and keyless recurrent prediction. Although the authors frame the random features as witnesses rather than kernel approximations, their finite map induces a rank-\(k\) positive-definite kernel on future blocks and a kernel on histories through conditional feature means. Under the project's equivalent-feature-map criterion, this is substantial kernel-feature-state overlap. Injectivity implies an abstract conjugate transition, but the estimator uses an RNN and does not compute that map. The work is not a complete-model equivalence to an unspecified KSKBL candidate. | Full arXiv v4 HTML inspected for Eqs. 3–17, Theorems 1–5, Sections 2.1–2.4, and the experiment setup. Amir et al.'s cited finite-witness theorem was separately checked in the NeurIPS 2023 proceedings. The induced-kernel and conjugate-update relations are independent algebraic inferences; the convergence assumptions, model scope, and estimator were reviewed. Experiments and code were not reproduced. |
| Still, 2014, [Information Bottleneck Approach to Predictive Inference](https://doi.org/10.3390/e16020968) | Uses an information bottleneck to compress the past while preserving information about the future; discusses recursive predictive filtering. | K1-B's memory-versus-prediction objective is the past-future information bottleneck, including its recursive direction. | Direct prior art for the stated objective and recursive compression problem. |
| Hahn and Futrell, 2019, [Estimating Predictive Rate-Distortion Curves via Neural Variational Inference](https://doi.org/10.3390/e21070640) | Defines predictive rate-distortion between information retained from the past and prediction of the future, and estimates it with neural encoders and predictors. | K1-B's objective is predictive rate-distortion under a different notation. | Exact objective-level overlap. Any new work must contribute beyond the objective and define a new update/resource theorem. |
| Marzen and Crutchfield, 2016, [Predictive Rate-Distortion for Infinite-Order Markov Processes](https://doi.org/10.1007/s10955-016-1520-1) | Reformulates predictive rate-distortion through forward- and reverse-time causal states for finite- and infinite-order processes. | K1-B uses the same predictive compression target. | Relevant prior art; publisher abstract inspected, full text unavailable in this pass. |
| Tamás and Csáji, 2024, [Recursive Estimation of Conditional Kernel Mean Embeddings](https://www.jmlr.org/papers/v25/23-0168.html) | Gives a recursive estimator for the conditional kernel mean map with weak and strong consistency results. | K1-A concerns a recursive history-conditioned kernel mean state. | Adjacent prior art on recursive conditional embeddings. It is not asserted to be identical to a learned sequence architecture. |

## Finite-state prediction and recursive-memory capacity

These works are relevant to K2's finite-state predictive-law packing bound
and to KSKBL's fixed-state sequence objectives.
K2 is only the elementary fixed-horizon total-variation packing argument
recorded in `candidates/K2/RESOURCE_BOUND.md`; none of these sources is
claimed to be fully equivalent to that short proposition, and the proposition
is not treated as a new algorithm.

| Work | Contribution and mathematical mechanism | Relation to K2 and KSKBL | Conflict and access |
| --- | --- | --- | --- |
| Feder, Merhav, and Gutman, 1992, [Universal Prediction of Individual Sequences](https://doi.org/10.1109/18.144706) | Defines finite-state predictability and proves universal sequential schemes attain it. | Establishes finite-state prediction as a resource-limited prediction problem. | Broad prior art; publisher abstract and primary author-hosted paper record inspected, not a TV-packing theorem. |
| Meron and Feder, 2004, [Finite-Memory Universal Prediction of Individual Sequences](https://doi.org/10.1109/TIT.2004.830749) | Bounds asymptotic regret for deterministic or randomized finite-state predictors as a function of state count, under several losses and comparison classes. | Direct prior art for state-count versus predictive-performance analysis. | Not the same fixed-horizon worst-case TV statement. The DOI full-text endpoint was robot-blocked; the Tel Aviv University author-affiliated record confirmed metadata and abstract, and an academic repository exposed paper text. The full proof was not independently checked in this pass. |
| Dar and Feder, 2014, [Finite-Memory Prediction as Well as the Empirical Mean](https://doi.org/10.1109/TIT.2014.2325819) | Studies state-count versus least-squares regret for continuous individual sequences; analyzes exponential-decaying-memory finite-state machines and a matching asymptotic rate. | Relevant to finite memory and prediction error, including decay-based state machines. | Different loss, process model, and bound from K2. Author-affiliated abstract/record inspected; full primary text was not audited in this pass. |
| Robert Jenkinson Alvarez, 2026, [Prediction Is Not a Sufficient Memory State](https://arxiv.org/abs/2610.13881) | arXiv:2610.13881v1, submitted 2026-10-09. For exact cumulative ridge learning it derives a minimum continuous state dimension of `dp + d(d+1)/2`, with the symmetric-matrix term still necessary on zero-label histories. It classifies finite continuous closure for smooth convex residual losses on unrestricted real feature/label domains, gives a bounded logistic obstruction and a task-specific randomized finite-bit average-risk law for one-update ridge prediction. For normalized attention with a strictly positive query-key score function `kappa`, Proposition 7 identifies `(B_h,Z_h)` as continuation evidence; Theorem 8 gives exact dimension `r_kappa(p+1)` for finite score-section span and no finite continuous state for infinite span under its assumptions. The theorem statement does not require `kappa` to be a Mercer positive-definite kernel. Its exponential-dot-product attention special case is positive definite on the common real domain; for an open query domain and distinct real keys, the exact state dimension at length `N` is `N(d+p)`. | Direct prior art for continuation-sufficient memory, specific state-capacity theorems, and kernel-attention evidence. It is not the same as K2's arbitrary-family, fixed-horizon worst-case total-variation packing inequality. Its query-to-key/value attention family is not a KSKBL Keyless core under this repository's operational definition. The invariance-of-domain argument also narrows the fixed-state characteristicness note; that application is not a new dimension-bound technique. | Official arXiv HTML v1 inspected in relevant sections 1–9 and Appendices A, C, E, F, and G; equations and theorem assumptions in the cited scopes were checked, but results were not independently reproduced. The paper itself states no trained-model gain. Preprint; peer-review status was not verified. |
| Pengbin Feng and Chunlei Meng, 2026, [Recursive Memory for Prediction and Generation](https://arxiv.org/abs/2611.13760) | arXiv:2611.13760v1, submitted 2026-11-10. Distinguishes future-event queries from recursive generation; uses a predictor-quantization converse and KL chain rule, with finite-state bounds for positive hidden Markov sources and moving-window statistics. | Very close to the distinction between answering a current horizon and retaining enough state for successive updates or generated tokens. | The paper's source- and loss-specific KL bounds are not identical to K2's generic one-shot TV packing inequality. Abstract, introduction, and the finite-recursive-prediction and predictor-quantization theorem statements were inspected. Preprint; not independently reproduced or peer-reviewed here. |
| Yan Zhou, 2026, [The Impossibility Triangle of Long-Context Modeling](https://arxiv.org/abs/2605.05066v1), v1 withdrawn in v2 | Proposes an online sequence processor abstraction and an information-theoretic bound for recalling independent uniform key-value pairs from a compact state. The arXiv v2 withdrawal note explicitly identifies an omitted query-key conditioning step and an insufficient denominator-positivity condition in the v1 main proof. | Relevant task-capacity prior art for KSKBL's fixed-state and high-recall goals; not a kernel mechanism or sequence architecture. A conditional-Fano re-derivation gives a scoped finite-state bound for the stated recall task. | Do not cite the withdrawn theorem or its architecture taxonomy as established. The derivation and proof defects are recorded in `LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md`; experiments were not reproduced. |
| John C. Duchi, n.d., [Introductory Lectures on Stochastic Optimization](https://web.stanford.edu/~jduchi/PCMIConvex/Duchi16.pdf#page=79) | Appendix A.3, Proposition A.3.2 states Pinsker's inequality, `TV(P,Q)^2 <= D_KL(P||Q) / 2`, and provides a proof. | Supplies the standard divergence-to-TV inequality used in the log-loss corollary in K2's resource-bound note. | General probability inequality, not sequence-model prior art or a KSKBL contribution. The author-hosted notes provide the checked statement and proof; no publication year is specified in the inspected document. |
| Yuheng Song, 2026, [The Cost of Long Memory: State, Context, and Stability Complexity in Sequence Models](https://arxiv.org/abs/2610.08816v2) | arXiv:2610.08816v2, revised 2026-11-25. Theorem 1 gives matching root-exponential excess forecast-risk bounds and `r = Theta(log^2(1 / tau))` state complexity for a stable regular-spectrum stationary forecasting model with algebraic predictive memory and finite-context linear-state filters; Appendix B.9 extends the exponent to a stated analytic algebraic Laplace-mixture class. The paper also analyzes fractional-memory and contraction constraints. | Direct target-specific prior art for K9: its zero-based lag `w_l = (1 + l)^(-alpha)` aligns with the paper's one-based canonical target `a_j = j^(-alpha)` after shifting the lag index, for `alpha > 1`. This is a theorem about forecast risk in the specified process and linear-state class, not K9's cross-entropy learning rule, Mercer-kernel construction, or arbitrary input sequences. It is not a general finite-bit encoder result and does not imply K2's generic proposition. | Official v2 abstract, Theorem 1, relevant resource definitions, Appendix B.9, and limitations inspected. The arXiv version is a preprint; publication status was not checked. Proof and reported experiments were not independently reproduced. |

## Assessment

K0 follows directly from the elementary state-space recurrence

    s_t = A s_(t-1) + B x_t,  y_t = C s_t + D x_t

by choosing A = diag(λ), B = I, C = I, D = 0. It is also an invertibly
rescaled, per-channel simple exponential smoother and a restricted diagonal
linear RNN. More directly, it is a restricted n = 1 instance of the
sequence-kernel-derived recurrent module of Lei et al. (2017). When K0's decay
is tied across channels, its recurrence also lies in the linear memory-update
subcase of the recurrent kernel machine of Liang et al. (2019). These are
mathematical relationships, not merely surface similarities. The
cumulative-average boundary additionally overlaps with the Average Attention
Network's causal average operation, although that boundary is not part of K0's
strict learned parameter domain. K0 is therefore rejected as a novel KSKBL
candidate. This finding does not imply that K0's complete network is identical
to the full String Kernel NN, S4, S4D, DLR, Mega, or Average Attention.

The K1 review reaches a separate conclusion. A characteristic embedding of a
finite conditional future is predictive sufficiency in RKHS form, already
covered in principle by HSE-PSRs and PSRNNs; a marginal finite-horizon
embedding also fails to define a closed recursive update in general. An
all-horizon predictive equivalence class is established PSR/causal-state
machinery. A memory-versus-prediction mutual-information objective is
predictive rate-distortion / past-future information bottleneck. K1-A, K1-B,
and K1-C are therefore rejected as current originality candidates. The
executed counterexample is documented in candidates/K1/DERIVATION.md.

The comparison above is a targeted first pass. It does not cover all related
work, alternative names, patents, or unpublished research. No conclusion about
global originality follows from this document.

The 2026 Kernel Ridge Attention entry is an arXiv preprint posted on
2026-11-18. Its full HTML paper was inspected for the mechanism summary above;
its reported experiments and claims have not been independently reproduced.

### Access notes

The Brown and Meyer publisher record exposes the exponential-smoothing
definition and bibliographic metadata; its full paper was not independently
accessed in this review. Mechanism sections were inspected in the primary
papers for Lei et al. (2017), the two NeurIPS 2019 kernel papers, Pandey et al.
(2022), Movahedi et al. (2025), and the KRA preprint. Primary records or
abstracts were checked for Hermans and Schrauwen (2012), the recurrent GP,
Kernel Memory Networks, and the biological-kernel work. Entries identified as
abstract or primary-record checks were not treated as full-text reviews.

The arXiv v2 record and full text for Lattice were checked. The NeurIPS 2025
publisher record and arXiv full text for OHSVGP were checked, along with the
arXiv abstract for MaRK. The SelectLTI OpenReview PDF was inspected in the
prior pass; its automated PDF endpoint returned a browser-verification page
during the current recheck. Treat SelectLTI's paper-level details as
requiring direct human verification before publication. These checks do not
establish exhaustive coverage.

The full arXiv HTML texts for Keyless Attention (v3) and Interdomain Attention
(v2) were inspected. The Scientific Reports article on Contextual Priority
Attention and the ACL Anthology record for MemSizer were also inspected. None
of these works was reimplemented, and their reported experiments were not
reproduced.

For the K1 pass, the primary full texts inspected were Song et al. (2009),
Boots et al. (2013), Downey et al. (2017), Still (2014), and Hahn and Futrell
(2019). The NeurIPS record and paper for Littman et al. (2001) were inspected.
The primary record and abstract for Shalizi and Crutchfield (2001) were
inspected; a full-text audit remains open. The publisher records and relevant
sections for Tamás and Csáji (2024) were inspected. The Marzen and Crutchfield
(2016) publisher abstract was inspected, but its full text was not accessible
in this pass. No third-party code, data, or figures were used. The inspected
papers' reported empirical results were not reproduced.

### Supplemental K1/K2 search: 2026-12-04

| Work | Contribution checked in the primary source | Relation to current candidates | Scope |
| --- | --- | --- | --- |
| Nicolas Brodu and James P. Crutchfield, [Discovering Causal Structure with Reproducing-Kernel Hilbert Space ε-Machines](https://arxiv.org/abs/2011.14821), arXiv:2011.14821 | Combines computational mechanics' predictive-equivalence causal states with RKHS inference, estimates causal-state evolution, and predicts through an RKHS functional map. | Direct conceptual overlap with K1-C's predictive quotient and the proposed kernelized predictive-state direction. | Preprint first submitted in 2020; the current manuscript text is dated 2026-03-22. It is not the same fixed-horizon marginal feature state as K1-A, and no identity with a complete KSKBL architecture is claimed. |
| Nicolas Brodu and James P. Crutchfield, [Discovering causal structure with reproducing-kernel Hilbert space ε-machines](https://doi.org/10.1063/5.0062829), *Chaos* 32, 023103 (2022) | Represents predictively equivalent histories by RKHS embeddings of their conditional future laws, estimates causal-state evolution, and predicts through an RKHS functional map. | Direct prior art for kernel-defined predictive states and their evolution. A candidate using the same future-law state and RKHS readout has semantic mechanism overlap; this is not full-model equivalence to a neural sequence layer. | Published primary paper inspected. The empirical state estimator uses history/future samples; its empirical storage and retrieval properties must be distinguished from the conceptual state definition. |
| Alexandra M. Jurgens and Nicolas Brodu, [Inferring Kernel ε-Machines: Discovering Structure in Complex Systems](https://doi.org/10.1063/5.0242981), *Chaos* 35, 033162 (2025); [arXiv:2410.01076](https://arxiv.org/abs/2410.01076) | Develops empirical kernel causal-state estimates and diffusion coordinates for predictive structures across simulated and real processes. The estimator solves for weights over stored past windows and embeds their paired future windows. | Direct mechanism-level prior art for sample-based kernel embedding of causal predictive states and for reduced coordinates of those states. It is not, by itself, an exact fixed-size recurrent neural layer. | Primary full text inspected. The paper states that inferring empirical causal-state dynamics for the reported examples is left to future work. Diffusion coordinates do not establish exact online closure. See KERNEL_CAUSAL_STATE_SCREEN.md. |
| Ahmed Hefny, Carlton Downey, and Geoffrey J. Gordon, [An Efficient, Expressive and Local Minima-Free Method for Learning Controlled Dynamical Systems](https://doi.org/10.1609/AAAI.V32I1.11773), AAAI 2018 | Defines RFF-PSR: a predictive state for a controlled partially observed process, represented by conditional future-observation features given future actions; combines random Fourier features, kernel embeddings, moment matching, and local optimization. | Direct prior art for kernel-feature predictive sequence states with recurrent conditioning and a finite feature representation. It does not establish full-model equivalence to an unconstrained neural token predictor; its controlled-system setting and finite predictive target matter. | AAAI primary paper inspected. The RFF-PSR algorithm is not a KSKBL candidate. Experiments were not reproduced. |
| Ahmed Hefny, Zita Marinho, Wen Sun, Siddhartha Srinivasa, and Geoffrey J. Gordon, [Recurrent Predictive State Policy Networks](https://proceedings.mlr.press/v80/hefny18a.html), ICML 2018, PMLR 80:1949–1958 | Uses a recursive predictive-state filter with linear state extension and kernel Bayes conditioning, finite RFF/PCA features, and backpropagation through time for joint prediction/policy learning. | Strong adjacent prior art for a fixed-dimensional, differentiable, kernel-based keyless recurrent predictive-state mechanism. The policy-learning task and controlled action/observation semantics differ from generic next-token sequence modeling. | PMLR primary paper and supplement inspected. Reported RFF feature dimension is reduced to 10–30 for experiments; results were not independently reproduced. |
| Yi Wang and Linglong Dai, [From Source Reconstruction to Predictive State Preservation](https://arxiv.org/abs/2609.01131), arXiv:2609.01131 | Defines the conditional law of a specified future as a sufficient and minimal predictive state; derives the log-loss information identity and discusses recursive closure when a fixed target window shifts. | Direct formulation-level overlap with K1-A's finite-horizon predictive law, K1-B's conditional-information identity, and the known limitation that a fixed-horizon state may not update recursively. | 2026 preprint in predictive communication/rate-distortion, not a kernel sequence-learning architecture; not independently reproduced. |
| Pengbin Feng and Chunlei Meng, [Recursive Memory for Prediction and Generation](https://arxiv.org/abs/2611.13760), arXiv:2611.13760 | The inspected primary text states that a K-state generator supplies at most K next-symbol laws per step and uses the KL chain rule to accumulate quantization errors. | Close prior art on recursive memory and state-limited predictive laws; reinforces the need to distinguish current-horizon sufficiency from update-sufficient memory. | It studies accumulated KL for sequential generation under specified settings, not K2's generic fixed-horizon worst-case TV packing inequality. Preprint; not independently reproduced. |

The targeted search did not locate an identical prior statement of K2's exact
fixed-horizon TV packing proposition. The proposition nevertheless remains a
direct consequence of pigeonhole counting and the triangle inequality. A
failure to find the same statement is not evidence of originality; the result
is retained as a generic design constraint only.
### K2 adjacent-field sources checked: 2026-12-05

| Work | Contribution | Relation to K2 | Classification |
| --- | --- | --- | --- |
| Yury Polyanskiy and Yihong Wu, [Information Theory: From Coding to Learning](https://www.cambridge.org/highereducation/books/information-theory/CFF2F02ED54398148B7D8AA26E55B2BC/metric-entropy/C4BB7BCC904D20FCCB7803FEA14CF2E7), Chapter 27 | Treats deterministic worst-case quantization using covering and packing numbers. | Supplies the generic metric-entropy framework for K2's codebook argument; it does not formulate the sequence-prediction application. | Generic mathematical foundation; no KSKBL mechanism. |
| Jayakumar Subramanian and Aditya Mahajan, [Approximate information state for partially observed systems](https://doi.org/10.1109/CDC40024.2019.9029898) | Defines compressed history information states, approximate next-step prediction in total variation (among other metrics), recursive state evolution, and performance bounds. | One-step version is close to K2's compressed-history prediction setting. The paper develops approximate dynamic programming, not the K2 packing lower bound. | Strongly adjacent prior art; theorem not identical. |
| Hao Wu and Frank Noé, [Probability Distance Based Compression of Hidden Markov Models](https://doi.org/10.1137/090774161) | Compresses discrete HMMs using total-variation distance between observation-sequence laws and fuzzy partitions of hidden states. | Direct prior art for finite-state stochastic sequence compression under a TV fidelity criterion. | Model-reduction algorithm; not K2's generic code-counting lemma. |
| Stefan Kiefer and Björn Wachter, [Stability and Complexity of Minimising Probabilistic Automata](https://arxiv.org/abs/1404.6673) | Gives stable automata minimization and bounded-error lossy minimization for weighted automata; analyzes exact probabilistic-automata minimization complexity. | Related to finite-state, bounded-error representation reduction. | Adjacent automata result; not the same predictive-law packing statement. |
| Gaoang Bian and Alessandro Abate, [On the Relationship between Bisimulation and Trace Equivalence in an Approximate Probabilistic Context](https://arxiv.org/abs/1701.04547) | Establishes finite-horizon trace-distance bounds in total variation from approximate probabilistic bisimulation. | Related to approximating finite-horizon stochastic sequence behavior under state abstractions. | Related upper-bound and abstraction theory; not K2's lower bound. |

The exact K2 statement was not found in these works. Their existence narrows
the novelty space: K2 is a generic metric covering consequence in a mature
literature on rate-distortion, approximate predictive states, and stochastic
model compression.

### K2 predictive-state and predictive rate-distortion sources: 2026-12-05

| Work | Contribution checked in the primary source | Relation to K2 | Classification |
| --- | --- | --- | --- |
| Sarah E. Marzen and James P. Crutchfield, [Predictive Rate-Distortion for Infinite-Order Markov Processes](https://doi.org/10.1007/s10955-016-1520-1), 2016 | Defines distortion between the true conditional future law given the past and the future law given a compressed representation, and minimizes information rate under expected distortion. The inspected full text gives a general distribution-distortion form and a result for f-divergences; it does not explicitly name L1 or TV. On a finite alphabet, TV is an f-divergence, so its admissibility is a mathematical instantiation of the general class. | Closest formulation-level overlap. K2 has a free decoder law, while the cited reconstruction law is induced by the source and representation; K2 also uses fixed-horizon worst-case error and a hard deterministic state count. | Strong overlap in predictive target and distortion family, but not identical feasible problems, theorem, or algorithm. Full text inspected. |
| Michael L. Littman, Richard S. Sutton, and Satinder Singh, [Predictive Representations of State](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html), NeurIPS 2001 | Represents dynamical state through predictions of future tests and develops linear predictive state representations. | Establishes prediction-defined states as prior art; K2 uses a family of finite-horizon future laws as the metric space for a lower bound. | Representation-level overlap; no K2 theorem match claimed. Conference abstract inspected. |
| Britton Wolfe, Michael R. James, and Satinder Singh, [Approximate Predictive State Representations](https://doi.org/10.1145/1402383.1402437), AAMAS 2008 | Develops compact approximate predictive states and bounds their prediction error under specified update conditions. | Related to lossy predictive state compression, but uses a controlled system/test model and update analysis rather than an arbitrary-family worst-case TV packing bound. | Adjacent predictive-state result. Full paper inspected. |
| Jayakumar Subramanian, Amit Sinha, Raihan Seraj, and Aditya Mahajan, [Approximate Information State for Approximate Planning and Reinforcement Learning in Partially Observed Systems](https://jmlr.org/papers/v23/20-1165.html), JMLR 2022 | Defines approximate history compression using reward and successor-state prediction conditions measured by IPMs, including total variation, and derives planning guarantees. | Adds a recursive control setting with transition and reward structure absent from K2. | Strongly adjacent; not K2's capacity proposition. Full paper inspected. |

Marzen and Crutchfield provide the most direct evidence that compressing
history to preserve conditional future distributions is an established
research problem. Their paper defines distortion generally between the two
conditional laws and gives a result for f-divergences. Although the inspected
text does not explicitly name L1 or TV, TV on a finite alphabet is an
f-divergence and is therefore a mathematical instance of the general form.
K2 allows an arbitrary decoder law where their reconstruction law is induced
by the source and representation. K2 also replaces expected rate-distortion
with a deterministic, finite-horizon, worst-case code-size constraint. This
is close formulation-level prior art, not an equation-level match or a KSKBL
mechanism.

### K2 finite-horizon realization sources: 2026-12-05

| Work | Contribution checked in the primary source | Relation to K2 | Classification |
| --- | --- | --- | --- |
| Paweł Wieczyński, [Identifiability of finite-state epsilon-machines from finite summaries](https://arxiv.org/abs/2609.06735), 2026 preprint | Gives exact finite-block-law identifiability horizons for exact finite-state generator epsilon-machines using synchronization and predictive-separation radii. | Related to finite-horizon conditional prediction tables and exact predictive-state equivalence. It assumes equality of laws and compares structured generators; K2 gives a worst-case approximate-TV cardinality lower bound for an arbitrary law family. | Adjacent exact-identifiability theorem, not an approximate packing result. Preprint; peer-review status not verified. |
| Franz Kiraly and Harald Oberhauser, [Kernels for Sequentially Ordered Data](https://www.jmlr.org/papers/v20/16-314.html), JMLR 2019 | Develops sequence kernels with ordered tensor cross-moment feature maps. | K3's ordered pair tensor is a degree-two ordered feature; its antisymmetric matrix is a fixed projection. | Core feature overlap; K3 is rejected as a novel core. Paper abstract and feature formulation inspected. |
| Clara Lacroce, Borja Balle, Prakash Panangaden, and Guillaume Rabusseau, [Optimal approximate minimization of one-letter weighted finite automata](https://doi.org/10.1017/S0960129524000276), 2024 | Solves state-budgeted optimal approximation for real weighted automata over a one-letter alphabet using Hankel-operator spectral norm and bounds the induced function error. | Directly studies state count versus sequence-behavior error, but with a structured WFA, unary alphabet, and spectral/l2 metrics rather than K2's conditional future laws and worst-case TV. | Strongly adjacent state-compression theory; not K2's proposition. Full text inspected. |

## K7 recursive filtering and quantized beliefs

| Work | Contribution and mathematical mechanism | Relation to K7 | Classification and access |
| --- | --- | --- | --- |
| Pengbin Feng and Chunlei Meng, 2026, [Recursive Memory for Prediction and Generation](https://arxiv.org/abs/2611.13760) | For a positive-transition finite-state HMM, defines the predictive-belief filter \(\Psi_y(u)=uD_yP/(uD_y\mathbf{1})\). It constructs finite-state recursive filters by rounding beliefs in Hilbert's projective metric and uses Birkhoff contraction to bound accumulated rounding error. It separately analyzes the greater precision needed for deterministic-state autoregressive generation under total loss. | Direct overlap with K7's defining Bayesian update followed by finite-codebook quantization and predictive readout. The same Hilbert quantizer is the same construction; substituting Hellinger geometry is a metric variation. | Strong, mechanism-level prior art. Official arXiv HTML inspected, including Theorems 3.1–3.3, 4.1–4.3 and Appendices A.1/A.4. Preprint; results not independently reproduced. |
| Reginald Zhiyan Chen, Heng-Sheng Chang, and Prashant G. Mehta, 2026, [Differentiable Filtering for Learning Hidden Markov Models](https://proceedings.mlr.press/v331/chen26c.html), L4DC 2026, PMLR 331:1035–1054 | Belief Net expresses the HMM forward filter as a structured causal neural network and learns initial, transition, and emission parameters by stochastic gradient descent on autoregressive next-observation prediction. | Direct overlap with K7's proposed learning objective and trainable HMM filter. Combining this learner with finite filter quantization composes known mechanisms. | Strong learning-mechanism prior art. Official PMLR record and abstract inspected; full paper was not independently reproduced. |
| Gilles Pagès and Huyên Pham, 2005, [Optimal quantization methods for nonlinear filtering with discrete-time observations](https://doi.org/10.3150/bj/1130077599), *Bernoulli* 11(5):893–932 | Develops finite-grid quantization methods for recursively computed nonlinear filters and analyzes approximation error. | Establishes earlier filter-quantization methods. It is not the same HMM learning architecture as K7, but the use of a finite grid to approximate a recursively updated belief is established. | Adjacent-to-direct filtering prior art. Project Euclid full-text PDF accessed. |
| Hyung-Jin Yoon and Hunmin Kim, 2026, [Finite Reliability Representations: Noise-Calibrated Belief-Space Covers for Reliable Decision-Making](https://arxiv.org/abs/2607.04019) | Defines reliability covers for belief spaces and distinguishes Bayesian filtering maps from predictive observation laws and controlled belief transitions; cautions that arbitrary fixed-observation Bayesian updates need not be globally contractive. | Relevant to K7's unproved assumption that changing the quantizer metric to Hellinger retains a uniform contraction/error recursion. The task is decision-making, not sequence learning. | Mathematical caution, not an equivalent algorithm. Official arXiv abstract inspected; full text not inspected in this pass. |

The K7 recurrence can be mathematically stated, but its Hellinger kernel
\(k(u,v)=\langle\sqrt u,\sqrt v\rangle\) is a standard feature-map kernel
on beliefs. It neither changes the HMM filter nor supplies a new sequence
learning objective. No metric-specific Hellinger stability theorem was
derived. The candidate was rejected as a KSKBL core before implementation;
this targeted screen is not an exhaustive literature or patent search.

## Recurrent kernel states and bounded memory

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Haijin Fan and Qing Song, 2014, [A linear recurrent kernel online learning algorithm with sparse updates](https://doi.org/10.1016/j.neunet.2013.11.011), *Neural Networks* 50:142–153 | The abstract describes a recurrent term in the current-output estimate, reuse of past information through a recurrent-gradient term, error-dependent hybrid recurrent training, and a data-dependent learning rate that becomes zero when its convergence condition is violated. | Direct prior art for recurrent feedback and selectively sparse online kernel updates. Recasting recurrent-gradient reuse or an error-conditioned update switch as a new learning rule is insufficient without a distinct objective, derivation, and capability. | PubMed bibliographic record with abstract inspected; full equations and full text were not inspected. |
| Haijin Fan, Qing Song, Xulei Yang, and Zhao Xu, 2015, [Kernel online learning algorithm with state feedbacks](https://doi.org/10.1016/j.knosys.2015.07.001), *Knowledge-Based Systems* 89:173–180 | The state recurrent kernel online learning (SRKOL) method feeds the previous kernel hidden-state vector into the next step and jointly adapts the kernel and recurrent weights online. Its introduction contrasts this feedback source with the previous-output feedback in LRKOL and contrasts joint adaptation with separate parameter training. | Direct precedent for kernel-feature state feedback and online recurrent kernel learning. A new recurrent kernel state, changing the feedback source, or jointly adapting kernel/recurrent weights is not novel by itself. | Publisher-indexed abstract and introduction excerpt inspected, including the method-section description; direct page access failed and the indexed mathematical equations were truncated. Full text remains unavailable. |
| Shiyuan Wang, Lujuan Dang, Wanli Wang, Guobing Qian, and Chi K. Tse, 2018, [Kernel Adaptive Filters With Feedback Based on Maximum Correntropy](https://doi.org/10.1109/ACCESS.2018.2808218), *IEEE Access* 6 | LRKOL-MCC forms a sample-indexed Gram matrix `K(i) = Psi(i)^T Psi(i)` and a recurrent prediction vector `hat_d(i) = (K(i) + hat_d(i-1) b(i)^T) alpha(i)`; its single-delay form is `hat_d(i) = (K_i(i)^T + hat_d(i-1) b(i)^T) alpha(i)`. It jointly adapts feedforward and feedback coefficients with an MCC-weighted update; both coefficient vectors are extended by one coordinate as samples arrive. The paper separately gives KRMC-MF with multiple single-delay feedbacks. | Equation-level prior art for recurrent feedback in online kernel adaptive filters, including a robust correntropy objective. The support/sample dimension grows with the number of observations; the paper's complexity table reports `O(i)` updates for LRKOL-MCC components at step `i`. This is not a fixed-size recurrent-state guarantee or complete-model equivalence to a general neural sequence layer. | Full IEEE Access text inspected in the Hong Kong Polytechnic University [institutional repository](https://ira.lib.polyu.edu.hk/bitstream/10397/107280/1/Tse_Kernel_Adaptive_Filters.pdf), including Eqs. 16–21 and 36–44, Algorithm 2, and Table 1. Only the equations relevant to the family boundary were reviewed; reported experiments and convergence proof were not independently reproduced. The 2018 method is an MCC extension and source of equation-level family evidence, not a substitute for the unavailable 2014 LRKOL full text. |
| Ji Zhao, Jiaming Liu, Qiang Li, Lingli Tang, and Hongbin Zhang, 2024, [Random Fourier features based nonlinear recurrent kernel normalized LMS algorithm with multiple feedbacks](https://doi.org/10.1016/j.isatra.2024.10.014), *ISA Transactions* 155:217–227 | For regressor `u_i` and delayed desired-output vector `d_{r,i} = [d_{i-1}, ..., d_{i-r}]^T`, the indexed equations concatenate separate Gaussian random Fourier feature maps `z_i = [z_1(u_i); z_2(d_{r,i})]`. The output is `hat_y_i = Omega_{i-1}^T z_i`; the finite feature weight uses the normalized LMS update `Omega_i = Omega_{i-1} + eta * e_i * z_i / (epsilon + ||z_i||^2)`. | Direct prior art for combining nonlinear multiple-delay output feedback, finite-dimensional kernel feature approximation, and fixed-dimensional online learning. These ingredients alone cannot establish a new KSKBL core. The paper is an online scalar time-series adaptive filter; this is not asserted to be mathematically identical to a general offline-trained neural sequence architecture. | Publisher-indexed excerpts expose the abstract, formulation, random-feature map, update, and part of the convergence section. The publisher page itself was inaccessible, so the full paper and reported experiments were not independently reviewed or reproduced. |
| Ji Zhao, Peng Chen, and Qiang Li, [A generalized maximum correntropy based multi-state recurrent kernel online learning algorithm](https://doi.org/10.1016/j.sigpro.2026.110878), *Signal Processing* 251, article 110878 (issue dated February 2027) | The publisher abstract describes a kernel online learner that feeds back state information from multiple previous moments, uses a generalized maximum correntropy objective for non-Gaussian noise, and jointly adapts kernel and recurrent weights. It reports a Lyapunov convergence analysis. | Direct mechanism-level prior art against claiming multi-state recurrent kernel feedback, robust correntropy training, or their generic combination as a new core. The paper's online filtering/regression setting is not asserted identical to a general offline-trained vector-valued sequence architecture. | ScienceDirect publisher record and indexed abstract/introduction inspected on 2026-12-05. A targeted exact-title/PDF search found no openly accessible author copy; a third-party listing exposed only the abstract and a paid article-delivery offer. The issue date is February 2027; an explicit online-publication date and the method's full equations were not available in the inspected record. Treat it as a publicly indexed, highly relevant prior-art boundary as of this search, but do not make equation-level equivalence claims. Full text and experiments were not independently reviewed or reproduced. |
| Steven Van Vaerenbergh, Ignacio Santamaría, Weifeng Liu, and José C. Príncipe, 2010, [Fixed-budget kernel recursive least-squares](https://doi.org/10.1109/ICASSP.2010.5495350), ICASSP 2010, 1882–1885 | Updates the KRLS solution as a new support point is added and a selected point is pruned, maintaining a fixed dictionary budget for nonlinear online mapping and tracking. | Direct precedent for kernel-based online learning under a fixed support/memory budget. It is not a neural sequence architecture, but the finite-budget kernel-learning ingredient is established. | Author-hosted full paper inspected. |
| M. F. Shakib, Roland Tóth, A. Y. Pogromskiy, A. Pavlov, and Nathan van de Wouw, 2024, [Kernel-based learning of stable nonlinear state-space models](https://doi.org/10.1109/CDC49753.2023.10383312), CDC 2023, 2897–2902 | Learns nonlinear state-transition and output maps in a kernel-based state-space model and imposes convergence stability over compact invariant sets through convex constraints. | Directly relevant to kernel-based nonlinear state-space learning and the use of mathematical stability constraints. It targets system identification and does not establish a token sequence architecture. | Published-version PDF inspected. |

These papers solve different problems and are not asserted to be equivalent
to one another or to any complete KSKBL design. Collectively, they make the
generic combination “kernel features + recurrent feedback + bounded support
or stability constraints” insufficient as an originality argument. Any
future candidate in this area must define a distinct sequence-learning
objective and operator, then show a capability not supplied by the closest
individual mechanisms or their standard combination. This screen is
targeted. The Fan et al. records support mechanism-level prior-art findings,
not equation-level identity claims; their full texts and update equations
were not inspected in this pass.

## Adaptive kernel subspaces and online eigenspace updates

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Kan Li and José C. Príncipe, [Online filtering in kernel adaptive principal subspace](https://doi.org/10.1016/j.sigpro.2026.110552), *Signal Processing* 245, article 110552 (2026); related author paper: [Spectral Eigenfunction Decomposition for Kernel Adaptive Filtering](https://arxiv.org/abs/2501.08989), arXiv v1 (2025) | The journal abstract and introduction describe KAPS: dominant kernel-operator eigenfunctions provide finite data-dependent coordinates for scalar-response LMS/RLS filtering; iSPEED incrementally updates the Gram eigensystem, and siSPEED uses novelty to control its dictionary. The related paper's Eqs. 18–19 give \(\widetilde\phi_D(x)=\Lambda_m^{-1/2}V_m^\top k_D(x)\), a finite empirical kernel-PCA/Nyström eigenmap. Its two rank-one eigensystem updates use methods attributed to established symmetric-eigenproblem and incremental-kernel-PCA work. Its zero-padding and nearest-neighbor coefficient-transfer options do not preserve the predictor in an exact one-dimensional linear-kernel example; see KAPS_TRANSFER_AUDIT.md. | Direct component prior art against adaptive RKHS principal subspaces, online kernel eigenspace updates, dictionary novelty selection, and linear kernel filtering in those features. It does not establish a fixed-size causal state update over arbitrary sequence histories or a complete-model equivalence to a KSKBL neural sequence layer. | The official 2026 publisher-indexed abstract/introduction and PDF-indexed method excerpts, plus the authors' Jan. 2025 arXiv v1 full HTML, were inspected. The journal article's full equations, proof, and experiments were inaccessible; the transfer counterexample applies only to the inspected 2025 paper and is not attributed to the 2026 article. Code and experiments were not reproduced or run. The distinction between indexed method prose and verified equations is retained explicitly. |

### Incremental kernel PCA and Nyström approximation

Fredrik Hallgren and Paul Northrop, [Incremental kernel PCA and the Nyström
method](https://arxiv.org/abs/1802.00043), arXiv:1802.00043v1 (2018),
derive an incremental kernel principal component analysis procedure based on
rank-one updates to the kernel-matrix eigendecomposition, including the
feature-mean adjustment, and extend it to incremental Nyström approximation.
The full arXiv HTML was reviewed, including its rank-one decompositions,
update algorithm, complexity discussion, and numerical analysis. This is
direct component prior art for online kernel eigenspace updates and cannot be
recast as a new KSKBL mechanism. It does not define a trainable fixed-size
causal state for arbitrary sequences. No implementation or experiments were
reproduced in this audit.

## Volterra and next-generation reservoir kernels

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Lukas Gonon, Lyudmila Grigoryeva, and Juan-Pablo Ortega, [Reservoir kernels and Volterra series](https://doi.org/10.1109/TNNLS.2025.3630143), *IEEE Transactions on Neural Networks and Learning Systems*, 37(5):2181–2192 (2026) | Constructs a positive-definite sequence kernel from an infinite-dimensional tensor-algebra feature map. The kernel has an explicit recursive Gram update and a universality result for bounded-input causal, time-invariant fading-memory filters. | Direct prior art for recursively computable kernels over ordered sequence histories and high-order interactions. Its sample-Gram estimator is not a fixed-size, differentiable neural state update. | Institutional full-text preprint inspected; final journal metadata and DOI confirmed in the institutional record. The final published text was not compared line by line. No results were reproduced. |
| Lyudmila Grigoryeva, Hannah Lim Jing Ting, and Juan-Pablo Ortega, [Infinite-dimensional next-generation reservoir computing](https://arxiv.org/abs/2412.09800), arXiv:2412.09800 (2024) | Shows finite-lag, finite-degree next-generation reservoir computing is equivalent to polynomial-kernel ridge regression, then extends the construction to Volterra kernels with unbounded lags and polynomial degrees. The paper reports O(n²d) Gram construction and O(nd) per-step prediction for its stated Volterra estimator. | Direct prior art for kernelizing polynomial history features and using universal sequence kernels. The estimator is sample-based kernel ridge regression, not a fixed-size trainable neural recurrence. | Official arXiv full HTML inspected. Preprint status; numerical results were not reproduced. |

These works close off generic novelty claims based on recursive kernel
evaluation, ordered high-order history interactions, or sequence-wide RKHSs.
The Volterra feature map is infinite-dimensional even though kernel values
are computed by recursion. A future proposal must distinguish its state
object, learning rule, and resource guarantees from both this kernel
estimator and finite-state recurrent kernel learning. Truncating the
Volterra expansion, making its parameters trainable, or placing it inside a
neural block would require a separate contribution argument; those changes
alone do not establish one. This is a targeted screen, not an exhaustive
search.

### Equation-level comparison

Using the notation of the inspected arXiv exposition, for bounded histories
and parameters satisfying θ²M² < 1 and 0 < λ < sqrt(1 − θ²M²), the
Volterra sequence kernel obeys

    K(z, z') = 1 + λ² K(T₁z, T₁z') / (1 − θ²⟨z₀, z'₀⟩).

Here T₁ removes the current item and the inner product couples the current
items of a pair of histories. The recursion is a contraction in the kernel
value under the stated parameter condition and follows from an
infinite-dimensional tensor-state feature map. For a dataset of n prefixes,
the cited NG-RC exposition reports O(n²d) work to form the Volterra Gram
matrix and O(nd) work per predicted step, with d the input dimension.
Those are sample-kernel costs; they do not establish fixed-H neural-state
costs. The recursion and these complexity claims are cited prior results,
not KSKBL derivations.

## Related reservoir-family universality

| Work | Contribution | Relation to the finite-rank constraint | Access |
| --- | --- | --- | --- |
| Lyudmila Grigoryeva and Juan-Pablo Ortega, [Universal discrete-time reservoir computers with stochastic inputs and linear readouts using non-homogeneous state-affine systems](https://www.jmlr.org/papers/v19/18-020.html), *Journal of Machine Learning Research* 19 (2018):1–40 | Proves universality results for families of causal fading-memory reservoir systems. The paper covers reservoir families with nonlinear readouts and a restricted non-homogeneous state-affine family with linear readouts; state dimension N varies across the family. | This is not a counterexample to the finite-rank constraint: universality is a property of a family with varying dimension (and, in one result, nonlinear readouts), not one fixed finite-dimensional linear feature map. It is a relevant prior result against overgeneralizing the constraint to all finite-state neural architectures. | Official JMLR full text inspected. Results not reproduced. |


## Dynamic kernels induced by recurrent feature states

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Peter Tino, [Dynamical Systems as Temporal Feature Spaces](https://jmlr.org/papers/v21/19-589.html), *Journal of Machine Learning Research* 21(44):1–42 (2020) | For a contractive linear reservoir x_t = W x_(t−1) + w u_t, represents a finite input history by φ(u) = Σ_i u_i W^(i−1)w and defines its temporal kernel as K(u,v) = ⟨φ(u), φ(v)⟩. It analyzes kernel-memory motifs for random, symmetric, and cycle couplings and bounds dependence on the initial state. | Direct prior art for interpreting a recurrent causal state as a positive-definite sequence feature map and using its inner product as a kernel. The reservoir transition is fixed in the analyzed construction; it is not identical to a learned KSKBL core. | Official JMLR full text inspected, including the state feature map and kernel definition. No results were reproduced. |
| Maruan Al-Shedivat, Andrew Gordon Wilson, Yunus Saatchi, Zhiting Hu, and Eric P. Xing, [Learning Scalable Deep Kernels with Recurrent Structure](https://jmlr.org/papers/v18/16-498.html), *Journal of Machine Learning Research* 18(82):1–37 (2017) | Defines a sequence kernel by pulling a base kernel back through a recurrent sequence embedding: k_tilde(x,x') = k(φ_W(x), φ_W(x')). The recurrent map can be an LSTM; training jointly optimizes recurrent weights and kernel hyperparameters under Gaussian-process negative log marginal likelihood. The paper develops semi-stochastic optimization and scalable GP structure. | Direct prior art for a learned recurrent sequence representation participating in a positive-definite kernel and explicit kernel-based learning objective. It uses a sample-level Gaussian process and does not establish equivalence to a fixed-state KSKBL implementation. | Official JMLR full text inspected, including the kernel pullback and joint marginal-likelihood objective. Reported experiments were not reproduced. |

These sources mean that neither “the recurrent state is a sequence feature” nor
“take an inner product or base kernel over learned recurrent sequence
features” is a sufficient KSKBL contribution. The constructions differ in
their state, estimator, objective, and resource profile; they are not
asserted to be identical to a complete KSKBL architecture. Any future
candidate must identify its own learning problem and demonstrate a
falsifiable property outside these established mechanisms.

## Recurrent signature features with data-driven forgetting

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Csaba Tóth, Masaki Adachi, Michael A. Osborne, and Harald Oberhauser, [Learning to Forget: Bayesian Time Series Forecasting using Recurrent Sparse Spectrum Signature Gaussian Processes](https://proceedings.mlr.press/v258/toth25b.html), AISTATS 2025, PMLR 258:4654–4662 | Defines Random Fourier Decayed Signature Features (RFDSF) by applying channel-wise exponential age weights to random Fourier signature increments. Its level-wise recursive state retains ordered higher-order signature interactions. The paper states that it learns decay parameters from data; the released [implementation](https://github.com/tgcsaba/rs3gp/blob/main/src/_s3gp_model/_feature.py) uses a learnable decay parameter constrained to `[0, 1]`. Variational inference covers the Bayesian linear readout and random Fourier frequency/phase variables. | Close prior art for a kernel-based, recurrent sequence learner that does not use token-indexed query-to-key retrieval under KSKBL's operational definition. A candidate using the same decayed-signature state recurrence is substantially equivalent at the core-operator level. A different KSKBL candidate is not ruled out without its exact equations and objective. | Official PMLR full paper pages and the arXiv HTML were inspected for Eqs. 13–19 and 25–29, Algorithms 1–2, and the objective. The authors' public implementation was inspected read-only for decay parameterization. No third-party code was copied, and experiments were not reproduced. |

This source closes “add a learned decay to a recurrent signature-feature
kernel model” as a standalone novelty argument. A future candidate must name a
specific task limitation left by RFDSF and other sequence-kernel methods,
derive a different learning operator from that task, and identify a testable
property not implied by the existing construction. No candidate is inferred
from this prior-art entry.

## Mathematical foundations for fixed-state identity constraints

| Work | Established result used here | Relation to the design constraint | Access |
| --- | --- | --- | --- |
| L. E. J. Brouwer, [Beweis der Invarianz des n-dimensionalen Gebiets](https://gdz.sub.uni-goettingen.de/id/PPN235181684_0071?tify=%7B%22pages%22%3A%5B319%5D%7D), *Mathematische Annalen* 71, 305–313 (issue metadata labels 1912) | Invariance of domain: an injective continuous map from an open subset of \(\mathbb{R}^m\) into \(\mathbb{R}^m\) has open image. | Composing an injection from an open \(\mathbb{R}^m\) domain into a lower-dimensional \(\mathbb{R}^H\), \(H<m\), with the standard inclusion contradicts invariance of domain because the image lies in a subspace with empty interior. This is a standard theorem application, not sequence-model prior art or a KSKBL contribution. | Original journal scan hosted by Göttingen Digitalization Center inspected. |
| Bharath K. Sriperumbudur, Arthur Gretton, Kenji Fukumizu, Bernhard Schölkopf, and Gert R. G. Lanckriet, [Hilbert Space Embeddings and Metrics on Probability Measures](https://www.jmlr.org/papers/v11/sriperumbudur10a.html), *Journal of Machine Learning Research* 11 (2010): 1517–1561 | Defines characteristic kernels through injectivity of the probability-measure mean embedding. | Supplies the standard implication that equal embeddings of two Dirac measures contradict characteristicness. The paper is not about fixed-state sequence models. | Official JMLR article page and full text inspected; no result was reproduced. |

## Nonstationary prediction and adaptive forgetting

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Christopher Xie, Avleen Bijral, and Juan Lavista Ferres, [NonSTOP: A NonSTationary Online Prediction Method for Time Series](https://arxiv.org/abs/1611.02365), arXiv:1611.02365v4 (2018) | Runs online predictors on transformed time series and combines transformation/model experts with weighted majority. Experts cover choices such as trend and seasonal transforms; the paper gives regret analyses for the specified forecasting setting. | Direct prior art for online selection among transformation/predictor alternatives to handle nonstationarity. It does not define a generic differentiable neural sequence-layer state. | Primary arXiv full text inspected, including the meta-algorithm description. Results were not reproduced. |
| Shahriar Hasnat Kazi, Niall Adams, and Edward A. K. Cohen, [Online Spectral Density Estimation](https://doi.org/10.1080/10618600.2025.2603582), *Journal of Computational and Graphical Statistics* 35(3) (2026): 1166–1176 | For fixed forgetting factor λ, maintains weighted Fourier sums `J_T(f; λ) = Σ_t λ^(T−t) X_t exp(−i2πft)` and normalization `C_T(λ) = Σ_t λ^(2(T−t))`, with updates `J_(T+1) = λJ_T + X_(T+1)exp(−i2πf(T+1))` and `C_(T+1) = λ² C_T + 1`. The paper also adapts the forgetting factor using a Whittle-likelihood objective for online spectral estimation. | Direct prior art for fixed-memory, fixed-frequency streaming summaries with adaptive forgetting. The target is spectral estimation for time series, not a general token predictor or neural sequence architecture. A frequency-grid summary is constant in time only when the grid size is fixed. | Publisher full-text PDF and the arXiv v1 full text inspected. The printed adaptive normalization update in Eq. (9) is inconsistent with the paper's own `C_T = Σ h_t²` definition: that definition implies `C_(T+1) = λ_T² C_T + 1`, while Eq. (9) prints `λ_T C_T + 1`. This review does not rely on the inconsistent adaptive normalization equation. An erratum search was not performed. Results were not reproduced. |
| Jinhua Guo, Hao Chen, Jingxin Zhang, and Sheng Chen, [Structure Parameter Optimized Kernel Based Online Prediction with a Generalized Optimization Strategy for Nonstationary Time Series](https://arxiv.org/abs/2108.08180), arXiv:2108.08180 (2021; published in *IEEE Transactions on Signal Processing*, 2022, DOI [10.1109/TSP.2022.3175014](https://doi.org/10.1109/TSP.2022.3175014)) | Studies sparse online prediction in an RKHS, including kernel-dictionary selection, online kernel-weight updates, intermittent covariance-structure optimization, and multiple kernel-connection modes for tracking nonstationary dynamics. | Direct prior art against claiming online kernel dictionaries, adaptive kernel structure, or nonstationary kernel filtering alone as a KSKBL contribution. The reported abstract does not establish equivalence to a differentiable vector-valued neural sequence model. | Primary arXiv abstract and bibliographic metadata inspected. The publisher article is closed access in the inspected record and the method equations were not reviewed. No equation-level equivalence is claimed. |

This screen closes off generic adaptive forgetting, expert switching among
predefined transformations, and online adaptive kernel structure as standalone
novelty claims. It does not establish that any one of these complete methods is
equivalent to a KSKBL architecture. No new candidate or mechanism was produced
from this direction. Any later proposal must identify a task-level limitation,
derive its state and objective independently, and distinguish them from the
specific estimator or filter above. The search remains targeted and is not a
global novelty or patent search.

## Fractional memory, selective updates, and prefix scans

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Ivan Kobyzev, Abbas Ghaddar, Ali Nasiri-Sarvi, Lifeng Shang, and Yufei Cui, [Fractional State Space Transition for Long Sequence Modeling](https://arxiv.org/abs/2609.36314), arXiv:2609.36314v1 (2026) | FRAC derives a power-law memory response from fractional dynamics, represents the fractional kernel as a continuous mixture of exponentials, and approximates it over a bounded horizon with a finite log-spaced sum-of-exponentials state bank. Its full method adds selective transitions and read/write mechanisms. | Direct component prior art against claiming a finite exponential-mode approximation of power-law sequence memory as new. A fixed, nonselective mode bank is a restricted component relation; it is not the complete FRAC architecture. | Official arXiv full HTML inspected, including the fractional-kernel derivation and mode-bank recurrence. No results were reproduced. |
| Nabil Mlaiki, [VORT: Adaptive Power-Law Memory for NLP Transformers](https://arxiv.org/abs/2605.08966v1), arXiv:2605.08966v1 (submitted 2026-05-09) | Uses Grünwald–Letnikov fractional weights, positive sum-of-exponentials modes with one-step recurrent updates, per-token order assignment to fixed-order banks, and query-key linear-attention retrieval. The paper states a finite-horizon SOE theorem and reports synthetic experiments. | Direct component prior art for positive exponential mode banks approximating fractional power-law weights. For a fixed bank, the mode-state recurrence intersects K9 under matched decay and write coefficients. The GL coefficient sequence differs from K9's shifted algebraic power law; exponent matching is asymptotic only. VORT's query-key retrieval fails KSKBL's operational Keyless criterion, and full-model equivalence is not claimed. | Official arXiv v1 abstract and HTML inspected, including the mode, routing, retrieval, and theorem equations. The displayed Laplace density has a one-lag discrepancy; the stated lower-tail cutoff fails its uniform claim for a concrete valid parameter choice; the log-change quadrature coefficient appears to omit a Jacobian; and Proposition 4.2 has a normalization inconsistency. See `VORT_PRIOR_ART_AUDIT.md` and P151. Results, code, and experiments were not reproduced; publication status was not checked. |
| Yutao Sun et al., [Retentive Network: A Successor to Transformer for Large Language Models](https://arxiv.org/abs/2307.08621), arXiv:2307.08621v4 (2023) | RetNet defines recurrent retention with an exponential decay factor and assigns different fixed decay factors to retention heads to cover multiple time scales; its state also includes content-dependent key/value writes and query-dependent reads. It provides parallel, recurrent, and chunkwise forms. | Prior art against generic multi-timescale exponential retention, recurrence/parallel duality, and chunkwise execution. Its content-addressed read/write structure differs from K9's scalar feature filter and does not establish complete-architecture equivalence. | Official arXiv full HTML inspected, including the recurrent equation and multi-scale decay definition. No results were reproduced. |
| Mengqi Li, Wensheng Lin, Jinshuai Yang, and Lixin Li, [FRACTAL: State Space Model with Fractional Recurrent Architecture for Computational Temporal Analysis of Long Sequences](https://proceedings.mlr.press/v306/li26cx.html), ICML 2026, PMLR 306:68295–68313 | Integrates fractional measure theory into recurrent memory updates, derives Jacobi/HiPPO projection operators with a tunable singularity index, relaxes the time-varying dynamics to an LTI diagonal state-space model, and uses multiple singularity indices as a filter bank. | Direct prior art for fractional-measure recurrent memory and multi-scale state-space initialization. In the unaugmented scalar LTI setting, the mode filter intersects K9's general fixed-readout exponential bank under matched real rates and coefficients; this is not full-model equivalence. The recurrence is operationally Keyless. The projection coefficients can be interpreted as a finite feature map, but the paper does not formulate a Mercer sequence-history kernel as its learning mechanism; this screen therefore leaves formal Kernel-Based eligibility unresolved. | Official arXiv v1 full HTML inspected at equation level; PMLR record checked for publication metadata. Eq. (8) and Appendix F Eq. (47) define different operators; Eq. (48)'s ordinary weighted inner products diverge for alpha > 0; the degree-preservation proof does not establish triangularity; and the main-text ZOH input coefficient has the opposite sign from Appendix H Eq. (59). These issues are scoped to arXiv v1 and do not establish that a corrected regularized formulation is impossible. No results were reproduced. See `FRACTAL_PRIOR_ART_AUDIT.md` and P152. |
| Bojian Yin et al., [Efficient Sparse Selective-Update RNNs for Long-Range Sequence Modeling](https://arxiv.org/abs/2603.02226), arXiv:2603.02226v2 (2026) | suRNN uses a neuron-wise binary update switch: a closed switch copies the previous state exactly, while an open switch applies a nonlinear recurrent update. The paper studies update sparsity and effective gradient path lengths. | Prior art against claiming exact identity-preserving selective updates, event-density-based update scheduling, or a binary per-neuron hold/update rule alone as new. It is not equivalent to K9's exponential mode recurrence. | Official arXiv full HTML inspected, including the update equation. Results were not reproduced. |
| Morris Yau, Sharut Gupta, Valerie Engelmayer, Kazuki Irie, Stefanie Jegelka, and Jacob Andreas, [Sequential Parallel Duality in Prefix Scannable Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4fef2f009c960581664363987fbe34d5-Abstract-Conference.html), ICLR 2026 | Defines PSMs using chunk encoding, binary aggregation, and chunk inference. Static Blelloch scan gives linear work and logarithmic depth; an online binary-counter scan reproduces its tree with logarithmic memory. Associative affine recurrences include SSM and linear-attention families; PSMs also permit non-associative aggregation under fixed-tree semantics. Definition 2.1 calls its state-transition map a “state kernel”; this means a transition operation, not a positive-definite kernel on histories or states. | Direct prior art for prefix-scannable computation, generic non-associative aggregation trees, and sequential/parallel consistency. The general PSM abstraction does not require a positive-definite kernel or the project's Keyless property. Non-associative PSM state grows logarithmically with chunk count, rather than remaining fixed-size. | Official ICLR proceedings abstract and full paper inspected, including Definition 2.1's terminology, Definition 3.1, Lemma 3.4, Theorem 3.5, Corollary 3.6, and complexity discussion. The paper's experiments were not reproduced. This is a computational-family boundary, not equation-level equivalence to a KSKBL candidate. See `PREFIX_SCAN_SCREEN.md` and P137 in `PITFALLS.md`. |
| Kichang Lee et al., [How Linear Attention Remembers](https://arxiv.org/abs/2609.33093), arXiv:2609.33093v1 (2026) | Analyzes recurrent memory in pretrained GLA and GDN systems, separating content-dependent writes into shared state from query-time read pathways and studying interference under memory load. | Relevant to the distinction between fixed-state storage and selective retrieval, and to state-capacity questions. The query-conditioned read paths do not satisfy the project's operational Keyless criterion; this is an analysis paper, not a K9-equivalent algorithm. | Official arXiv full HTML inspected for the state decomposition and causal analysis. Its empirical results were not reproduced. |
| Luca Herranz-Celotti, Ermal Rrapaj, and Vincent Guigue, [RunningTensor: Generalizing Linear Attention to Higher-Order Recurrent States](https://arxiv.org/abs/2609.12814), arXiv:2609.12814v1 (2026) | Replaces the matrix state of linear attention with an order-three tensor updated by rank-one value–key–address products and read using two query vectors. Adds data-dependent forgetting, query-skip gates, a third-order DeltaNet-style residual write, and chunk-parallel training; order two contains causal linear attention. | Direct prior art for higher-order recurrent tensor states and multiple query/address axes. The score reduces to a tensor-product inner product only under tied feature maps; the full source does not define a Mercer kernel on complete prefixes. Its read retrieves historical values through query–key/address scores, so it fails the project's strict Keyless criterion. No complete-model equivalence to a KSKBL candidate is asserted. | Official arXiv PDF and HTML inspected. The PDF title page lists Ermal Rrapaj, while the abstract metadata omits that author; see P204. Reported results were not reproduced. See P203 and `RUNNINGTENSOR_PRIOR_ART_SCREEN.md`. |
| Oliver Sieberling, Bharat Runwal, David Jin, Ryan Chin, Rameswar Panda, and Yoon Kim, [Triadic Linear Attention: Three-Dimensional Recurrent States for Long-Context Sequence Modeling](https://arxiv.org/abs/2609.36529), arXiv:2609.36529v1 (2026) | Writes key–second-key–value rank-one products into a third-order state and reads by contracting both key modes with two queries. Extends the state with per-slice forgetting, a joint-key delta rule, and chunkwise tiled kernels. | Direct prior art. Its additive core is exactly equivalent to RunningTensor's order-three additive core under a tensor-mode permutation; its scalar-decay delta variant intersects the RunningTensor tensor delta update under matched features and gates. The full architectures differ. Both use query-addressed retrieval of past values and neither source defines a Mercer kernel on complete prefixes; TLA fails the strict Keyless criterion. See P205 and `TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md`. | Official arXiv PDF and HTML inspected, including Eqs. (2)–(5), chunkwise implementation, and related work. Results and code were not reproduced or audited. |

| Imanol Schlag and Jürgen Schmidhuber, [Learning to Reason with Third-Order Tensor Products](https://proceedings.neurips.cc/paper_files/paper/2018/hash/a274315e1abede44d63005826249d1df-Abstract.html), NeurIPS 2018 | Combines a recurrent neural network with learned third-order tensor-product representations of entity–relation–entity bindings. A recurrent memory stores graph-like bindings and performs multiple unbinding operations for graph traversal and compositional reasoning. | Direct component/family prior art for third-order tensor-product memory inside a recurrent model and addressed retrieval. Its task-specific graph operations and objective differ from the additive second-key linear-attention state in TLA and RunningTensor; no complete-model equivalence is asserted. The retrieval uses entity and relation vectors to unbind stored values, so it fails the project's strict Keyless rule. See P205 and `TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md`. | Official NeurIPS proceedings page and full paper PDF inspected, including TPR definitions, third-order recurrent writes, unbinding, and task-specific memory operations. Results were not reproduced. |
| Paul Smolensky, [Tensor Product Variable Binding and the Representation of Symbolic Structures in Connectionist Systems](https://doi.org/10.1016/0004-3702(90)90007-M), *Artificial Intelligence* 46(1–2), 159–216 (1990) | Cited by TLA as foundational tensor-product representation work for binding fillers to roles by outer products, additive superposition, and contraction-based unbinding. | Mathematical-component prior art for tensor-product binding and retrieval. It is not treated here as a causal sequence-learning architecture or as equivalent to TLA/RunningTensor. The original full text was not inspected in this pass; this description follows TLA's explicit citation and account. |

These sources constrain a candidate built around long-tail retention, sparse
identity updates, or scanability. Replacing one lag profile, gate, mode
spacing, or scan schedule is not sufficient evidence of a new learning
mechanism. The screen is targeted and does not establish global novelty.

## RKHS sequential filtering and innovation updates

| Work | Contribution and mathematical mechanism | Relation to KSKBL | Classification and access |
| --- | --- | --- | --- |
| Liva Ralaivola and Florence d'Alché-Buc, [Filtrage de Kalman non linéaire à l'aide de noyaux](https://www.gretsi.fr/data/colloque/pdf/2003_001-0405_13730.pdf) [Nonlinear Kalman Filtering using Kernels], GRETSI 2003, pp. 1006–1009 | Maps latent states and observations into a Mercer feature space, applies Kalman state/covariance prediction and feature-space observation-innovation correction, and derives finite-basis/Gram-matrix computations plus parameter identification. | Direct prior art for the generic kernel-feature causal filtering component in K11. It addresses latent-state filtering/smoothing and parameter identification, not a general neural token-prediction architecture. A landmark basis is not automatically a token-address store; classify Keyless only after inspecting its concrete use. | Official GRETSI record and complete primary PDF inspected, including the feature-space model, finite-span equations, and Mackey–Glass setup. Results not reproduced. See `KERNEL_KALMAN_FILTER_2003_SCREEN.md`. |
| Le Song, Kenji Fukumizu, and Arthur Gretton, [Hilbert Space Embeddings of Conditional Distributions with Applications to Dynamical Systems](https://icml.cc/Conferences/2009/papers/538.pdf), ICML 2009 | Defines conditional mean embedding operators and applies them to dynamical-system beliefs. Filtering propagates an RKHS belief through conditional operators and conditions on the latest observation using kernelized inference. | Direct prior art for recursively propagating and updating a kernel embedding of sequential state. It is a probabilistic filtering method, not asserted equivalent to a general learned neural sequence layer. | Official ICML primary full text inspected, including conditional-embedding and filtering sections. Results not reproduced. |
| Gregor H. W. Gebhardt, Andras Kupcsik, and Gerhard Neumann, [The Kernel Kalman Rule: Efficient Nonparametric Inference by Recursive Least-Squares and Subspace Projections](https://doi.org/10.1007/s10994-019-05816-z), *Machine Learning* 108 (2019): 2113–2157 | Derives a kernel Kalman rule from an RKHS recursive least-squares objective. The kernel Kalman filter combines state prediction with an innovation correction. In the empirical representation, `m_t^+ = m_t^- + Q_t(g_{y_t} - G_yy O m_t^-)`; the covariance state is updated as well. A subspace version represents the state in a chosen finite-dimensional RKHS subspace. | Equation-level prior art against generic proposals that predict an RKHS state, compute a kernelized observation residual, and correct the state with a learned or covariance-derived gain. Bounded/subspace state alone is not a distinguishing claim. The method is a state estimator, not asserted identical to a token-prediction neural architecture. | Springer publisher full text inspected, including Eqs. 64 and 67–76, the subspace representation, and the per-step kernel-matrix computation. No results reproduced. |
| Naichang Ke, Ryogo Tanaka, and Yoshinobu Kawahara, [Learning Stochastic Nonlinear Dynamics with Embedded Latent Transfer Operators](https://proceedings.mlr.press/v258/ke25a.html), AISTATS 2025, PMLR 258:4861–4869 | Learns an operator-based latent Markov representation embedded in an RKHS, estimates transfer and observation operators by spectral learning, and applies the representation to sequential state estimation and mode decomposition. | Adjacent prior art for learned kernel-embedded latent transitions and sequential estimation. Its full spectral realization procedure is not asserted equivalent to a finite-state neural sequence learner. | Official PMLR record and official arXiv v3 full text inspected, including empirical operator-estimation and filtering algorithms. Results not reproduced. |
| Palle E. T. Jorgensen and James F. Tian, [Operator-Valued Kernels, Machine Learning, and Dynamical Systems](https://arxiv.org/abs/2405.09315), arXiv:2405.09315v2 (2024) | Develops positive operator-valued kernel factorization and applications to dynamics and machine learning. | Foundational prior art for operator-valued PSD kernels. It is general mathematical framework, not a sequence-learning algorithm or exact KSKBL match. | Official arXiv v2 full text inspected. No algorithmic equivalence or empirical claim is inferred. |

These sources occupy the generic mechanism family “predict an RKHS state,
form a current-observation innovation in feature space, and correct a
belief/state with an operator or gain.” The 2003 kernel Kalman filter is the
earliest directly screened source in this table for that mechanism; the
equations do not establish
equivalence to a complete differentiable neural sequence architecture, but
they prevent that state-update pattern from being claimed as a new KSKBL core
without an independent task, objective, and distinguishing theorem or
matched-budget capability. See the rejected K11 screen in
`candidates/K11/DERIVATION.md` and `SIMILARITY_AUDIT.md`.

## Finite-group composition and kernels on groups

| Work | Contribution and mathematical mechanism | Relation to KSKBL | Access and limits |
| --- | --- | --- | --- |
| Giovanni Luca Marchetti, Daniel Kunin, Adele Myers, Francisco Acosta, and Nina Miolane, [Sequential Group Composition: A Window into the Mechanics of Deep Learning](https://proceedings.mlr.press/v306/marchetti26a.html), ICML 2026, PMLR 306:86714–86738; [arXiv v2 full text](https://arxiv.org/html/2602.03655v2) | Defines finite-group sequence composition, mapping encoded inputs to the encoding of their cumulative product. Equations 19–21 construct a quadratic Elman RNN whose decoded hidden output is the encoded prefix product at every step, using width \(H=O(|G|^{3/2})\) independent of sequence length. Equations 22–26 give a balanced adjacent-pair construction with \(\log k\) depth. The authors state that the recurrent/deep constructions are constructive existence results, not an analysis that gradient descent finds them; they report partial empirical evidence for the recurrent case. | Direct prior art for the cumulative-product task, product-valued prefix semantics, and associative serial/parallel composition in K12. The paper's nonlinear hidden-state parameterization is not algebraically identical to K12's abstract group-element state, and its construction does not establish equivalence of every added K12 kernel readout or of a general KSKBL model. | Official PMLR proceedings record plus the authors' arXiv v2 full HTML were inspected, including Eqs. 19–26 and the authors' statement on constructive versus training-dynamics results. The paper's experiments and code were not reproduced or run. |
| Kenji Fukumizu, Bharath K. Sriperumbudur, Arthur Gretton, and Bernhard Schölkopf, [Characteristic Kernels on Groups and Semigroups](https://proceedings.neurips.cc/paper/2008/hash/d07e70efcfab08731a97e7b91be644de-Abstract.html), NeurIPS 2008 | Defines group shift-invariant positive-definite functions through \(k(x,y)=\phi(y^{-1}x)\), extends Fourier characterizations to groups, and gives sufficient characteristic-kernel conditions for compact non-Abelian groups. | Prior art for the proposed positive-definite kernel on a group-valued sequence state. The candidate's history kernel is also the standard pullback of a state kernel through the cumulative-product map. | Official NeurIPS full paper inspected, including the group-kernel definition and compact-group Fourier treatment. No sequence-learning experiments were reproduced. |

Together these sources occupy the group-product update and the group-kernel
readout components of K12. Their combination as a pullback kernel is
mathematically valid, but no distinct learning objective or sequence-learning
capability was established. See `candidates/K12/DERIVATION.md` and the
equation-level scope in `SIMILARITY_AUDIT.md`.

## Infinite-memory logistic prediction and horizon-dependent online state

| Work | Contribution and mathematical mechanism | Relation to KSKBL | Classification and access |
| --- | --- | --- | --- |
| Vaneet Aggarwal, [Sharp Minimax Regret for Infinite-Memory Logistic Prediction](https://arxiv.org/abs/2608.26515), arXiv:2608.26515v3 (2026) | Studies binary logistic marks driven by independent Rademacher inputs, with lag coefficients bounded by a known summable envelope $r_j$. For horizon $T$, define $n_{T,j}=(T-j+1)_+$ and $\Gamma_T(r)=\sum_{j\leq T}\log(1+n_{T,j}r_j^2)$. The paper bounds the minimax cumulative excess log-loss above and below by constant multiples of $\Gamma_T$, with stated dependence on $B$ when $\sum_j r_j\leq B$. It also gives a known-horizon online Newton predictor using scaled lag features and active set $S_T=\{j:n_{T,j}r_j^2\geq1\}$. | Direct task-level prior art for minimax learning of a specified infinite-lag logistic source and for envelope-scaled online lag regression. It is not presented as a Mercer/RKHS sequence-kernel mechanism or a fixed-size neural recurrent layer. Its learner curvature matrix and input buffer have horizon-dependent storage for infinite-support envelopes. This constrains generic long-memory prediction and regret claims, but it does not establish full-model equivalence to an unspecified KSKBL architecture. | Official arXiv v3 HTML and abstract inspected, including the source model, regret theorem, active-lag rule, online Newton update, and computation/storage discussion. The online Newton computation is an established ONS procedure applied to this task. No equations were independently reimplemented, and no paper experiments were reproduced. |

For the computation claim, the paper gives $O(m^2)$ rank-one curvature updates
and $O(m^2+\max S_T)$ storage for $m=|S_T|$, under its real-arithmetic
accounting. Each fixed lag with $r_j>0$ eventually satisfies the active-set
threshold as $T$ grows, so an infinite-support envelope does not yield a
time-independent active state. If the envelope is nonincreasing, the active
set is an initial window. For $r_j=Ae^{-\alpha j}$, the threshold gives
active lag scale $O(\log T)$; for $r_j=Aj^{-s}$, $s>1$, it gives scale
$O(T^{1/(2s)})$ in the regime treated by the paper. These are learner- and
horizon-specific storage facts, not a general lower bound for neural hidden
states.

The source's online learner uses scaled explicit lag features and an ONS
curvature matrix; this is a standard online-convex-optimization mechanism,
not a kernel-induced learning operator. The paper therefore rules out using
its regret result as evidence that a new KSKBL state has fixed size, but it
does not rule out distinct kernel sequence learners. See P65 in
`PITFALLS.md` and the scoped mathematical comparison in
`SIMILARITY_AUDIT.md`.

## Online Bayesian approximation for infinite-dimensional prediction

| Work | Contribution and mathematical mechanism | Relation to KSKBL | Classification and access |
| --- | --- | --- | --- |
| Ilsang Ohn, [Fast Rates in Bayesian Online Learning with Approximate Posteriors](https://arxiv.org/abs/2608.25706), arXiv:2608.25706v1 (2026) | Gives a general comparison between exact Gibbs-posterior regret and approximate-posterior regret through posterior contraction and Wasserstein tracking error. Section 4 studies an infinite-dimensional canonical exponential-family model with i.i.d. categorical contexts `X_t=j`, `P(X_t=j)=p_j ≍ j^(-a)`, and response law parameterized by coordinate `θ*_j` in a Sobolev ellipsoid. A conjugate product prior yields coordinate sufficient statistics `(N_t,j,S_t,j)`. The truncated posterior updates only the first `m` coordinates and leaves the prior unchanged on the tail. For `ζ=a+2s+1` and oracle rank `m ≍ T^(1/ζ)`, it attains minimax cumulative predictive regret order `T^(1/ζ)` with `O(m)` storage and `O(1)` state-update work per observation, excluding a one-dimensional conjugate normalizer evaluation. | Direct prior art for online Bayesian prediction, posterior approximation under a predictive loss, and a sublinear-memory coordinate truncation tradeoff. Section 4 is not a causal sequence-history mechanism: conditional responses depend on the current i.i.d. category and a fixed coordinate parameter, while the stored counts are order-invariant sufficient statistics. It is not a Mercer-kernel method. Its rank grows with horizon and the theorem is not a fixed-state lower bound. | Official arXiv v1 HTML inspected, including Sections 2 and 4, Algorithm 2, Theorems 4.5–4.8, stated assumptions, rank choice, and memory/update costs. The source assumes known smoothness and an oracle prior/rank choice in this analysis. No code was copied and no results were reproduced. |
| Same work, Section 5: online population-spectral sparse variational Gaussian process | For random-design GP regression, projects onto the first `J` population covariance eigenfunctions. The posterior covariance statistic `V_t,J` receives a Sherman–Morrison rank-one update, and the response statistic receives an additive feature-weighted update. This computes the sparse variational GP posterior exactly within that fixed inducing family at `O(J^2)` work per observation. Choosing `J ≍ T^(d/(d+2s))` preserves the stated predictive regret order, so the inducing state still grows with horizon. | Close kernel-based online-prediction prior art against generic claims to spectral inducing features, recursive low-rank GP updates, rank-one covariance updates, or predictive-regret-preserving sparse kernel posteriors. It is random-design regression, not an order-sensitive causal sequence state or a neural sequence architecture. A candidate using the same posterior state and Sherman–Morrison update would require a substantive task-level distinction. | Official arXiv v1 HTML inspected, including Sections 5.1–5.2, Eqs. 46–55, Algorithm 3, Theorems 5.4–5.6, and the stated complexity assumptions. No GP computation or experiment was reproduced. |

The two applications in this paper must not be conflated. Section 4's
coordinate-indexed exponential-family posterior has no Mercer kernel, while
Section 5's sparse GP has an explicit Mercer feature basis but addresses
pointwise regression under random design. Both maintain online parameter
posterior statistics; neither defines an order-sensitive state transition
over the observed input history. The source constrains generic claims about
streaming Bayesian or sparse kernel prediction without establishing complete
model equivalence to KSKBL. See P66 in PITFALLS.md and the comparison in
SIMILARITY_AUDIT.md.

## Proper scoring rules and predictive sufficiency

| Work | Contribution and mathematical mechanism | Relation to KSKBL | Access and limits |
| --- | --- | --- | --- |
| Tilmann Gneiting and Adrian E. Raftery, [Strictly Proper Scoring Rules, Prediction, and Estimation](https://doi.org/10.1198/016214506000001437), *Journal of the American Statistical Association* 102(477), 2007, 359–378 | Formalizes proper and strictly proper scoring rules and their associated divergence representations. Under log loss, the excess Bayes risk from predicting with a coarsened information set is expected conditional KL divergence. | This is a decision-theoretic basis for requiring a candidate to state its target horizon and loss. It is not a sequence-state update, kernel algorithm, or KSKBL candidate. Predictive-state and kernel causal-state constructions are separately documented above. | Authors' PDF inspected. The conditional-risk identity is derived in `PREDICTIVE_SUFFICIENCY_BOUNDARY.md`; no result or experiment is claimed as new. |

The predictive-sufficiency consequence is established theory, not an
originality claim. See `PREDICTIVE_SUFFICIENCY_BOUNDARY.md` and pitfall P67.

## Kernel scores on paths and prequential sequence training

| Work | Contribution and mathematical mechanism | Relation to KSKBL | Access and limits |
| --- | --- | --- | --- |
| Patric Bonnier and Harald Oberhauser, [Proper Scoring Rules, Gradients, Divergences, and Entropies for Paths and Time Series](https://arxiv.org/abs/2111.06314), arXiv:2111.06314 (2021) | Develops scoring rules and divergences for probability laws on path/track spaces using iterated-integral signature features and the algebra of path concatenation and reversal. | Prior art for signature-feature-based proper scoring of sequential outcomes. It does not define a fixed-size recurrent KSKBL state or a language-model architecture. | Official arXiv HTML inspected for the path feature map, Hopf-algebra operations, and scoring-rule construction. No experiments were reproduced. |
| Lorenzo Pacchiardi, Rilwan A. Adewoyin, Peter Dueben, and Ritabrata Dutta, [Probabilistic Forecasting with Generative Networks via Scoring Rule Minimization](https://jmlr.org/papers/v25/23-0038.html), *Journal of Machine Learning Research* 25(45) (2024), 1–64 | Trains generative neural forecasters by summing scoring-rule losses across conditional predictions in a recorded temporal sequence. Proves consistency of the prequential objective under stated stationarity and mixing conditions and describes kernel-score estimators. | Direct prior art for scoring-rule-based probabilistic sequence learning and for using kernel scores as trainable forecasting objectives. It does not specify a kernel-defined recurrent hidden-state update. | Official JMLR full text inspected for the prequential objective, kernel-score formula, conditional sampling estimator, and assumptions. Results were not reproduced. |
| Archer Dodson and Ritabrata Dutta, [Signature Kernel Scoring Rule: A Spatio-Temporal Diagnostic for Probabilistic Weather Forecasting](https://arxiv.org/abs/2510.19110), arXiv:2510.19110v2 (2026) | Defines a signature-kernel score over complete forecast paths, states strict-propriety assumptions using path-identifying augmentations, and trains a multi-step generative U-Net with a sliding-window prequential objective. Its sampled ensemble estimate uses pairwise forecast-path kernel evaluations and forecast-to-observation path evaluations. | Direct component prior art for kernel scoring of future sequences and multi-step probabilistic sequence training. The score acts on forecast paths, not as the transition kernel of a fixed-size causal state. The reported model is a finite-window U-Net; no complete-model equivalence to KSKBL is claimed. | Official arXiv v2 HTML inspected, including score equations, training objective, context window, numerical-stability discussion, and reported task scope. Weather data, model, and results were not reproduced. |

The kernel-score identity, path signature features, and prequential training
objective are established components. A proposal using any of them needs an
independent state-computation contribution and a matched task-level
comparison. See `PREQUENTIAL_KERNEL_SCORE_SCREEN.md` and P69–P70 in
`PITFALLS.md`.

## Predictive-state and compression follow-up

| Work | Contribution and mechanism | Relation to KSKBL | Classification and access |
| --- | --- | --- | --- |
| Byron Boots, Geoffrey Gordon, and Arthur Gretton, [Hilbert Space Embeddings of Predictive State Representations](https://proceedings.mlr.press/r11/boots13a.html), UAI 2013, PMLR R11:45–54; [arXiv:1309.6819](https://arxiv.org/abs/1309.6819) | Defines a predictive state as a conditional RKHS embedding operator for future tests given action tests. The state update conditions extended test embeddings on the current action and then uses kernel Bayes' rule for the current observation (Eqs. 17, 20–22). The Gram-matrix form updates weights over training histories (Eqs. 56–57). | Direct mechanism-level prior art for kernel predictive states and recursive observation-conditioned updates without Transformer token-address retrieval. The empirical infinite-RKHS form uses a sample-dependent history support; the paper also discusses finite low-dimensional RKHSs. The controlled-system setting is not asserted identical to an unconstrained next-token neural layer. | Primary PMLR record and author-hosted full text inspected. Equations and representation scope were checked. No code or results were reproduced. |
| Michael Hahn and Richard Futrell, [Estimating Predictive Rate–Distortion Curves via Neural Variational Inference](https://doi.org/10.3390/e21070640), *Entropy* 21(7), 640 (2019) | Optimizes the predictive information-bottleneck objective `I(Z; future) - λ I(past; Z)` under `Z ⟂ future | past`. A recurrent encoder parameterizes a stochastic code and a recurrent decoder predicts the future autoregressively. | Direct objective-level prior art for K1-B's predictive compression formulation and for recurrent learning under that objective. It is not a sequence-kernel state transition or a complete-model equivalence to KSKBL. | Primary full text inspected for Eqs. 7, 18, and 23–24 and the finite-context setup. Code, data, and results were not reproduced. |

The generic predictive-state embedding and predictive-compression objective
are already occupied. A surviving candidate must specify a narrower task,
derive a sequence-kernel transition that adds a testable property, and
compare at matched state and compute budgets. See
`PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md` and pitfall P72.

### Truncated signature-state screen — 2026-12-05

| Work | Contribution and mathematical mechanism | Relation to K13 | Conflict |
| --- | --- | --- | --- |
| Franz J. Király and Harald Oberhauser, 2019, [Kernels for Sequentially Ordered Data](https://www.jmlr.org/papers/v20/16-314.html) | Sequentializes positive-definite kernels for sequences. The associated features are ordered tensor moments; the paper develops signature/path kernels and efficient dynamic-programming and low-rank tensor methods. | The K13 feature map is the finite truncation of the ordered path-signature feature family for piecewise-linear input increments. | Direct core feature and kernel overlap. The full framework is not asserted equivalent to K13's complete predictor. |
| Cristopher Salvi, Thomas Cass, James Foster, Terry Lyons, and Weixin Yang, 2021, [The Signature Kernel Is the Solution of a Goursat PDE](https://doi.org/10.1137/20M1366794) | Characterizes the signature kernel on continuous paths as the solution of a Goursat partial differential equation and develops numerical methods. | Prior art for the full path signature kernel underlying K13's truncated inner-product kernel. | Direct kernel-object overlap; K13's finite recurrence is not the same numerical PDE algorithm. |
| Csaba Tóth, Masaki Adachi, Michael A. Osborne, and Harald Oberhauser, 2025, [Learning to Forget: Bayesian Time Series Forecasting using Recurrent Sparse Spectrum Signature Gaussian Processes](https://proceedings.mlr.press/v258/toth25b.html) | Introduces recurrent random Fourier decayed signature features, with a Bayesian forecasting model and a learned decay mechanism. | Close architecture-level prior art for a keyless recurrent signature-feature state with a learned predictive readout. | The Bayesian objective and complete model are not claimed equivalent; reuse of the signature-state recurrence would still be core-operator overlap. |
| Jinwoo Kim, Max Beier, Petar Bevanda, Nayun Kim, and Seunghoon Hong, 2025, [Sequence Modeling with Spectral Mean Flows](https://proceedings.neurips.cc/paper_files/paper/2025/file/c03b51b0d53f9d664572ddd37a876610-Abstract-Conference.html), NeurIPS 38, DOI: [10.52202/085713-4422](https://doi.org/10.52202/085713-4422) | Embeds a fixed-length sequence law in a tensor-product RKHS, factorizes the HMM latent-chain embedding with a rank-\(r\) spectral transition-operator decomposition, and learns a full-sequence MMD flow using conditional flow matching. | Strong adjacent prior art for kernel-based global sequence generation and spectral operator/tensor-network computation. Its vector field acts jointly on all \(N\) sequence coordinates; it is not an observation-conditioned causal prefix update or fixed recurrent state. | No full-model equivalence to a causal KSKBL learner is asserted. The source's partial-observation conditioning is a stated limitation/future direction; kernel Bayesian filtering and conditional embeddings are established. The official 37-page proceedings paper was inspected; results and code were not reproduced. See SPECTRAL_MEAN_FLOW_SCREEN.md. |
| Csaba Tóth, Harald Oberhauser, and Zoltán Szabó, 2025, [Random Fourier Signature Features](https://doi.org/10.1137/23M1620478), *SIAM Journal on Mathematics of Data Science* 7(1):329–354; arXiv:2311.12214v2 | Builds independent random Fourier lifts across signature levels, then uses diagonal or tensor random projections. RFSF-DP has \(r(2^{M+1}-1)\) coordinates and \(O(N\ell r(Md+2^M))\) dataset construction cost; RFSF-TRP has \(Mr\) nonconstant coordinates and \(O(N\ell Mr(d+r))\) cost. Both induce positive-semidefinite finite-feature kernels. Approximation guarantees assume regularity and moment conditions on the base kernel and bounded-variation paths. | Direct prior art for ordered sequence features without query-key lookup, positive-semidefinite signature-kernel approximation, diagonal and tensor random projection, and causal feature construction linear in sequence length. Independently derived online recurrences for both variants are recorded in RFSF_STREAMING_AUDIT.md. | Feature/kernel-level overlap, not complete-model equivalence to a learned autoregressive neural layer or to K13's classical path-signature map. Full arXiv v2 HTML inspected; the author's code and reported experiments were not reproduced. |

K13 was rejected because its state and induced kernel are standard truncations
of the path-signature construction, while its readout is a standard learner.
This is a scoped overlap finding, not a claim that all signature-based
learning systems are equivalent.

### State-space “kernel” terminology screen — 2026-12-05

| Work | Contribution and mathematical mechanism | Relation to KSKBL | Conflict |
| --- | --- | --- | --- |
| Anonymous authors (double-blind review), 2026, [On Structured State-Space Duality](https://openreview.net/pdf?id=C9LAf2tlKj), manuscript marked “Under review as a conference paper at ICLR 2026” | Defines a causal linear state-space recurrence and calls its lower-triangular input-output coefficients \(M_{t,s}\) the “SSM kernel”; studies their semiseparable structure and equivalence to masked-attention forms. | Relevant prior art for the induced causal sequence operator and its state-space/attention representations. | In the paper's definition, \(M\) is an operator coefficient matrix over time indices, not a symmetric positive-definite Gram kernel on a domain of sequence examples. The anonymous manuscript status and authorship are recorded as shown in the primary PDF; no publication or acceptance is inferred. |

The distinction is mathematical, not terminological: a Green's-function or
impulse-response array can be called a kernel in operator theory while failing
the symmetry and positive-semidefinite Gram conditions required by KSKBL's
RKHS definition. See the explicit two-step counterexample in
`SIMILARITY_AUDIT.md` and pitfall P75.

### Temporal-kernel forecasting screen — 2026-12-05

| Work | Contribution and mathematical mechanism | Relation to KSKBL | Conflict and access limit |
| --- | --- | --- | --- |
| Weimin Bai and Hui Xue, 2025, [A temporal kernel for time series forecasting](https://doi.org/10.1016/j.knosys.2025.113623), *Knowledge-Based Systems* 320, 113623 | The publisher abstract describes an attention-derived kernel machine, a spectral mixed mapping combining spectral and arc-cos kernel mappings, and Bayesian learning for nonlinear temporal-kernel forecasting. | Directly relevant to kernel-based time-series prediction and attention-derived kernel mappings. | The available publisher preview does not expose the complete equations or implementation. It does not establish whether the method is keyless under KSKBL's operational definition or whether it maintains a fixed-size causal streaming state. No equation-level equivalence or non-equivalence conclusion is made. |

The article is recorded as adjacent prior art with unresolved mechanism details.
Only the publisher metadata, abstract, introduction, and methodology summary
were accessible in this review; no full-text equations, code, data, or results
were inspected or reproduced. See the scoped audit in `SIMILARITY_AUDIT.md`
and pitfall P76.

### Kernelized predictive distortion and recursive RKHS filtering screen — 2026-12-05

| Work | Contribution and mathematical mechanism | Relation to the screened direction | Conflict |
| --- | --- | --- | --- |
| Susanne Still, 2014, [Information Bottleneck Approach to Predictive Inference](https://doi.org/10.3390/e16020968) | Reviews predictive rate-distortion and information-bottleneck formulations, including recursive predictive inference. | Prior art for compressing past information while preserving future prediction and for recursive objective-level variants. | A kernel score substituted into such an objective is not, by itself, a new kernel-dependent inference operator. |
| Michael Hahn and Richard Futrell, 2019, [Estimating Predictive Rate–Distortion Curves via Neural Variational Inference](https://doi.org/10.3390/e21070640) | Uses a recurrent stochastic encoder and autoregressive decoder for a predictive information-bottleneck objective. | Directly occupies learned recurrent predictive compression at the objective and model-family levels. | This screen does not claim complete equivalence to any proposed kernel recursion; the objective alone is not the KSKBL core. |
| Kan Li and Jose C. Principe, 2019 preprint, [Functional Bayesian Filter](https://arxiv.org/abs/1911.10606) | Uses positive-definite kernels and RKHS representations for recursive nonlinear Bayesian state estimation; the paper describes learned RKHS IIR/recurrent forms. | Direct prior art for broad kernel-dependent recursive state evolution in time series. | Its filtering problem and operator are not asserted equivalent to an unconstrained causal neural sequence layer. A narrower candidate still requires an equation-level comparison. |
| Kan Li and José C. Príncipe, 2016, [The Kernel Adaptive Autoregressive-Moving-Average Algorithm](https://doi.org/10.1109/TNNLS.2015.2418323), *IEEE Transactions on Neural Networks and Learning Systems* 27(2), 334–346 | The authors' publication record describes recurrent kernel adaptive filtering with feedback, trained by recurrent stochastic gradient descent in RKHS. | Relevant prior art for a learnable kernel-dependent recurrent state without relying on the name or removal of a Transformer key projection. No equation-level equivalence to an unspecified KSKBL candidate is asserted. | The authors' publication abstract and their later Functional Bayesian Filter paper were inspected; the original 2016 journal full text was not accessed in this pass. The related paper warns that conventional online kernel dictionaries can grow with samples; finite state dimension alone does not demonstrate fixed total storage. A candidate-specific comparison requires the original full equations, learning rule, and dictionary accounting. |
| Chafic Saide, Régis Lengelle, Paul Honeine, Cédric Richard, and Roger Achkar, 2015, [Nonlinear Adaptive Filtering Using Kernel-Based Algorithms with Dictionary Adaptation](https://doi.org/10.1002/acs.2548), *International Journal of Adaptive Control and Signal Processing* 29(11), 1391–1410 | Treats selected kernel dictionary centers as adjustable parameters, moves them by the gradient of instantaneous squared prediction error, and constrains the update to preserve pairwise coherence. Integrates the adaptation with KRLS, KAPA, and KNLMS. | Direct component-level prior art for online adaptive kernel support centers in supervised filtering. It uses current-input-to-support kernel expansions, but does not define a kernel over arbitrary ordered prefixes or a recurrent history-state transition. This is not equation-level equivalence to K8 or K17. | Publisher record and author-hosted full paper inspected, including Eqs. 5–9. The authors' experiments were not reproduced. This screen makes no claim of complete-model equivalence to a neural KSKBL learner; see `KERNEL_DICTIONARY_ADAPTATION_PRIOR_ART_SCREEN.md` and P181. |

The search for this screen used primary records for predictive inference,
predictive rate-distortion, and the Functional Bayesian Filter. It did not
establish an exhaustive search for every kernelized predictive-distortion
variant, nor did it identify a distinct KSKBL inference operator. The result
is therefore a rejected *direction as currently specified*, not a proof that
no future mechanism in this area can contribute. See pitfall P74.

## Memory-bounded online kernel selection

Jun-Fan Li and Shi-Zhong Liao, “Learnability in Online Kernel Selection with
Memory Constraint via Data-dependent Regret Analysis,” *Journal of Computer
Science and Technology* 40 (2025), 73–84,
[DOI 10.1007/s11390-024-2896-z](https://doi.org/10.1007/s11390-024-2896-z),
[arXiv:2407.00916](https://arxiv.org/abs/2407.00916). Their online method
selects among positive-semidefinite kernel hypothesis spaces, represents
predictors as expansions over buffered supervised examples, and combines
kernel experts with an optimistic mirror-descent and expert-advice framework.
Adaptive sampling and buffer removal support data-dependent regret bounds for
hinge and smooth losses. A logarithmic buffer budget for a low-loss comparator
depends on the smooth-loss theorem's stated assumptions. This is direct prior
art for memory-bounded online kernel selection, not a causal sequence-state
operator. The abstract memory quanta do not give byte-level or recurrent-state
costs. See `ONLINE_KERNEL_SELECTION_MEMORY_SCREEN.md`; source code and
reported results were not reproduced.

## Rough-path theory of selective state-space models

Nicola Muca Cirone, Antonio Orvieto, Benjamin Walker, Cristopher Salvi, and
Terry Lyons, “Theoretical Foundations of Deep Selective State-Space Models,”
NeurIPS 37 (2024),
[DOI 10.52202/079017-4041](https://doi.org/10.52202/079017-4041). The paper
represents input-controlled linear recurrences as Linear CDEs, derives their
signature expansion, characterizes dense and diagonal function classes, and
proves target-wise random-reservoir approximation results with a trained
linear readout. A fixed CDE state feature map induces a finite-rank PSD kernel
on path-time pairs; this is an independent feature-map interpretation, not
the paper's stated construction of a new kernel. This is strong component
prior art for keyless causal path features, rough-path interactions, and
kernel/readout interpretations of recurrent reservoirs. It is not complete-
model equivalence to an unspecified KSKBL architecture. Relevant main
sections and theorem statements were inspected; results and code were not
reproduced. See `SELECTIVE_SSM_ROUGH_PATH_SCREEN.md`.

## Kernel occupation readout for recurrent trajectories

Yuto Inui, Masahiro Ikeda, Takuya Konishi, and Yoshinobu Kawahara,
“Kernel Occupation Readout for Oscillatory Recurrent Neural Networks,”
Proceedings of the 40th Annual Conference of the Japanese Society for
Artificial Intelligence (2026), session 4M4-GS-2e-03,
[DOI 10.11517/pjsai.JSAI2026.0_4M4GS2e03](https://doi.org/10.11517/pjsai.JSAI2026.0_4M4GS2e03). The paper embeds the empirical
occupation measure of recurrent hidden states with a positive-definite
kernel mean embedding and uses a linear classification readout. Its Gaussian
kernel implementation averages fixed random Fourier features, allowing an
end-to-end trained recurrent model and linear classifier. The reported task
is whole-sequence classification with oscillatory RNNs, including an
evaluation of phase-shift robustness. This is direct prior art for kernel
embeddings of recurrent trajectories and sequence-classification readouts;
it is not a causal next-token state-transition model or complete-model
equivalence to KSKBL. The exact occupation embedding is invariant to
permutations of the hidden-state list, although the RNN can encode input
ordering in its states. The full four-page official J-STAGE paper was
inspected; its experiments were not reproduced. See
`KERNEL_OCCUPATION_READOUT_SCREEN.md`.

## Temporal-filter gradient propagation

Bingkun Liu, Paul Haider, Federico Benitez, Mihai A. Petrovici, and Walter
Senn, “K-prop: Deep Online Learning by Backpropagating Temporal Kernels,”
[arXiv:2611.12530](https://arxiv.org/abs/2611.12530) (2026), accepted at
[NeurIPS 2026](https://nips.cc/Downloads/2026). K-prop approximates online
gradient propagation for feed-forward leaky networks. It decomposes nested
causal exponential filters into a basis of temporal filters and propagates
their gain coefficients. The paper's “temporal kernel” is a causal filter;
the lag function `g_tau(t - s)` is asymmetric and is not itself a real
positive-definite Mercer kernel. This is adjacent prior art for temporal
filter decomposition and online gradient credit assignment, not an
inference-time RKHS sequence operator or complete-model equivalence to
KSKBL. The full arXiv text was inspected; code and results were not
reproduced. See `TEMPORAL_FILTER_KERNEL_SCREEN.md`.

## Learnable polynomial-kernel Volterra layers

Haoyu Yun, Hamid Krim, and Yufang Bao, “KVNN: Learnable Multi-Kernel
Volterra Neural Networks,” [arXiv:2604.15141](https://arxiv.org/abs/2604.15141)
(2026). The arXiv paper defines the homogeneous polynomial kernel
`K_r(x, x') = (x^T x')^r` and represents truncated Volterra mappings as
finite sums of its sections at learned centers:
`sum_{r,i} gamma_{r,i} K_r(x, w_{r,i})`. It separates orders into parallel
branches and presents the result as convolutional-layer replacements in
image and video models. This directly occupies learned-center, order-wise
polynomial-kernel atoms for higher-order filtering. It does not specify a
causal next-token state update or sequence kernel over prefixes, so this is
component-level overlap rather than complete-model equivalence to KSKBL.
The official NeurIPS 2026 downloads listing includes “kVNN: Learnable
Volterra Network Kernels.” The complete arXiv HTML was inspected; no code or
reported result was reproduced. See `KVNN_PRIOR_ART_SCREEN.md`.

## Memory-weighted ordered path signatures

| Work | Contribution and mechanism | Relation to KSKBL | Conflict |
| --- | --- | --- | --- |
| Alexandre Bloch, Benjamin Walker, Joël Mouterde, Sam Morley, Samuel N. Cohen, and Terry Lyons, 2026, [Extending SSMs with the Exponentially Weighted Signature](https://arxiv.org/abs/2603.19198) | Defines a continuous-time path feature with learnable lift (B), matrix generator (A), causal clock, and matrix-exponential weighting of every increment in ordered signature levels. Gives a tensor-state CDE, modified Chen identity and parallel scan; includes classical signature, EFM, depth-one SSM, and closed-form Mamba/Mamba-2 mappings. | Direct mechanism-family prior art for keyless, causal, learnable memory-weighted high-order sequence features. A finite truncation induces a PSD path kernel via its explicit feature map; this kernel interpretation is a standard derivation, while the paper's learner is a feature layer with readout rather than pairwise dual kernel regression. | Changing the generator, clock, lift, tensor truncation, or scan does not by itself distinguish a KSKBL core. The full feature width is (sum_{n=0}^{q}m^n); no complete-model equivalence to an unspecified KSKBL learner is asserted. See `EWS_PRIOR_ART_SCREEN.md`. |
| Paul P. Hager, Fabian N. Harang, Luca Pelizzari, and Samy Tindel, 2026, [The Volterra Signature](https://arxiv.org/abs/2603.04525) | Defines kernel-weighted ordered iterated path integrals, Volterra–Chen composition, and a positive-semidefinite path kernel that solves a two-parameter integral equation. Exponential-type temporal kernels admit finite-mode tensor-algebra dynamics. | Direct prior art for causal path-history interactions mediated by temporal response kernels and for the induced sequence/path kernel. | The response (K(t,s)) need not be a Mercer kernel; the induced path kernel is PSD by its feature map. Finite response modes do not bound the tensor-algebra state across all orders. Its equations are not asserted equivalent to an unspecified complete KSKBL model. See `VOLTERRA_SIGNATURE_PRIOR_ART_SCREEN.md`. |

Bloch et al. explicitly show that EWS and the Volterra signature coincide at
depth one for a matching exponential kernel and time clock, but differ above
depth one: EWS uses terminal-time weighting and Volterra signature uses
next-vertex-gap weighting. EWS is group-like, while Volterra signature
generally is not. This distinction is part of the audit boundary, not a
candidate contribution.

## Kernel state-space sequence models

Siyahjani et al. (ICME 2014) and Motiian et al. (IEEE TCSVT 2017) model
causal feature trajectories with a finite-dimensional latent linear state
and an RKHS observation equation,
\(x_{t+1}=Ax_t+v_t,\;\phi(y_t)=Cx_t+w_t\). They estimate the observation
subspace with kernel PCA, update its components and state dynamics online,
use kernel parity-space residuals for online segmentation, and compare
trajectory models with a Binet–Cauchy sequence/model kernel. The 2017 paper
reduces the geometrically weighted expected output-inner-product series to
a Sylvester equation under a stated stability condition. This is direct
prior art for a keyless kernelized causal sequence-model family. It is not
complete-model equivalence to an unspecified KSKBL learner: the reported
system targets human-interaction segmentation and recognition and uses its
own feature construction, model estimation, parity tests, pairwise kernels,
and SVM. The equation-level scope and restrictions are in
`KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md`.

The 2017 paper cites Chan and Vasconcelos (CVPR 2005) for probabilistic
kernels over autoregressive visual processes. These antecedents mean that a
generic combination of an RKHS observation map, finite latent dynamics, and
a kernel between modeled sequences is not an available KSKBL novelty claim.
Do not conflate the observation Mercer kernel \(\kappa(y,y')\) with the
separate kernel comparing complete KSS models. No K14 was opened, and no
KSKBL candidate or global novelty claim was created.

## Exact state-space realization of discrete history analyses

Bin Zhou, Rong Gao, and Zhao-Yan Li, “Discrete History Operators: Exact
State-Space Realization for Sequence Memory,”
[arXiv:2611.07396](https://arxiv.org/abs/2611.07396) (2026), characterize
when a prescribed bounded linear analysis of a transported causal history
admits an exact finite-dimensional recurrence. Under surjectivity, exact
closure is equivalent to the factorization
\(\mathcal{K}_{k+1}\mathcal{S}_k=A_k\mathcal{K}_k\), equivalently the
history directions erased now must remain erased after transport. For a
fixed finite horizon, the authors characterize minimum exact augmentations
by a backward-invariant row-space envelope and separately treat minimum
reachable state dimensions for specified future linear tasks. Their
stationary Meixner specialization gives an \(O(N)\) per-input arithmetic
update at fixed state order, while its coordinate scaling has condition
number \(\sigma^{-(N-1)/2}\); no uniform floating-point error guarantee is
established. The \(N=1\) update is the scalar exponential-smoothing
recurrence, matching K0 under an invertible state/output rescaling.

This is direct prior art for exact realization and compression of linear
history analyses. It does not define a Mercer kernel, kernel-dependent
learning objective, or trainable sequence architecture. A PSD Gram kernel
formed afterward from any finite state is only a generic feature kernel.
See `DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md` for the exact scope,
independent closure argument, and KSKBL admission boundary. No K14 was
opened.

## Weighted-automata sequence kernels

Slimane Bellaouar, Hadda Cherroun, Attia Nehar, and Djelloul Ziadi,
“Weighted Automata Sequence Kernel,” *Proceedings of the 9th International
Conference on Machine Learning and Computing* (ICMLC 2017), 48–55,
[DOI: 10.1145/3055635.3056637](https://doi.org/10.1145/3055635.3056637), and
“Weighted automata sequence kernel: Unification and generalization,”
*Knowledge-Based Systems* 212 (2021), article 106654,
[DOI: 10.1016/j.knosys.2020.106654](https://doi.org/10.1016/j.knosys.2020.106654).
The 2017 and 2021 publisher abstracts describe a weighted-automaton
representation of subsequence features and pairwise string-kernel evaluation
through intersection automata; the journal article presents a formalized
extension and reports relations to common sequence kernels and a
sequence-multiset generalization. This is direct prior art for
automata-based sequence-kernel evaluation. The full articles were not
available in this review, so PSD assumptions, equations, and complexity
claims were not independently checked. The abstracts do not establish a
fixed-width causal next-observation learner or complete-model equivalence to
KSKBL. See
`WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md`.

## Linear representations of finite-prefix features

Arrivault et al.'s Sp2Learn paper describes weighted automata as linear
representations and explains the Hankel-rank factorization used to construct
transition operators. This is relevant to any finite-dimensional prefix
feature map with exact affine append transitions: after adjoining a constant
coordinate, those transitions are a linear representation over the finite
alphabet. This is a mechanism-family overlap, not an exact equivalence to
every PSD sequence kernel or kernel learner. The K5 record and
`KERNEL_FEATURE_CLOSURE_CONSTRAINT.md` state the comparison boundary.

Source: Denis Arrivault, Dominique Benielli, François Denis, and Rémi Eyraud,
2017 (PMLR record; PDF copyright line states 2016), [Sp2Learn: A Toolbox
for the Spectral Learning of Weighted Automata](https://proceedings.mlr.press/v57/arrivault16.html),
PMLR 57, 105–119. The official publisher PDF was inspected for linear representations,
Hankel rank, rank factorization, and transition construction.

## Kernel Dynamical Modeling for nonlinear time series

Liva Ralaivola and Florence d'Alché-Buc, “Dynamical Modeling with Kernels for
Nonlinear Time Series Prediction,” *Advances in Neural Information
Processing Systems 16* (NIPS 2003), 129–136,
[official paper record](https://papers.nips.cc/paper_files/paper/2003/hash/8d09e4b85c783cbc30c9b8ae175f2d33-Abstract.html),
[full paper](https://proceedings.neurips.cc/paper_files/paper/2003/file/8d09e4b85c783cbc30c9b8ae175f2d33-Paper.pdf).
The paper embeds observed vectors with a Mercer feature map, learns affine
dynamics in the RKHS feature space by maximum likelihood, projects a finite
training trajectory into its feature span, and uses support vector regression
to approximate the preimage for prediction. It reports Mackey–Glass and
Santa Fe Laser time-series experiments. This is direct component-level prior
art for an operative kernel feature state and causal dynamics. The paper's
finite-sample basis and fixed-delay/vector domain do not establish an
equivalence to a general fixed-width token-sequence architecture. The full
paper was inspected; results were not reproduced. See
`KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md`.

## Kernel analog forecasting for non-Markovian time series

Faheem Gilani, Dimitrios Giannakis, and John Harlim, “Kernel-based prediction
of non-Markovian time series,” *Physica D: Nonlinear Phenomena* 418 (2021),
article 132829, [DOI: 10.1016/j.physd.2020.132829](https://doi.org/10.1016/j.physd.2020.132829),
[arXiv:2007.04286](https://arxiv.org/abs/2007.04286). The paper formulates
future-observable forecasting as conditional-expectation regression from
delay-embedded covariates and analyzes Nyström projection and kernel
smoothing estimators, including a sparse nearest-neighbor realization. It
connects the regression map to delay-embedding theory and the projected
Mori–Zwanzig equation. This is direct prior art for kernel-based forecasting
of partially observed, non-Markovian time series. It uses fixed delay
windows and data-based sample/eigenfunction representations; it does not
specify a learned recurrent state transition or general variable-length
sequence kernel. The sample-based kernel evaluation is not Transformer
self-attention, and its Keyless status is representation-dependent. The
authors' full arXiv preprint was inspected; journal experimental claims were
not reproduced. See `KERNEL_ANALOG_FORECAST_PRIOR_ART_SCREEN.md`.

## Streaming kernel analog forecasting

Dimitris Giannakis, Amelia Henriksen, Joel A. Tropp, and Rachel Ward,
“Learning to Forecast Dynamical Systems from Streaming Data,” *SIAM Journal
on Mathematics of Data Science* 5(1) (2023): 222–250,
[DOI: 10.1137/21M144983X](https://doi.org/10.1137/21M144983X),
[arXiv:2109.09703](https://arxiv.org/abs/2109.09703). The method approximates
a translation-invariant kernel with random Fourier features, then streams
the feature covariance \(C_{xx}=\sum_i\varphi(x_i)\varphi(x_i)^\top\) and
covariate-response cross-covariance \(C_{gx}=\sum_i x_{i+q}\varphi(x_i)^\top\).
A randomized Nyström approximation yields a finite predictor
\(\hat g(y)=W\varphi(y)\). For fixed feature and truncation dimensions, its
forecast cost and model storage do not scale with training-set size; the
paper reports linear-in-sample-count training arithmetic and a lag buffer
for the forecast horizon. This is strong prior art for streaming
kernel-based dynamical forecasting without sample-addressed inference.
Its kernel acts on current covariate/state vectors, and the method does not
define a learned recurrent transition over arbitrary token prefixes. The
authors' complete technical draft and SIAM record were inspected. The paper
reports experiments on Lorenz-63 and Lorenz-96 systems; they were not
reproduced. See `STREAMING_KERNEL_ANALOG_FORECAST_SCREEN.md`.

## SPARE: state-aware recurrent memory compression

Ke Wan, Zaiyi Zheng, and Chen Chen, “SPARE: State-Aware Recurrent Memory
Compression for Efficient Hybrid Language Models,” arXiv:2611.07552v3
(2026-11-30), [v3 full PDF](https://arxiv.org/pdf/2611.07552v3). SPARE estimates a
fixed low-rank right subspace from recurrent-state calibration statistics,
allocates rank budgets across layers and heads, and executes recurrent reads
and writes directly on compact states. Its Mamba-2 instantiation is a
keyless recurrent state-space path under the project's no-token-addressed
retrieval criterion; its Gated DeltaNet path retains projected query/key
retrieval. This is direct prior art for compact fixed-subspace recurrent
states, but not a Mercer or sequence-history kernel, a new learning rule, or
a complete KSKBL learner. The authors report evaluations on OLMo Hybrid 7B
and Granite 4.0 H-Small using NVIDIA A100 GPUs; results were not reproduced.
See `SPARE_PRIOR_ART_SCREEN.md`.

## Recurrent state-rank and compression methods

Several 2026 works establish adjacent or direct prior art for recurrent-state
capacity analysis and compression. Nazari and Rusch, “On State Reduction in
Linear Attention,” ICML 2026, [full paper](https://openreview.net/pdf/40fa78ca89db3dacc3d43914683ebaa184ebdf8b.pdf),
analyze associative-memory rank and readout noise and prune key/query
channels; their Mamba-2 extension is branch-dependent for operational
keylessness. Sun et al., “State Rank Dynamics in Linear Attention LLMs,”
[arXiv:2602.02195](https://arxiv.org/abs/2602.02195), analyze rank dynamics
and post-training pruning in key/query linear-attention models. Menezes and
Kyrillidis, “GHOST,” ICML 2026,
[PMLR paper](https://proceedings.mlr.press/v306/menezes26a.html), score native
Mamba-2 state coordinates from empirical state activity and readout
sensitivity. Shang, Cao, and Han, “Balanced State Subspaces with Spectral
Rank Allocation for Mamba-2 State Compression,”
[arXiv:2610.36617v2](https://arxiv.org/abs/2610.36617), rotate into a joint
empirical write/read subspace and distribute rank across layers. Jiang et
al., “SinkState,” [arXiv:2611.14246](https://arxiv.org/abs/2611.14246), use
online low-rank SVD and buffered consolidation in hybrid-model serving.
These methods do not define a positive-definite kernel over sequence
histories or a kernel-based learning objective. They narrow state-compression
claims but are not complete-model equivalents to an unspecified KSKBL
learner. See
RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md for the mathematical scope.

The same screen covers Ezoe and Sato, “Model Compression Method for S4 with
Diagonal State Space Layers using Balanced Truncation,” *IEEE Access* 12,
116415–116427 (2024), [DOI: 10.1109/access.2024.3446642](https://doi.org/10.1109/access.2024.3446642),
and Schwerdtner, Berman, and Peherstorfer, “Hankel Singular Value
Regularization for Highly Compressible State Space Models,” NeurIPS 2025,
[official record](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c3070c3388552a08a3326f0d28dc2af9-Abstract-Conference.html).
The former applies balanced truncation to S4/DSS and retrains the reduced
model. The latter regularizes the sum of Hankel singular values during SSM
training and later compresses by balanced truncation. These establish
prior art for model-order reduction and train-time spectral shaping of
sequence-state dynamics. A Hankel input/output operator is not, by itself,
a positive-definite similarity kernel on histories.

The screen also covers Gwak, Moon, Ko, and Park, “Layer-Adaptive State
Pruning for Deep State Space Models,” NeurIPS 2024, DOI
[10.52202/079017-0339](https://doi.org/10.52202/079017-0339). LAST uses
subsystem \(\mathcal{H}_\infty\) gains and energy normalization for a
cross-layer state-pruning criterion. It is direct prior art for system-
theoretic state importance and layer-adaptive budgets, not a sequence-kernel
learner. See RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md.

Sakamoto and Sato's 2026 v3 preprint, [“A Deep State-Space Model Compression
Method using Upper Bound on Output Error”](https://arxiv.org/abs/2510.14542), derives a finite-horizon,
layer-weighted output-error bound for cascades of stable LQO systems with
residual connections and LayerNorm, then uses it to guide layerwise model
order reduction. This narrows claims about deriving a deep-SSM compression
budget from layerwise output errors. The authors describe the bound as
potentially conservative. It is neither a minimax prediction-risk result nor
a sequence kernel. The displayed recurrence unrolling was checked for
coefficient consistency, but the theorem proof was not fully audited here and
the reported experiments were not reproduced. See
RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md.

Sakamoto and Sato also published “Compression Method for Deep Diagonal State Space Model Based on H2 Optimal Reduction,” IEEE Control Systems Letters 9 (2025), 2043–2048, DOI [10.1109/LCSYS.2025.3591023](https://doi.org/10.1109/LCSYS.2025.3591023), with an [accepted arXiv manuscript](https://arxiv.org/abs/2507.10078v2). It applies finite-time H2 model-order reduction to complex diagonal SSM blocks in deep diagonal SSMs and evaluates a resulting compression pipeline. This is direct prior art for neural SSM H2 reduction and compression. It is related to, but distinct in scope from, their layer-coupled deep output-error bound: the screened H2 paper targets individual SSM input/output approximation and does not itself establish the later whole-stack bound. Neither paper defines a kernel on token histories.

### Predictive-law states and kernel causal-state evolution

Brodu and Crutchfield, “Discovering Causal Structure with Reproducing-Kernel
Hilbert Space ε-Machines,” *Chaos* 32, 023103 (2022), DOI
[10.1063/5.0062829](https://doi.org/10.1063/5.0062829), represent histories by
predictive equivalence classes and use RKHS embeddings to infer causal
structure and state evolution. This is prior art for the semantic state
“histories with the same conditional future law” together with kernel-based
causal evolution. See the [full preprint](https://arxiv.org/abs/2011.14821).

Boots, Gordon, and Gretton, “Hilbert Space Embeddings of Predictive State
Representations,” UAI 2013, PMLR R11:45–54,
[official proceedings](https://proceedings.mlr.press/r11/boots13a.html),
represent predictive states with conditional RKHS embedding operators and
use kernel methods to estimate, predict, and update those representations.
This is prior art for a causal future-test embedding with observation-driven
updates.

K14's direct-sum cylinder feature is a specific, mathematically explicit
choice of future-law embedding for a finite observation alphabet. This review
does not claim that its exact cylinder kernel is identical to the particular
kernels or empirical estimators in either paper. The overlap is at the
predictive-law state semantics and causal conditioning/evolution mechanism;
the additional Gaussian kernel on that embedding follows the standard
Hilbert-space positive-definite construction of Schoenberg (1938), DOI
[10.1090/S0002-9947-1938-1501980-0](https://doi.org/10.1090/S0002-9947-1938-1501980-0).
K14 supplies no separate learning objective, finite-state update, or
task-level guarantee. See the [K14 derivation](candidates/K14/DERIVATION.md)
and the [kernel causal-state screen](KERNEL_CAUSAL_STATE_SCREEN.md).

### Exact component overlap: weighted common-prefix kernel

Hamzi and Hutter, “Category-Native Solomonoff Approximation: From Algorithmic
Geometry to Kernels, Operators, and Induction,” *Entropy* 28(9), 1005 (2026),
[DOI: 10.3390/e28091005](https://doi.org/10.3390/e28091005), Eq. 16, define
the positive-semidefinite shared-prefix feature kernel
\[
  k(x,y)=\sum_{u\preceq x,y}2^{-|u|}.
\]
This is the same base feature-sum formula as K14's cylinder path kernel.
K14 omits the empty prefix, which changes the kernel by the constant-one
kernel, and extends the convergent series from finite strings to infinite
paths. This is exact component-level overlap in the path kernel, not
equivalence of the paper's broader Solomonoff–Gromov framework or learner to
K14. This result was found in a targeted search for common-prefix kernels;
the search is not exhaustive.

### Kernel distance between predictive laws

Gretton et al., “A Kernel Two-Sample Test,” *Journal of Machine Learning
Research* 13(25), 723–773 (2012), [official paper](https://jmlr.org/papers/v13/gretton12a.html),
show that MMD in an RKHS equals the distance between the two distributions'
mean embeddings and give its kernel-expectation expansion. K14's
\(\|\mu_h-\mu_{h'}\|^2\) is exactly this MMD squared for the cylinder-path
kernel. The outer Gaussian is then a standard Hilbert-space radial kernel.
This is a decomposition into established components, not a new discrepancy
or learning rule.

### Bounded-memory online kernel classifiers

Orabona, Keshet, and Caputo's Projectron and Projectron++ maintain an online
RKHS classifier by projecting new kernel sections onto a support span and
adding sections when the approximation error exceeds a threshold. See the
[ICML 2008 paper](https://doi.org/10.1145/1390156.1390247) and the expanded
[JMLR 2009 treatment](https://jmlr.org/papers/v10/orabona09a.html).
Liao et al.'s Ahpatron uses an example budget, removes half of the support
examples, and projects their classifier contribution onto the remaining
span; it gives mistake bounds for its stated online classification setting.
See the [AAAI 2024 paper](https://doi.org/10.1609/AAAI.V38I12.29284).

These are prior art for bounded-memory kernel hypothesis learning and
support-function compression. They do not define a kernel-induced recurrent
state over causal token prefixes. Replacing each supervised example with a
prefix would retain similarity retrieval against stored support histories,
so it would not satisfy KSKBL's operational Keyless criterion. This is
adjacent mechanism-level prior art, not complete-model equivalence to an
unspecified KSKBL learner. See `BOUNDED_MEMORY_ONLINE_KERNEL_SCREEN.md` and
P106 in `PITFALLS.md`.

### Temporal-kernel recurrent neural networks

Sutskever and Hinton, “Temporal-Kernel Recurrent Neural Networks,” *Neural
Networks* 23(2), 239–243 (2010), DOI
[10.1016/j.neunet.2009.10.009](https://doi.org/10.1016/j.neunet.2009.10.009),
define a recurrent network with all-past connections weighted by learned
exponential lag profiles. The authors rewrite these sums as fixed-width
leaky-integrator recurrences. This is direct prior art for exponential
temporal aggregation and fixed recurrent state. The causal weighting profile
is not symmetric as a function of two time points and is not, by itself, a
Mercer kernel on histories. This is component-level overlap, not complete-
model equivalence to K0 or an unspecified KSKBL learner. See
`TKRNN_PRIOR_ART_SCREEN.md` and P107 in `PITFALLS.md`.

## Finite-dimensional filtering theory and moment closure

Barndorff-Nielsen and Pedersen, “Sufficient Data Reduction and Exponential
Families,” *Mathematica Scandinavica* 22, 197–202 (1968), [DOI:
10.7146/math.scand.a-10883](https://doi.org/10.7146/math.scand.a-10883), prove
Fisher–Darmois–Koopman–Pitman-type results for IID samples. Under their
stated positivity, continuity, and sufficiency assumptions, a continuous
fixed-sample statistic `T: X^n -> R^k`, with `k < n`, implies an
exponential-family density class when `k = 1`; with continuously
differentiable densities, the class has order at most `k`. This is related
to finite-dimensional information reduction, but it does not state the
all-priors Bayesian moment-update problem in
`FINITE_FEATURE_BAYES_CLOSURE.md`: its objects are sufficient statistics of
IID samples, not finite vectors of prior expectations updated by likelihood
multiplication. The publisher PDF is a scanned image in the current access
path. The theorem scope was read from an OCR-indexed reproduction, with the
title, authors, date, and pagination checked against the publisher record;
the OCR route is an access limitation. The result is related prior art, not
an equation-level equivalence or evidence of novelty.

Ferrante and Runggaldier, “On necessary conditions for the existence of
finite-dimensional filters in discrete time,” *Systems & Control Letters*
14(1), 63–69 (1990), [DOI: 10.1016/0167-6911(90)90083-7](https://doi.org/10.1016/0167-6911(90)90083-7),
state that under regularity assumptions the observation, prediction, and
filtering distributions of a finite-dimensional discrete-time filter are
of exponential class. The publisher record and abstract were reviewed; the
full paper was unavailable, so this audit does not claim equation-level
equivalence to the likelihood-moment obstruction.

Sawitzki, “Finite dimensional filter systems in discrete time,”
*Stochastics* 5(1–2), 107–114 (1981), [DOI:
10.1080/17442508108833176](https://doi.org/10.1080/17442508108833176), is an
earlier and particularly close result. The publisher's indexed abstract says
that, under regularity conditions, a finite-dimensional filter system exists
if and only if the conditional distributions involved form exponential
families, and that its filter equation follows from those representations.
The article full text was unavailable. This is direct prior art for the
general finite-dimensional filtering problem; the exact relation to the
specific all-priors finite-moment propositions remains unresolved.

Runggaldier and Spizzichino, “Sufficient conditions for finite dimensionality
of filters in discrete time: a Laplace transform-based approach,”
*Bernoulli* 7(2), 211–221 (2001), [DOI: 10.2307/3318736](https://doi.org/10.2307/3318736),
define a finite-dimensional filter through a selected finite-parameter family
closed under the dynamic Bayes update and construct sufficient conditions for
such families. Their paper is closely related to exact restricted-family
filtering, including exponential-family constructions. Its state-family
restriction differs from the all-priors finite-moment quantifier here, so it
is not marked equivalent. The Project Euclid record and author-affiliated
catalog metadata were checked; the full text inspected for this screen was a
non-publisher mirror.

Hazewinkel, Marcus, and Sussmann, “Nonexistence of finite-dimensional filters
for conditional statistics of the cubic sensor problem,” *Systems & Control
Letters* 3(6), 331–340 (1983), [author-hosted paper](https://ir.cwi.nl/pub/10178/10178D.pdf),
study exact recursive filters for a specific continuous-time stochastic
cubic-sensor model. Their realization and Lie-algebra argument is relevant
background for finite-dimensional filter existence, but it is not the same
as the static discrete Bayesian likelihood proposition in
`FINITE_FEATURE_BAYES_CLOSURE.md`.

Brigo, “A finite dimensional filter with exponential conditional density,”
[arXiv:0901.1952](https://arxiv.org/abs/0901.1952), constructs finite-
dimensional filters for selected continuous-time systems and prescribed
exponential families. The source highlights why a prior-class impossibility
claim must not be extended to every restricted reachable family. Neither
source is asserted equivalent to a KSKBL sequence learner or to the scoped
linear-moment proposition.

## Orthogonal-polynomial and moment-filter direction

Zhao and Sarmavuori, “Stochastic filtering with moment representation,”
[arXiv:2303.13895](https://arxiv.org/abs/2303.13895), represent filtering
distributions by finitely many moments at a selected order, construct
quadrature nodes and weights from moment Gram/Hankel matrices, propagate
through a transition model, and apply each observation by likelihood
reweighting. Their text explicitly gives a recursive filter, a differentiable
approximate likelihood, and per-step costs dominated by Cholesky factorization
or quadrature summation. This is direct prior art for recursive moment-state
filtering. It is not an equation-level match to an unspecified neural
sequence learner, and its quadrature cost can grow rapidly with latent
dimension.

Bordenkircher and Niu, “Polynomial Chaos Expansion Based Nonlinear Filtering
of Stochastic Processes,” [arXiv:2607.16504](https://arxiv.org/abs/2607.16504),
directly recurse polynomial-chaos coefficients for continuous-discrete
tracking. Their prediction uses Galerkin projection of the stochastic
motion update; their observation correction projects a linear minimum mean
square error innovation update into the polynomial basis. This is direct
prior art for coefficient-space recursive filtering, though its update is
not the exact nonlinear Bayes moment update and its task is stochastic
process tracking.

Rosić, Litvinenko, Pajonk, and Matthies, “Sampling-free linear Bayesian
update of polynomial chaos representations,” *Journal of Computational
Physics* 231(17), 5761–5787 (2012), [DOI:
10.1016/j.jcp.2012.04.044](https://doi.org/10.1016/j.jcp.2012.04.044), give
a deterministic Galerkin/PCE representation with an algebraic linear
Bayesian update; the [author-affiliated institutional abstract](https://research.utwente.nl/en/publications/sampling-free-linear-bayesian-update-of-polynomial-chaos-represen/)
identifies the Kalman filter as a low-order case. The publisher page was
inaccessible in the current review path, so this record does not claim a
full-text equation audit.

Nagel and Sudret, “Spectral likelihood expansions for Bayesian inference,”
*Journal of Computational Physics* 309, 267–294 (2016), [DOI:
10.1016/j.jcp.2015.12.047](https://doi.org/10.1016/j.jcp.2015.12.047), also
available as [arXiv:1506.07564](https://arxiv.org/abs/1506.07564), expand a
likelihood in orthogonal polynomials and express posterior statistics using
the expansion coefficients. This is adjacent Bayesian spectral
representation, not a causal sequence filter. Equation-level screen,
limitations, and the resulting research constraint are in
`MOMENT_FILTER_PRIOR_ART_SCREEN.md`.

## Canonical recurrent realizations and state-induced history kernels

Grigoryeva and Ortega, “Dimension reduction in recurrent networks by
canonicalization,” *Journal of Geometric Mechanics* 13(4), 647–677 (2021),
[DOI 10.3934/jgm.2021028](https://doi.org/10.3934/jgm.2021028), also
available as [arXiv:2007.12141](https://arxiv.org/abs/2007.12141), define a
canonical state for causal, time-invariant input/output filters with the
input-forgetting property. Histories are Nerode-equivalent if all finite
common continuations yield identical outputs; the canonical state is the
equivalence class, with append-induced dynamics and a well-defined readout.
For a supplied state-space realization, they reduce to reachable states and
quotient states indistinguishable by any continuation. In the linear fading-
memory case, the canonical linear realization may be infinite dimensional.

Section 5 defines the positive-semidefinite pullback kernel
`K(u, v) = <H^F(u), H^F(v)>_X` from a supplied recurrent state functional.
Its RKHS is isometrically isomorphic to the span of reachable states, and
the representer theorem reduces empirical-risk fitting of a linear readout
to a span of training states/kernel sections. This is direct prior art for
minimal predictive-state realization and state-induced history kernels. It
does not by itself give a kernel-derived state transition, a finite bounded
state, or a constant-cost streaming method. The equation-level comparison
and access scope are recorded in
`CANONICAL_RECURRENT_REALIZATION_SCREEN.md`.

## Stable kernel sequence prediction and causal operator learning

Scandella, Bin, and Parisini, “Kernel-Based Learning of Stable Nonlinear
Systems,” *IEEE Transactions on Automatic Control* (online 2026),
[DOI 10.1109/TAC.2026.3713076](https://doi.org/10.1109/TAC.2026.3713076);
the inspected primary text is [arXiv:2409.10212v2](https://arxiv.org/abs/2409.10212).
They learn a nonlinear finite-lag predictor over past input/output values
and the current input, simulate it as a shift-register state-space system,
and constrain RKHS regularization and kernel hyperparameters to establish
BIBS, ISS, and incremental stability guarantees. This is direct prior art
for finite-lag kernel sequence prediction with stability constraints. It is
not established as equivalent to a KSKBL kernel-driven compressed recurrent
state update; support-vector inference cost is a separate issue.

Van Waarde and Sepulchre, “Kernel-based models for system analysis,” *IEEE
Transactions on Automatic Control* 68(9), 5317–5332 (2023),
[DOI 10.1109/TAC.2022.3218944](https://doi.org/10.1109/TAC.2022.3218944),
also available as [arXiv:2110.11735](https://arxiv.org/abs/2110.11735),
learn causal input-output operators in operator-valued RKHSs and derive
kernel conditions for nonexpansiveness and incremental dissipativity. Their
scattering transformation reduces an incremental integral quadratic
constraint to a small-gain learning condition. This is direct prior art for
stable causal kernel operator learning, but not a specified fixed-size
recurrent neural layer.

These works rule out generic novelty claims based only on kernelized causal
prediction, recurrent finite-lag simulation, or RKHS stability constraints.
They do not establish complete-model equivalence to KSKBL without a
candidate-specific computation graph. The equation-level comparison and
scope limits are recorded in STABLE_KERNEL_SEQUENCE_SCREEN.md.

## Kernel learning on fading-memory sequence histories

Huo, Chaffey, and Sepulchre, “Kernel Modeling of Fading Memory Systems,”
*IEEE Transactions on Automatic Control* 71(3), 2046–2052 (2026),
[DOI 10.1109/TAC.2025.3621991](https://doi.org/10.1109/TAC.2025.3621991);
the equation-level text inspected is [arXiv:2403.11945v4](https://arxiv.org/abs/2403.11945).
They model a time-invariant causal input/output system through its memory
functional from the entire past input to the present output. They define an
RKHS over a fading-memory-weighted Hilbert space of past inputs, learn the
functional with regularized least squares, use a representer expansion over
training histories, and derive conditions for incremental small gain through
Lipschitz regularization. This is direct prior art for kernel-based
sequence-history learning and causal kernel readout. The model does not
provide a fixed-size recurrent state or support-independent streaming cost.
This difference narrows the resource objective; it does not by itself prove
a new algorithm.

Bainier, Chaillet, Sepulchre, and Franci, “State-space fading memory,”
[arXiv:2603.23814v2](https://arxiv.org/abs/2603.23814), is listed by the
authors' institutional record as accepted by *IEEE Transactions on
Automatic Control*. It defines state-space fading memory using a decaying
memory kernel and proves a scoped implication from global delta-ISS to
semi-global input-to-state fading memory for time-invariant systems under
equibounded inputs and compact initial-state sets. It also applies classical
fading-memory approximation results to those state-space systems.

Boyd and Chua, “Fading Memory and the Problem of Approximating Nonlinear
Operators with Volterra Series,” *IEEE Transactions on Circuits and Systems*
32(11), 1150–1171 (1985),
[Stanford record and paper](https://stanford.edu/~boyd/papers/fading_volterra.html),
prove approximation results for fading-memory operators. In discrete time,
the result includes approximation by finite-window nonlinear moving-average
operators with polynomial readouts. These sources establish the general
fading-memory functional, stability-to-fading-memory relations under stated
conditions, and finite-window approximation as prior art. The equation-level
comparison and access notes are in STABLE_KERNEL_SEQUENCE_SCREEN.md.

## Recursive positive-definite sequence kernels from reservoirs

Ce Wang, “Emergent Recursive Kernels in Quantum Reservoir Computing,”
[arXiv:2610.34430v1](https://arxiv.org/abs/2610.34430), posted
2026-10-25; [primary HTML](https://arxiv.org/html/2610.34430). For a fixed
input writer followed by an independently sampled
Haar unitary reused across the sequence, the paper derives the large-
reservoir-dimension, fixed-history-length recursion
\(\kappa_t=b(u_t,v_t)+a(u_t,v_t)\kappa_{t-1}\), with zero initial kernel.
The paired-input functions \(a\) and \(b\) are positive-semidefinite kernels,
so the recurrence defines a positive-definite kernel on sequence histories.
After the local coefficients are available, evaluation costs \(O(L)\) scalar
operations per pair of length-\(L\) histories. For finite reservoir
dimension, the paper gives a fixed-length root-mean-square error scaling of
\(O(D^{-1})\), with constants that may depend on length. The supplement
also specifies the exact finite-device reservoir update
\(M_t=V[J_{u_t}+\Psi_{u_t}(M_{t-1})]V^{\dagger}\), a fixed-dimensional
traceless Hermitian state (at most \(D^2-1\) real coordinates), and a linear
readout. It also derives primal feature solvers. Therefore it does provide
support-independent prediction after fitting for the finite reservoir, and
for the Haar feature map at a fixed history length. In the reported generic
rank-(2, 3) case, the Haar feature width grows as \(3^L-1\), so that
expansion is not a bounded-width state for unbounded sequence lengths. The
physical update is a fixed quantum reservoir, not a trainable classical
neural transition; the coordinate count does not by itself give a fixed-bit
memory bound without a precision model. The experiments' use of a dual kernel
solver must not be summarized as support-dependent inference in every
formulation.

This is direct prior art for scalar recursive temporal kernels with
input-dependent retention and injection, and for kernelized fixed-state
sequence prediction through a finite reservoir and linear readout. The
finite-device state kernel \(k_{D,L}(u,v)=\operatorname{Tr}(M_L(u)M_L(v))/D\)
is an inference-time feature kernel; the causal update and linear readout use
no token-addressed query-key retrieval. The model therefore satisfies the
project's broad Keyless, Sequence, Kernel-Based, and Learning descriptors.
This broad category is established prior art, not an available novelty
claim. It does not establish full-model equivalence to every KSKBL candidate, but a
candidate with the same paired-history recurrence, finite-reservoir
state/readout mechanism, or a reparameterization of either cannot claim that
mechanism as its core contribution. The paper is an arXiv preprint; its
reported experiments were not reproduced. Equation-level scope and
assumptions are recorded in STABLE_KERNEL_SEQUENCE_SCREEN.md.

## Kernel gamma filters and recursive RKHS filters

Gustavo Camps-Valls, Jordi Muñoz-Marí, Manel Martínez-Ramón, Jesús
Requena-Carrión, and José Luis Rojo-Álvarez, “Learning non-linear time-scales
with kernel gamma-filters,” *Neurocomputing* 72(4–6), 1324–1328 (2009),
[DOI 10.1016/j.neucom.2008.10.004](https://doi.org/10.1016/j.neucom.2008.10.004).
The primary full text defines a `P`-tap causal gamma-filter state with
recursive IIR updates and a kernel-SVM readout over filtered histories. It
constructs summation, tensor-product, and cross-information composite
kernels to model nonlinear relationships across time scales. This is direct
prior art for fixed multiscale recurrent memory with a kernel sequence
readout and cross-scale kernel interactions. The kernel-SVM readout depends
on the support-vector set; it is not a support-independent fixed-size
predictor. The paper's experiments were not reproduced. See
`KERNEL_GAMMA_FILTER_SCREEN.md`.

Devis Tuia, Gustavo Camps-Valls, and Manel Martínez-Ramón, “Explicit
Recursivity into Reproducing Kernel Hilbert Spaces,” *ICASSP 2011*,
[DOI 10.1109/ICASSP.2011.5947266](https://doi.org/10.1109/ICASSP.2011.5947266).
The author-posted full text defines an RKHS gamma-filter and recursive
per-tap Gram kernels. This is equation-level prior art for recursively
filtered Hilbert-space sequence representations and their kernelized
readout.

Steven Van Vaerenbergh, Simone Scardapane, and Ignacio Santamaría,
“Recursive Multikernel Filters Exploiting Nonlinear Temporal Structure,”
*EUSIPCO 2017*,
[arXiv:1706.03533](https://arxiv.org/abs/1706.03533),
[conference full text](https://www.eurasip.org/Proceedings/Eusipco/Eusipco2017/papers/1570343448.pdf),
[DOI 10.23919/EUSIPCO.2017.8081696](https://doi.org/10.23919/EUSIPCO.2017.8081696).
The paper gives a corrected recursive Gram formula (noting a missing sum in
Tuia et al.'s 2014 journal Eq. (13)) and adaptively combines the per-tap
kernels in batch and online learning. This is direct prior art for adaptive
weighting or selection of the RKHS gamma-filter's temporal scales. Page
numbers conflict across the accessible proceedings PDF and catalog records,
so they are omitted here. No source-reported experiment was reproduced.

Devis Tuia, Jordi Muñoz-Marí, José Luis Rojo-Álvarez, Manel Martínez-Ramón,
and Gustavo Camps-Valls, “Explicit Recursive and Adaptive Filtering in
Reproducing Kernel Hilbert Spaces,” *IEEE Transactions on Neural Networks
and Learning Systems* 25(7), 1413–1419 (2014),
[DOI 10.1109/TNNLS.2013.2293871](https://doi.org/10.1109/TNNLS.2013.2293871).
The institutional abstract states that the work defines recursivity in an
RKHS, recursively computes dot products without preimaging or a training
dataset, and demonstrates the construction for a gamma-filter. Its 2011
conference precursor has accessible full equations, but the 2014 expanded
journal article's exact changes remain unreviewed. See
`KERNEL_GAMMA_FILTER_SCREEN.md`.

Mouattamid and Schaback, “Recursive Kernels,” *Analysis in Theory and
Applications* 25(4), 301–316 (2009),
[DOI 10.1007/s10496-009-0301-y](https://doi.org/10.1007/s10496-009-0301-y),
derive recursively defined kernels for nested native-space subspaces and
kernel interpolation. This is recursive RKHS/interpolation mathematics,
not a temporal sequence-kernel update; do not conflate the two.

## Finite-rank sequence functions and weighted automata

J. W. Carlyle and A. Paz, “Realizations by Stochastic Finite Automata,”
*Journal of Computer and System Sciences* 5(1), 26–40 (1971),
[DOI 10.1016/S0022-0000(71)80005-3](https://doi.org/10.1016/S0022-0000(71)80005-3).
The publisher record and abstract were inspected. The paper relates finite
rank of string functions to finite-state sequential realizations; its full
equation-level details were not independently reviewed here.

Michel Fliess, “Sur divers produits de séries formelles,” *Bulletin de la
Société Mathématique de France* 102, 181–191 (1974),
[DOI 10.24033/bsmf.1777](https://doi.org/10.24033/bsmf.1777).
Bibliographic metadata and the archived article record were inspected.

Clara Lacroce, Borja Balle, Prakash Panangaden, and Guillaume Rabusseau,
“Optimal Approximate Minimization of One-Letter Weighted Finite Automata,”
*Mathematical Structures in Computer Science* 34(8), 807–833 (2024),
[DOI 10.1017/S0960129524000276](https://doi.org/10.1017/S0960129524000276).
The full text states the Carlyle–Paz/Fliess theorem: a real-valued function
on finite strings has a weighted-automaton realization if and only if its
Hankel matrix has finite rank, with rank equal to the minimum state count.
This is prior art for exact finite-state affine prefix computations after
homogenization. It does not itself define a Mercer kernel or KSKBL learning
objective. See FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md.

Mihály Petreczky, Roland Tóth, and Guillaume Mercère, “Realization Theory
for LPV State-Space Representations with Affine Dependence,” *IEEE
Transactions on Automatic Control* 62(9), 4667–4674 (2017),
[DOI 10.1109/TAC.2016.2629989](https://doi.org/10.1109/TAC.2016.2629989).
The author manuscript was inspected for linear parameter-varying
state-space models with affine static dependence on continuous scheduling
variables, the impulse-response assumptions, the Hankel-rank realization
condition, and the minimal-state result. This is direct control-theoretic
prior art for that restricted input-conditioned linear mechanism, not a
complete-model equivalence to a neural sequence learner or a Mercer-kernel
learning rule.

Vincent Verdult and Michel Verhaegen, “Kernel Methods for Subspace
Identification of Multivariable LPV and Bilinear Systems,” *Automatica*
41(9), 1557–1565 (2005),
[DOI 10.1016/j.automatica.2005.03.027](https://doi.org/10.1016/j.automatica.2005.03.027).
The publisher abstract and hosted article body were inspected. The method
computes an \(N\times N\) sample Gram matrix to avoid explicitly constructing
exponentially large LPV/bilinear regression matrices, uses regularized
least-squares state-sequence reconstruction, and then estimates the
state-space model. The kernel is used in identification; the inference
equations are an LPV state-space recurrence. Its experiments were not
reproduced. See KERNEL_LPV_SUBSPACE_PRIOR_ART_SCREEN.md.

Felipe Tobar, Petar M. Djurić, and Danilo P. Mandic, “Unsupervised
State-Space Modelling Using Reproducing Kernels,” *IEEE Transactions on
Signal Processing* 63(19), 5210–5221 (2015),
[DOI 10.1109/TSP.2015.2448527](https://doi.org/10.1109/TSP.2015.2448527).
The [author-accepted manuscript](https://api.repository.cam.ac.uk/server/api/core/bitstreams/afddb867-fc94-454f-9b3e-8f4c8fd6132a/content)
defines a latent transition as a finite sum of Gaussian-kernel sections
centered at support states. Its online method
updates posterior mixing weights with particle filtering and pseudo-marginal
Markov chain Monte Carlo (MCMC) and can add support states as the observed
process evolves. With fixed centers, its Gaussian-kernel sum is algebraically
a fixed-center radial basis function (RBF) expansion. This is
direct prior art for online RKHS-parameterized state transitions. The
growing dictionary does not establish fixed-size recurrent memory, and the
probabilistic latent state-space model is not complete-model equivalence to
a neural sequence layer. See
`KERNEL_TRANSITION_STATE_SPACE_PRIOR_ART_SCREEN.md`.

## Kernel recurrent systems and KRTRL

Pingping Zhu, 2013, [Kalman Filtering in Reproducing Kernel Hilbert
Spaces](https://ufdcimages.uflib.ufl.edu/UF/E0/04/53/86/00001/ZHU_P.pdf), PhD
dissertation, University of Florida, Appendix E. The Kernel Recurrent System
uses a product-RKHS state transition and online Kernel Real-Time Recurrent
Learning (KRTRL). Its representer expansion over prior state-input pairs means
the current pair is evaluated against an accumulated support set through a
product of positive-definite kernels. This is direct mechanism-family prior art
for kernel-dependent recurrent transitions and online recurrent learning. The
numeric hidden vector is fixed width, but support, coefficients, and
sensitivities grow with the sample count; the paper reports per-step work linear
in that count. The support-indexed kernel read is not a clear pass under the
project's strict Keyless criterion. This is not complete-model equivalence to an
unspecified KSKBL core. Full equation-level scope and limits are in
research/KERNEL_RTRL_PRIOR_ART_SCREEN.md; see P140.

## Temporal eligibility traces and recurrent-gradient approximations

Christopher Roth, Ingmar Kanitscheider, and Ila Fiete, 2019, [Kernel RNN
Learning (KeRNL)](https://openreview.net/pdf?id=ryGfnoC5KQ), ICLR. KeRNL
approximates the recurrent influence tensor by a learned sensitivity factor
times an eligibility trace with a per-unit exponential lag filter. Its “kernel”
K(τ, γ) = exp(−γτ) is used in the training rule; it is not defined as a
symmetric positive-definite pairwise kernel on inputs, states, or histories, and
it does not participate in the RNN's inference-time state update. It is adjacent
prior art for online RNN learning and low-memory credit assignment, not a KSKBL
kernel-based forward operator. Marschall, Cho, and Savin (2020) classify KeRNL
as an implicit RTRL approximation with O(n²) memory and computation for hidden
width n. Their peer-reviewed analysis was also inspected: [A Unified Framework
of Online Learning Algorithms for Training Recurrent Neural
Networks](https://jmlr.org/papers/volume21/19-562/19-562.pdf). See
KERNL_PRIOR_ART_SCREEN.md and P141.

## Orthogonal fixed-slot memory updates

Mahdi Karami, Razvan Pascanu, and Vahab Mirrokni, [*Lattice: Learning to
Efficiently Compress the Memory*](https://arxiv.org/abs/2504.05646), arXiv
preprint 2504.05646, version 2 (2025). The paper derives an online gradient
update for a normalized-column decoder over a fixed-size state matrix. Its
per-column gradient projects a reconstruction residual onto the tangent space
orthogonal to that column, and the model reads memory using a query/retrieval
vector. The authors frame the state as compressed key-value memory and form a
latent code with a learned key projection. This is direct prior art for
orthogonal state-slot updates and online reconstruction-gradient memory, but
not a strict Keyless mechanism or a positive-definite sequence-kernel
inference operator. Its equation does not by itself imply orthogonality to the
joint span of all memory slots. No complete-model equivalence to a KSKBL core
is asserted. The arXiv v2 full text was inspected; results were not
independently reproduced. See
`ORTHOGONAL_STATE_RECURRENCE_PRIOR_ART_SCREEN.md` and P142.

## Dynamical kernel attention and bounded evidence

Peter Racioppo, [*Dynamical Kernel Attention: Estimating the Present from a
Record of the Past*](https://arxiv.org/abs/2610.24026), arXiv:2610.24026v2
(2026). The paper derives query/key attention scores and value updates from a
stationary linear SDE, with lag-dependent transport, covariance, robust
Student-t weights, and a null slot. For stable heads it proves a bounded
per-head cache-eviction error under bounded-value and lag-occupancy assumptions.
The layer still uses explicit Q/K/V projections and query-to-token-key reads;
its pairwise causal attention is not a fixed-state Keyless operator under the
repository criterion. The displayed score is not defined or proved as a
symmetric Mercer kernel on histories. DKA is direct prior art for dynamical
attention weights, bounded evidence, abstention, and cache-window guarantees,
not complete-model equivalence to KSKBL. The arXiv v2 equations were inspected;
reported experiments were not reproduced. See
`DYNAMICAL_KERNEL_ATTENTION_PRIOR_ART_SCREEN.md` and P143.

## Algebraically periodic recurrent operators

Kostadin Yotov, [“Algebraically Periodic RNN Cells with Algebraic-Metric
Stabilization—Trainable Exact Finite-Order Kernels via Orthogonal
Conjugation”](https://doi.org/10.3390/math14234494), *Mathematics* 14(23),
4494 (2026), published 2026-12-05. AP-D parameterizes a recurrent matrix by
diagonal similarity D^(-1) P D; AP-Q uses orthogonal conjugation Q P Q^T
with Givens rotations. Given P^k = I, the corresponding family preserves
the finite-order identity, and AP-Q also preserves orthogonality and unit
spectral norm when P is orthogonal. The model uses a fixed-width RNN state
without token-addressed retrieval. Here “recurrent kernel” means the matrix
operator W, not a Mercer/RKHS kernel on sequences; the paper does not
specify a PSD sequence kernel that determines the inference operator. This
is prior art for trainable finite-order recurrent operators and orthogonal
conjugacy, not a strict KSKBL Kernel-Based core or complete-model equivalence.
The publisher full text was inspected; experiments were not reproduced. See
`ALGEBRAICALLY_PERIODIC_RNN_PRIOR_ART_SCREEN.md`.

## Constant-memory linear attention with learned features

Zeyuan Liu, Haoxiang Du, and Jonas Eriksson, “Achieving Constant Memory
Complexity in Long Context Transformers Through Linear Attention,” *Academic
Journal of Applied Sciences* 1(3) (2026), published 2026-05-19,
[doi:10.54097/drkv6s13](https://doi.org/10.54097/drkv6s13). The paper uses a
learned feature map, recurrent key-value sufficient statistics, a decay or
data-dependent gate, state normalization, and a fixed local window. Its
state read `phi(q_t)^T S_t` expands to
`sum_{j<=t} gamma^(t-j) <phi(q_t), phi(k_j)> v_j`. The underlying
non-decayed feature-state and query-read identity already appears in
Katharopoulos et al.'s [ICML 2020 derivation](https://proceedings.mlr.press/v119/katharopoulos20a.html).
This is established linear-attention algebra, not a new KSKBL core. The state
is fixed in sequence length, but its query-conditioned read is token-key-addressed
under the repository's full-function Keyless criterion. The feature inner
product is PSD, which does not ensure nonnegative scores. In the stated
LayerNorm(softplus(.)) map, centered LayerNorm can produce mixed-sign
coordinates, so the text's softplus-based positive-normalizer claim does not
follow as written. The paper's benchmark results were not reproduced. See
`CONSTANT_MEMORY_LINEAR_ATTENTION_SCREEN.md` and P145.

## Data-informed random features for dynamical-system maps

Pinak Mandal and Georg A. Gottwald, “Learning dynamical systems with
hit-and-run random feature maps,” *Nature Communications* 16, 5961 (2025),
[doi:10.1038/s41467-025-61195-1](https://doi.org/10.1038/s41467-025-61195-1).
The paper fits complete, noise-free Markov states to their next states with a
fixed tanh feature map and a ridge-trained output. It selects internal feature
weights by hit-and-run sampling from data-informed regions that avoid chosen
linear and saturated activation regimes, and adds tendency skips, separately
fitted depth, and spatial localization. A fixed finite feature map induces a
PSD state-domain kernel and its ridge solution has the standard dual form.
The method repeatedly applies a learned one-step dynamical map over complete
Markov states; it does not specify a separate learned history state for
arbitrary input sequences. It is close prior art for the restricted
state-to-next-state prediction task, but this record does not decide whether
that task alone meets every KSKBL admission condition or claim complete-model
equivalence. The source's results and code were not reproduced or used. See
`HIT_AND_RUN_RANDOM_FEATURE_MAP_PRIOR_ART_SCREEN.md` and P146.

## Recurrent neural network NTK limits on ergodic data

Samuel Chun-Hei Lam, Justin Sirignano, and Konstantinos Spiliopoulos,
“Kernel Limit for a Class of Recurrent Neural Networks Trained on Ergodic
Data Sequences,” arXiv:2308.14555v4 (submitted 2023; version 4 revised
2026-01-14), [arXiv record](https://arxiv.org/abs/2308.14555). The paper
analyzes a simplified Elman-style RNN trained online on Markovian data. It
derives an infinite-dimensional output-functional ODE whose training limit
contains an NTK bilinear form over test functions. The forward hidden state
still follows a learned recurrent transition that consumes the previous
hidden state. This is prior art for RNN training limits, online learning on
ergodic sequences, and NTK analysis; the kernel appears in the limiting
training dynamics, not as a new inference-time keyless sequence operator.
This is partial mathematical component overlap and a terminology boundary,
not candidate-level equation equivalence. The theorem assumptions and
reported results were not independently verified or reproduced. See
`RNN_NTK_ERGODIC_DATA_PRIOR_ART_SCREEN.md` and P147.

## Polynomial tensor-power recurrent updates

Hejia Qiu, Chao Li, Ying Weng, Zhun Sun, Xingyu He, and Qibin Zhao,
[“On the Memory Mechanism of Tensor-Power Recurrent Models”](https://proceedings.mlr.press/v130/qiu21a.html), AISTATS 2021, PMLR
130:3682–3690. The paper defines a degree-\(p\) polynomial recurrent
transition \(h_t=G\cdot(x_t,h_{t-1})^{\otimes p}\), studies memory and
stability, and learns a real-valued degree through a symmetric tensor
factorization. For \(p=2\), any coordinate-wise quadratic state transition
can be represented with a symmetric coefficient tensor after adding a
constant coordinate. K3 and K13's state updates are therefore restricted
instances at the recurrence level when their displayed states are used, and
the same linear readout gives function-class containment for the
sequence-to-output map. This does not identify the papers' training
algorithms or kernel-learning interpretations. The paper's global Jacobian
result applies on an unbounded state/input domain under its nonzero-block
condition; it does not imply divergence on every bounded trajectory.
Reported experiments were not reproduced. See
`TENSOR_POWER_RNN_PRIOR_ART_SCREEN.md` and P148.

## Renewal-age hazard estimation and survival kernels

Ali Caner Türkmen, Tim Januschowski, Yuyang Wang, and Ali Taylan Cemgil,
[“Forecasting intermittent and sparse time series: A unified probabilistic
framework via deep renewal processes”](https://doi.org/10.1371/journal.pone.0259764),
*PLOS ONE* 16(11), e0259764 (2021), define discrete-time renewal processes,
the hazard \(\Pr(Q=k\mid Q\ge k)\), and self-modulating renewal models; their
neural variants use recurrent networks to modulate conditional interarrival
distributions. María Luz Gámiz and Bo Henry Lindqvist,
[“Nonparametric estimation in trend-renewal processes”](https://doi.org/10.1016/j.ress.2015.08.015),
*Reliability Engineering & System Safety* 145, 38–46 (2016), develop
kernel-smoothed nonparametric estimation involving the renewal hazard.
George H. Chen, [“Survival Kernets: Scalable and Interpretable Deep Kernel
Survival Analysis with an Accuracy Guarantee”](https://jmlr.org/papers/v25/22-0667.html),
*JMLR* 25(40):1–78 (2024), Eq. (2.2), estimates a discretized hazard using a
kernel-weighted event count over a kernel-weighted at-risk count. These are
direct prior-art constraints on a renewal-age kernel hazard. The comparison
is at the state/hazard or estimator-component level; no full-model
equivalence is asserted. Douma, Mokkadem, and Pelletier,
[“Online estimation of hazard rate under random censoring”](https://doi.org/10.1016/j.jspi.2017.10.011),
*Journal of Statistical Planning and Inference* 196, 87–104 (2018),
introduce a recursive kernel hazard estimator for independently right-censored
observations. The publisher abstract and indexed introduction were inspected;
the full article equations were unavailable, so no equation-level equivalence
is claimed. Aurouet and Patilea,
[“Continuously updated estimation of conditional hazard functions”](https://doi.org/10.1007/s10985-025-09686-7),
*Lifetime Data Analysis* 32(1), 5 (2026; arXiv:2503.08356), use recursive
kernel smoothing for conditional hazard estimation. Musta and Patilea,
[“Anytime-valid inference for conditional hazard and survival functions with
streaming data”](https://arxiv.org/abs/2611.22477) (2026 preprint), develop
one-pass inference for hazard functions using recursive kernel, series, and
histogram learners. Their observations form a statistical data stream, not
an autoregressive token history; one-pass estimators may retain a number of
averages that grows with the sample count. These works constrain generic
recursive/streaming hazard novelty claims but do not establish complete-model
equivalence to a KSKBL neural sequence layer. See
`candidates/K16/DERIVATION.md` and
`K16_STREAMING_HAZARD_PRIOR_ART_SCREEN.md`.
For the Gaussian example, Micchelli's strict-positive-definiteness result
implies unbounded exact feature rank on distinct ages; this constrains exact
finite-feature compression but does not rule out nonlinear encoders or
approximation. A capped age domain has an exact per-age count-table
realization. See `K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md`.

## Associative kernel-state composition boundary — 2026-12-05

Liang et al. (NeurIPS 2019) define a fixed-width recurrent kernel memory
whose nonlinear recurrence is sequential as written. Bloch et al. (2026)
define exponentially weighted path signatures with finite tensor truncation
and a modified Chen identity enabling parallel scans; their feature map
induces a PSD sequence kernel. Hager et al. (2026) define Volterra signatures
with kernel-weighted ordered path interactions, a Volterra–Chen identity,
and an induced path kernel. Tóth et al. (2025) define random Fourier
signature features with fixed-truncation causal streaming updates and
PSD feature inner products. These are direct component/mechanism-family
constraints on any broad keyless kernel-state/scan claim, not proof of
complete-model equivalence or global novelty. See
`ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md`.

## Nonlinear parallel-training routes — 2026-12-05

Lim et al. (ICLR 2024) introduced DEER for parallel nonlinear sequence
evaluation using a fixed-point formulation and parallel Newton method;
Gonzalez et al. (NeurIPS 2024) analyzed scaling and stability and proposed
quasi-Newton and stabilized variants. Their paper reports `O(T D^3)` work
and `O(T D^2)` memory per dense iteration. Danieli et al. (ICLR 2026)
develop ParaRNN, using Newton iterations and parallel reductions for
nonlinear recurrent cells. Hess et al. (2026) develop GTF-DEER for
dynamical-system reconstruction. Gaudreault and Mao (2026) describe a
balanced-tree Parallel Recursive LSTM; this changes the left-fold
computation, and only the abstract was inspected. These are prior art for
parallel nonlinear recurrence, not positive-definite sequence kernels or
complete KSKBL models. No reported results were reproduced. See
`NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md`.

## Recurrent models as signature-RKHS predictors — 2026-12-05

Fermanian et al. (NeurIPS 2021) show, under smoothness and summability
conditions, that outputs of a broad class of RNNs are approximated by linear
functionals of time-augmented path signatures in an RKHS, with an
`O(1/T)` discretization term. The induced signature kernel is PSD by its
feature-map definition. This is prior art for broad claims that a Keyless
recurrent sequence predictor can be framed as a kernel method. The result is
a representation theorem, not a bounded-memory online kernel-state update or
a complete KSKBL model. It must be considered alongside Tino's temporal
feature-space analysis, recurrent kernel machines, and signature-kernel work.
No KSKBL candidate or novelty conclusion follows. See
`RNN_SIGNATURE_RKHS_PRIOR_ART_SCREEN.md` and the K13 records.

## Kernel operability and induced-kernel boundary — 2026-12-05

For any predictor `f` on sequence prefixes, `k_f(u, v) = f(u) f(v)` is a
rank-at-most-one PSD kernel; any finite-dimensional recurrent state also
induces an inner-product PSD kernel. These elementary constructions are
mathematical tautologies, not operative kernel algorithms. The KSKBL gate now
requires an explicitly defined sequence kernel or feature operator to enter
the causal state update or inference-time read, with a PSD proof and a
query-addressing audit. This is a project screening rule, not a new theorem
or algorithm. See `KERNEL_OPERATIONALITY_GATE.md` and P160.

## Sparse online Koopman operator learning — 2026-12-05

| Source | Mechanism | KSKBL relation | Inspection scope |
| --- | --- | --- | --- |
| Boya Hou, Sina Sanjari, Nathan Dahlin, Alec Koppel, and Subhonmesh Bose, [Nonparametric Sparse Online Learning of the Koopman Operator](https://arxiv.org/abs/2405.07432v4), arXiv:2405.07432v4 (last revised 2026-04-15). The lead author's page lists it as to appear in SICON 2026. | Learns a Koopman/conditional-mean-embedding operator from successive samples of a Markov trajectory using stochastic operator gradient descent. Each iterate has a double support expansion \(U_t=\sum_{i,j\in\mathcal I_t} W_t^{ij}\phi(x_i^+)\otimes\phi(x_j)\). Online sparsification projects against the retained tensor-product dictionary and adds a sample pair when the projection error exceeds a threshold. | Direct prior art for kernel-based online dynamics-operator learning, sparse sample-centered RKHS operators, and trajectory-stream training. It learns an operator on a supplied physical Markov state rather than a fixed-size summary of arbitrary token history. The adaptive dictionary has no hard size cap; query evaluation is a kernel expansion over support states. This is mechanism-family overlap, not full-model equivalence to a KSKBL candidate. | Official arXiv v4 full HTML inspected, including Sections 1–7, the sparse update, and convergence assumptions. The lead author's page was checked for venue status. Numerical results were not reproduced. See `KOOPMAN_SPARSE_ONLINE_PRIOR_ART_SCREEN.md` and P163. |

## History-space shift-append prediction — 2026-12-05

Lennon J. Shikhman's [HS-FNO: History-Space Fourier Neural Operator for
Non-Markovian Partial Differential Equations](https://arxiv.org/abs/2605.09523)
(arXiv v2, 2026) represents a delay-PDE state as a finite history segment,
predicts only the newly exposed future slice with a Fourier neural operator,
and shifts the known history exactly. This is direct prior art for
finite-window history transport and adjacent prior art for non-Markovian
sequence prediction. The paper does not define an RKHS Mercer sequence
kernel or a fixed-size state for arbitrary token prefixes. Its result does
not establish exact complete-model equivalence to a KSKBL candidate, and no
reported experiment was reproduced. See
`HISTORY_SPACE_SHIFT_APPEND_PRIOR_ART_SCREEN.md` and P164.

## Replay-free recurrent state migration — 2026-12-05

Khizar Qureshi, [“Information Limits of Replay-Free Recurrent State
Migration”](https://arxiv.org/abs/2611.19345v2), arXiv:2611.19345v2 (2026),
characterizes the continuous auxiliary memory needed to recover the local
order-k response of affine recurrent models after a transition replacement
is revealed. The result is scoped to that post-streaming migration task;
its exact-coordinate and fixed-query tolerance bounds do not automatically
apply to finite-alphabet fixed-model sequence prediction. The source does
not define a positive-definite sequence kernel or a KSKBL learning rule.
No experiments were reproduced. See
`REPLAY_FREE_STATE_MIGRATION_PRIOR_ART_SCREEN.md` and P165.

## Fixed-matrix associative recall — 2026-12-05

Samuel Larson, [“Constant-Memory Recall: Learned Associations in a Fixed
Matrix State”](https://arxiv.org/abs/2610.00232), arXiv:2610.00232v1 (2026),
reports a DeltaNet variant trained on a restricted 32-binding successor
recall task. Its fast-weight write uses key/value vectors and its read
multiplies the state by a query vector, so it is adjacent prior art for
fixed-state associative recall but does not meet KSKBL's strict Keyless
criterion or define an operative Mercer sequence kernel. The 32 KiB figure
counts two recurrent matrices and excludes fixed token-specific bias tables
and other inference memory. The reported task result is not a matched-budget
efficiency comparison or a general capacity result. The screen inspected the
official v1 full text; experiments were not reproduced. See
FIXED_MATRIX_ASSOCIATIVE_RECALL_PRIOR_ART_SCREEN.md and P166.

## Weighted-automata sequence-kernel source access update — 2026-12-05

A targeted search located Slimane Bellaouar's 2018 doctoral thesis,
“Noyaux de mots et d’arbres : efficacité et unification”
(HAL tel-01832502), whose indexed contents include the GASWA chapter and
weighted-automaton intersection evaluation of gappy-subsequence kernels.
This adds source-lineage evidence for the authors' 2017 conference framework
and 2021 journal formalization. The direct HAL document endpoint was denied
in the available reader, and the author-uploaded Academia preview has
corrupted placeholder extraction. The excerpts were used to locate the
chapter, not to verify equations or proofs. The screen remains limited to
mechanism-family prior art; no complete causal-learner equivalence is
claimed. See WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md and P167.

## Process composition and recurrent sequence updates

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Shanfeng Hu, “Proc-to-Spec: A Functorial Map of Network Processes,” [official full text](https://openreview.net/pdf?id=pT84Ii6igG), Transactions on Machine Learning Research (February 2026) | Defines graph states and dissipative process morphisms, then maps graph states to Laplacian eigenspaces. It defines an “Entangled State-Update Model” with z_(t+1) = F(Phi(G_(t+1)), z_t), and argues that generic recurrent models fail identity and composition when an unchanged graph or a direct endpoint update is compared with a recurrent update path. | Adjacent theory for process semantics and recurrent path composition. Under the free observation-word category, any deterministic recurrent transition extends by composition and maps the empty word to identity. The negative result is scoped to models required to factor through an endpoint-only process representation that identifies different paths. It defines no sequence kernel or kernel-based learning mechanism and is not a KSKBL equivalent. | Official TMLR/OpenReview full text inspected for Sections 3.1, 3.3, 4.2, and Appendix A.2–A.3. This was a scoped mathematical audit of the recurrent-model comparison, not a review of the entire framework, its code, or its experiments. No results were independently reproduced. See FUNCTORIAL_PROCESS_SEQUENCE_AUDIT.md and P168. |

Theorem 2 explicitly uses the paper's state-pair category: the direct arrow
from G1 to G3 is treated as the composite process p2 composed with p1.
Accordingly, the audit reads the result as failure of generic recurrent
updates to factor through that endpoint-only process representation. The
paper does not establish that recurrent state transitions fail to compose
on their actual observation paths. See FUNCTORIAL_PROCESS_SEQUENCE_AUDIT.md.
## PrO filtering via kernel mean embedding dynamics — 2026-12-05

Wang and Nüsken, [“Measure Transport with Kernel Mean Embeddings”](https://arxiv.org/abs/2401.12967v2), derive KME-dynamics for transporting
particle approximations along a tempered Bayesian path. Their kernelized
continuity equation uses a positive-definite kernel on latent state values;
the quadratic-kernel case recovers Kalman-Bucy filtering under stated
assumptions. They also identify a special-case relation to the kernel
Fisher-Rao flow of Maurais and Marzouk, [“Sampling in Unit Time with Kernel
Fisher-Rao Flow”](https://proceedings.mlr.press/v235/maurais24a.html), whose
RKHS velocity ansatz transports samples along a geometric Fisher-Rao path.
These 2024 works establish kernel-dependent particle transport for
distribution inference.

Wang, Nüsken, and Oates, [“PrO Filtering via Kernel Mean Embedding
Dynamics”](https://arxiv.org/abs/2611.34809v1), submitted 2026-11-25, adapt
this transport family to a predictively oriented filtering homotopy. Their
positive-definite latent-state kernel determines particle velocities and a
regularized particle-coupling solve. The PrO-specific filtering extension
is not a token-history Mercer kernel, neural next-token learner, or
fixed-width token-state update. The 2024 transport mechanisms and 2026 PrO
extension are adjacent prior art, not established equivalences to any
KSKBL candidate. The primary screens inspected the full arXiv HTML for the
2024 KME and 2026 PrO papers, plus the 2024 KFR flow equations and official
ICML record; experiments and code were not reproduced. See
PRO_FILTERING_KMED_PRIOR_ART_SCREEN.md.

## Finite-state prediction and memory bounds

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Santiago Cifuentes, Santiago Figueira, Ariel Bendersky, and Martín Moroni, [“Probabilistic, Quantum, and Counter Automata Cannot Beat Deterministic Automata at Predicting Sequences”](https://arxiv.org/abs/2612.03834), arXiv:2612.03834v1 (2026) | For individual binary sequences, gives finite-prefix 0–1 miss-rate bounds comparing probabilistic finite-state predictors with finite-window Markov predictors, then proves equal asymptotic predictability for deterministic finite-state, probabilistic finite-state, finite-dimensional quantum, and fixed-number counter predictors. It also constructs a pushdown separation. The probabilistic bound is \(\pi_k^M(x)\leq\pi_S^{PFS}(x)+\sqrt{\log S/[2(k+1)]}+k/(2n)\). | Adjacent theory for finite-memory causal prediction. It motivates careful accounting of persistent state but does not define a token-history kernel, neural next-token learner, or prequential log-loss result for stationary ergodic sources. Exact-real recurrent state is outside its finite-state hypotheses. | Full arXiv v1 HTML inspected for predictor definitions, Proposition 1, Corollary 1, Theorem 1, and the stated scope. No proof extension, code, or experiments were reproduced. See FINITE_STATE_KERNEL_PREDICTION_PROBLEM_SCREEN.md and P172. |

The state-cardinality result in `FINITE_STATE_KERNEL_PREDICTION_PROBLEM_SCREEN.md`
is a direct class-inclusion argument, not an extension of the cited paper:
an S-bit finite-state kernel subclass is contained in the unrestricted
finite-state class. The cited prediction-game theorem uses binary 0–1
miss-rate and individual sequences, and must not be relabeled as a
stationary-source log-loss theorem.

## Computable universal prediction beyond finite-state machines

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Amir Leshem, [“Universal Individual-Sequence Prediction with a Primitive-Recursive Superpredictor”](https://arxiv.org/abs/2607.25712), arXiv:2607.25712v1 (2026) | Under cumulative conditional expected zero-one loss on individual binary sequences, proves that no computable master competes with all total computable deterministic predictors. Constructs a computable mixture over rational primitive-recursive experts with an explicit (O(\sqrt{N})) regret term for every fixed expert. Derives Bayes-error optimality on Martin-Löf random realizations of computable stationary-ergodic binary sources and strict separation from finite-state prediction. | Adjacent theoretical prior art for predictor-class scope and universal prediction claims. The master is computable but not primitive recursive, has a growing active expert set, and has no fixed-state or bounded per-token compute guarantee. It uses zero-one loss, not log loss, and defines no Mercer kernel or KSKBL state update. | Full arXiv v1 HTML inspected for definitions, Theorem IV.3, the regret expression, stationary-ergodic result, finite-state separation, and computational limitations. No implementation, proof reproduction, or experiment was made. See PRIMITIVE_RECURSIVE_SUPERPREDICTOR_PRIOR_ART_SCREEN.md and P173. |

## Generalized Householder transitions in recurrent sequence models

Siems et al., [“DeltaProduct: Improving State-Tracking in Linear RNNs via Householder Products”](https://papers.nips.cc/paper_files/paper/2025/hash/e1ea2520fbf9cd1600b287dde67e0a3c-Abstract-Conference.html), NeurIPS 2025, use products of input-dependent factors (I-\beta kk^\top) as recurrent state transitions. The one-factor, zero-write finite-state restriction matches K17's RKHS-section projection after a finite feature map. This is a component-level transition match, not full-model equivalence or a Mercer sequence-kernel method. The paper's “key” notation denotes a transition direction; the label alone does not settle the KSKBL Keyless criterion. See `DELTAPRODUCT_PRIOR_ART_SCREEN.md`.

Elsayed et al., [“Streaming Recurrent Memory”](https://arxiv.org/abs/2610.34833), arXiv:2610.34833v1 (2026), use the same generalized Householder update on a separate tracking vector. Their full architecture also contains query-addressed key–value memory; distinguish the tracking component from the full model. P211 expands this memory read and records the strict Keyless boundary; see `STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md` and `candidates/K17/DERIVATION.md`.

Mhammedi et al., [“Efficient Orthogonal Parametrisation of Recurrent Neural Networks Using Householder Reflections”](https://proceedings.mlr.press/v70/mhammedi17a.html), ICML 2017, establish Householder products as a parameterization of orthogonal recurrent transitions. Their usual fixed transition is not identical to a per-token transition, but the reflection geometry is established prior art.

## Prediction-driven history compression and conditional-law kernels

Schmidhuber, [“Learning Unambiguous Reduced Sequence Descriptions”](https://papers.neurips.cc/paper_files/paper/1991/hash/2bb232c0b13c774965ef8558f0fbd615-Abstract.html), NIPS 1991, predicts each next input and routes unexpected inputs, with their timing, into a higher-level sequence learner. Schmidhuber, Mozer, and Prelinger, [“Continuous History Compression”](https://home.cs.colorado.edu/~mozer/Research/Selected%20Publications/reprints/SchmidhuberMozerPrelinger1993.pdf), 1993, use Shannon information for graded event updates and, in Section 5, define irrelevant noise by equality of future-sequence laws with versus without the current event. They propose a reverse-time chunker and two future-state predictors whose comparison controls an upper-level memory update. This is substantial overlap in the problem and memory-control direction, although no equivalence to the specific RKHS/MMD diagnostic or a complete KSKBL architecture is established. The paper reports small examples for this future-oriented approach; they were not independently inspected or reproduced here.

Broadbent, Whiteley, Allison, and Lovett, [“Conditional Distribution Compression via the Kernel Conditional Mean Embedding”](https://proceedings.neurips.cc/paper_files/paper/2025/hash/7283957fa5aa3bd79870ac8753f2f742-Abstract-Conference.html), NeurIPS 2025, DOI [10.52202/085713-2665](https://doi.org/10.52202/085713-2665), define Average Maximum Conditional Mean Discrepancy and use it for conditional distribution compression. This is direct metric-family prior art for average conditional mean discrepancies. Its compressed-set objective is not an online causal sequence-state update; no full-model equivalence is claimed. The relation to prior KSKBL predictive-law screens K4 and K14 is documented in `PREDICTIVE_RELEVANCE_COMPRESSION_SCREEN.md`. The literature screen is targeted, not exhaustive.

Fukumizu, Gretton, Sun, and Schölkopf, [“Kernel Measures of Conditional Dependence”](https://papers.nips.cc/paper_files/paper/2007/hash/3a0772443a0739141292a5429b952fe6-Abstract.html), NIPS 2007, develop RKHS normalized cross-covariance operators as measures of conditional dependence. This is adjacent prior art for kernel-based dependence diagnostics; its operator statistic is not asserted to be algebraically identical to the future-law score defined in the screen above.

Schmidhuber, [“Netzwerkarchitekturen, Zielfunktionen und Kettenregel”](https://sferics.idsia.ch/pub/juergen/habilitation.pdf) (Habilitation thesis, Technische Universität München, 1993), Chapter 7, especially Sections 7.2 and 7.6 ([author-hosted HTML](https://people.idsia.ch/~juergen/habilitation/node107.html); continuous-history-compression sections: [7.6 overview](https://people.idsia.ch/~juergen/habilitation/node121.html), [RAAM mechanism](https://people.idsia.ch/~juergen/habilitation/node122.html), [architecture and update equations](https://people.idsia.ch/~juergen/habilitation/node125.html), [reported experiment](https://people.idsia.ch/~juergen/habilitation/node126.html)). The chapter describes prediction-error history compression and a continuous RAAM-based sequence representation whose update strength depends on one-step event information. It is prior art for surprise-weighted recursive history compression, not a kernel sequence learner, and is not asserted equivalent to a complete KSKBL model. Its reported experiment is not independently reproduced here. The HTML page's displayed example \(\tau=P_j\) conflicts with its prose that \(\tau\) increases with \(-\log P_j\); the 1993 paper's full text gives \(\tau=1-P_j\), consistent with that prose. Treat the Habilitation example as an unresolved source-transcription inconsistency rather than silently correcting or relying on it.

## Recurrent compression by raw-history re-scanning

Pari, Bahlous-Boldi, and Agrawal, [“Dynamic Compression in Recurrent Networks”](https://arxiv.org/abs/2608.17896), arXiv:2608.17896v1 (2026), retain the raw prefix and selectively process earlier tokens again after a later task reveals which information matters. The active recurrent state is fixed-width, but total persistent history memory grows with sequence length. This does not meet KSKBL's fixed total-history-memory objective and does not define a Mercer sequence kernel. See `DYNAMIC_COMPRESSION_PRIOR_ART_SCREEN.md`.

## Data-dependent RKHS nonlinear sequence filtering

Colburn, Sanchez Giraldo, Li, and Principe, [“A Closed-Form Solution for
Kernel Adaptive Filtering”](https://doi.org/10.1016/j.sigpro.2026.110543),
*Signal Processing* 244 (2026), article 110543, also available as
[arXiv:2402.03497v3](https://arxiv.org/abs/2402.03497v3), define a
Functional Wiener Filter. Under strict stationarity, a finite tap-delay
embedding is mapped into explicit finite-dimensional Gaussian-kernel
features. Their feature-time second-moment matrix \(U=\mathbb{E}[q_tq_t^\top]\)
is positive semidefinite, and the minimum-mean-square-error predictor uses
weights \(w^*=U^\dagger\rho\), where \(\rho=\mathbb{E}[Z_tq_t]\). The result
is a nonlinear finite-lag difference equation whose feature-time covariance
determines the readout. It does not use query-to-token-address retrieval;
for fixed embedding and window sizes, it can retain a finite raw tap buffer.
This is direct prior art for the broad keyless kernel sequence-filtering
direction, but it is not a learned compressed recurrent state and it does
not define a single Mercer similarity over arbitrary complete prefixes.
No equation-level equivalence to K0–K17 is claimed. The earlier 2023 FWF
preprint, [“The Functional Wiener Filter”](https://arxiv.org/abs/2301.00291),
is recorded as lineage only; its abstract describes a correntropy-based
lagged RKHS, but its equations were not audited in this pass. See
`FUNCTIONAL_WIENER_FILTER_PRIOR_ART_SCREEN.md` and P182.

## Nonstationary kernel adaptation and forgetting

Steven Van Vaerenbergh, Miguel Lázaro-Gredilla, and Ignacio Santamaría,
[“Kernel Recursive Least-Squares Tracker for Time-Varying Regression”](https://doi.org/10.1109/TNNLS.2012.2200500),
*IEEE Transactions on Neural
Networks and Learning Systems* 23(8), 1313–1326 (2012), derive Bayesian KRLS
with forgetting and a fixed dictionary budget. Their Algorithm 1 evaluates
the current input against dictionary bases, updates the posterior, and
prunes to budget (M); the paper states fixed memory and computation per
time step. They also show that uncertainty-injection forgetting reduces to
exponentially weighted RLS with a linear kernel. This is direct prior art for
nonstationary kernel adaptive filtering, though its support-addressed read
is not automatically Keyless under the KSKBL rule.

Amrit Singh Bedi, Alec Koppel, Ketan Rajawat, and Brian M. Sadler,
[“Nonstationary Nonparametric Online Learning: Balancing Dynamic Regret and
Model Parsimony”](https://arxiv.org/abs/1909.05442), arXiv:1909.05442 (2019),
introduce DynaPOLK: functional online gradient descent followed by greedy
kernel orthogonal matching pursuit (KOMP) projection. They prove dynamic
regret bounds in terms of loss variation and function-space path length,
while bounding the model order under fixed assumptions and hyperparameters.
The representer read uses current-input-to-support kernel evaluations, so
this is adjacent nonstationary RKHS prior art rather than a Keyless pass.

Xiwei Zhang and Tao Li, [“Convergence Conditions of Online Regularized
Statistical Learning in Reproducing Kernel Hilbert Space With Non-Stationary
Data”](https://arxiv.org/abs/2404.03211), arXiv:2404.03211v4 (2024), analyze
the recursive update
\(f_{k+1}=f_k-a_k((f_k(x_k)-y_k)K_{x_k}+\lambda_k f_k)\). Under their stated
slowly varying regularization-path and RKHS persistence-of-excitation
conditions, they prove mean-square tracking and consistency results. The
inspected source does not establish bounded explicit sequence-kernel state.

These sources do not establish complete-model equivalence to K18 or every
possible KSKBL learner. They do show that forgetting, finite-budget online
kernel filtering, compressed nonstationary RKHS learning, and recursive
regularized RKHS fitting are occupied mechanism families. See
`NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md` and P183.

## Finite-dimensional LTI lag-filter realizations

Ho and Kalman's 1966 Markov-parameter construction and De Schutter's
realization survey establish the classical relation between finite-rank
Hankel operators, rational transfer functions, and minimal state dimension
for finite-dimensional linear time-invariant (LTI) systems. A fixed bank of
exponential lag modes is a standard diagonal LTI realization. This constrains
novelty claims based only on a finite lag bank, a linear recurrent filter, or
a coordinate change. It does not classify nonlinear or input-dependent
transitions.

Liang et al. (NeurIPS 2019) derive recurrent kernel models and connect them
to gated recurrent and n-gram neural operations. This is broader adjacent
prior art for kernel-derived sequence architectures, not a claim of complete
equivalence to KSKBL. See
`RATIONAL_LAG_FILTER_PRIOR_ART_SCREEN.md` and P184.

## Nonlinear realization and generalized Hankel boundaries

Ordinary word-Hankel rank characterizes the realization dimension only for
the associated linear representation class; it is not a general coordinate
count for nonlinear recurrent models. Arbib and Manes' generalized Hankel
framework treats linear, bilinear, automata, and other adjoint systems, and
notes that the linear shift identity does not directly transfer to the
nonlinear setting. Fliess' bilinear Hankel construction and later nonlinear
minimal-realization work are additional established context. A direct
one-state nonlinear-readout counterexample in
`NONLINEAR_REALIZATION_HANKEL_BOUNDARY.md` has infinite ordinary word-Hankel
rank. It is a scope check, not a KSKBL mechanism or originality claim. The
1980 SIAM full text and the full nonlinear minimal-realization papers were
not inspected in this pass; source access limits are recorded in the screen.

## Decay-aware recurrent-state quantization

Tao Zhang et al., “DAMP: Decay-Aware Mixed-Precision Recurrent-State
Quantization,” [arXiv:2608.27513v2](https://arxiv.org/abs/2608.27513), posted
2026-09-30. For Gated DeltaNet and Kimi Delta Attention, the paper quantizes
the recurrent matrix state using an offline score that combines sampled
channel-wise quantization error with a finite-horizon product of learned
decays. It stores selected high-risk key channels in FP16 and the remainder
in INT8, using value-dimension scaling and reordering plus a fused CUDA
update. This is component prior art for decay-aware recurrent-state
quantization and mixed-precision allocation, not a new sequence-learning
objective or Mercer kernel over histories. Its exact error recursion
contains the full key-dependent state-transition matrix, so the scalar decay
score is an empirical risk estimate rather than a general error bound. The
underlying predictor explicitly reads a key–value state with a query and
does not meet the project's strict Keyless criterion. The authors' reported
accuracy and speed results were not reproduced. See
`RECURRENT_STATE_QUANTIZATION_PRIOR_ART_SCREEN.md` and P190.

## Contracting recurrent observers

Vincent Andrieu, Pauline Bernard, Lucas Brivadis, Laurent Praly, and
Christian Wolf, “Provable State Estimation with Recurrent Models,”
[arXiv:2611.09217v1](https://arxiv.org/abs/2611.09217v1), submitted
2026-11-06 (the arXiv record lists NeurIPS 2026). The authors prove
existence and injectivity of an observation-driven contracting recurrent
state map for a deterministic observable physical system under stated
dimension and filter-rank conditions. They also analyze a residual-RNN Euler
implementation. This is adjacent prior art for stable recurrent state
estimation and observability, not a Mercer sequence kernel, a kernel-based
learning rule, or a general stochastic sequence learner. It does not
contradict a same-input contraction–recall bound because distinct physical
states may generate distinct observation paths. The full arXiv PDF was
inspected; reported results were not reproduced. See
`CONTRACTING_RNN_OBSERVER_PRIOR_ART_SCREEN.md` and P194.

## Causal embedding and state-pair observables

G. Manjunath, A. de Clercq, and M. J. Steynberg, [“Universal Set of
Observables for Forecasting Physical Systems Through Causal Embedding”](https://doi.org/10.1109/TNNLS.2025.3632965),
*IEEE Transactions on Neural Networks and Learning Systems*, 37(5),
2391–2399 (2026); [arXiv:2105.10759](https://arxiv.org/abs/2105.10759).
Under the unique solution property (USP) and state-input invertibility, the
paper constructs a history functional for a driven system and proves that a
pair of consecutive states embeds the inverse-limit history space when the
input dynamics is a homeomorphism. Its recurrent realization learns a map
on state pairs for deterministic forecasting. This is direct
representation-level prior art for causal recurrent encoding of infinite
histories and state-pair observables. It specifies no operative Mercer
sequence kernel and is not a generic stochastic autoregressive learner; no
complete-model equivalence to K0–K18 is asserted. See
`CAUSAL_EMBEDDING_PRIOR_ART_SCREEN.md` and P199.

## Innovation-driven Kalman-gain selectivity

Xin Tan, Lei Wang, Mingwei Wang, and Ying Zhang, [“KOSLM: A Kalman-Optimal
Hybrid State-Space Memory Network for Long-Term Time Series
Forecasting”](https://doi.org/10.3390/app152312684), *Applied Sciences*,
15(23), 12684 (2025). The paper rewrites an LSTM cell-state update as a
time-varying state-space recurrence and predicts a Kalman-like gain from the
innovation to modulate the transition and write matrices.

Lei Wang, Xin Tan, Mingwei Wang, and Ying Zhang, [“KOSS: Kalman-Optimal
Selective State Spaces for Long-Term Sequence Modeling”](https://doi.org/10.1016/j.ins.2026.123421),
*Information Sciences*, 745, 123421 (2026); [arXiv:2512.16723](https://arxiv.org/abs/2512.16723).
KOSS derives a continuous-time state equation from a Kalman measurement
update, parameterizes gain from the innovation, estimates input derivatives
with a global Fourier transform, and describes a segment-wise scan. These
sources establish mechanism-family prior art for innovation-driven,
uncertainty-motivated state selection. They do not specify a Mercer sequence
kernel or a kernel-dependent causal operator. The global DFT calculation
does not establish strict per-token streaming. No complete-model equivalence
to K0–K18 is claimed. See
`KALMAN_GAIN_SELECTIVITY_PRIOR_ART_SCREEN.md` and P202.
