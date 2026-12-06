# Mathematical design space

## Selective recurrent TensorSketch for signature level three — E4

The dense depth-three Chen recurrence can be followed by a fixed
TensorSketch, with rank-one tensor products evaluated as circular
convolutions. KSig already applies recursive TensorSketch to signature
features, so E4 inherits the core mechanism. The prototype keeps levels zero
through two exact and stores only the projected third level. At path
dimension ten, R=512 reduced state coordinates by 43.9% and mean accuracy
on the fixed-one-hot recall task from 0.872 to 0.788 across three splits.
Smaller sketches saved more coordinates but reduced accuracy further. A
single-CPU reference comparison measured lower median core-forward times in
the tested shapes; those timings are narrow and do not establish general
speed or accelerator performance. A separate trainable-embedding task gave
lower mean test accuracy for E4 than dense depth three on all three fresh
seeds, with weak fit overall. On a separate frozen one-hot task with three
new seeds, E4 test accuracy rose from 0.289 at R=128 to 0.423 at R=1024;
dense depth three reached 0.473 while fitting the training set exactly.
This remains a task-specific width/accuracy tradeoff. E4 is an attributed
engineering adaptation, not a novelty claim. See its derivation, prior-art
screen, and task reports.

## Selective sketching of the symmetric degree-two term — E2

At depth two, the signature tensor splits orthogonally into a symmetric
endpoint outer product and an antisymmetric path-area component. E2 uses a
fixed TensorSketch for the symmetric rank-one term and keeps the area
coordinates exact. This gives a PSD finite feature kernel for every fixed
hash/sign map and an unbiased estimate of the exact degree-two kernel for
fixed inputs under the standard random-map assumptions. The update inherits
step-two log-signature mathematics; the sketch inherits TensorSketch. A
three-seed sweep across dimensions 2, 4, and 8 found non-monotonic,
dimension-dependent approximation crossovers. E2 had lower error at some
intermediate widths for dimensions 4 and 8, while the full-level sketch was
lower at the largest tested width for dimension 2. A one-token quadratic
probe gave equal mean test accuracy, and no runtime was measured. This is a
preliminary feature-budget tradeoff, not a general performance advantage.
On a separate finite event-order task, end-to-end E2 matched K13
and E1 at 1.0 accuracy across five small splits, with no accuracy difference.
E2 remains an attributed engineering variant. See the E2
derivation and
SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md.

## Log-signature compact-feature variant — E1

The step-two log-signature gives an exact compact coordinate state for the
same geometric path information represented by K13's depth-two signature.
Its explicit Euclidean feature kernel is PSD but is not the ordinary
signature kernel: the feature metric and linear readout class change.
The feature dimension falls from \(1+d+d^2\) to
\(1+d+d(d-1)/2\), while both per-token updates remain \(O(d^2)\). Logsig-RNN,
pathsig, and LogSig-SSM already occupy log-signature sequence computation and
compression. E1 is an attributed implementation variant; its open project
question is the task and hardware tradeoff, not algorithmic originality. See
the E1 derivation and LOGSIGNATURE_FEATURE_KERNEL_PRIOR_ART_SCREEN.md.

## Truncated signatures are implemented as an attributed baseline

The repository now has a native PyTorch implementation of the standard
truncated signature recurrence, finite prefix kernel, state passing, and
chunk composition. K13 remains rejected as a novel core; this implementation
provides a small learning and correctness baseline under the clarified scope
that permits attributed prior-art foundations. Its state width grows
exponentially with signature depth for path dimension greater than one. See
K13's derivation and docs/SIGNATURE_BASELINE.md.

## Context-conditioned operator maps are established adjacent work

MaRK maps a continuous diffusion-time coordinate through Hypernet,
Chebyshev, or DCT bases into bounded changes to SSM recurrence and
input/output parameters. This is relevant prior art for context-conditioned
operator modulation. Its “kernel” adapters are not specified as Mercer
functions on ordered sequence prefixes, its Markov response sequence is not
a prefix Gram kernel, and the evaluated Hydra BERT backbone is bidirectional.
Any derivative must identify its inherited modulation mechanism and test a
separate contribution; the MaRK parameterization itself is not a KSKBL
novelty claim. See P215 and MARK_PRIOR_ART_SCREEN.md.

## Kernelized attention feature geometry is occupied prior art

Opazo's three-token lower bound shows that a normalized nonnegative
kernel-attention head can require exponential feature rank under its
Boolean Min-IP and worst-case error assumptions. KATA studies cone-constrained
token features and associative-recall capacity, but retains query-to-key
retrieval and a key-feature/value state. These results constrain attention-
feature and associative-capacity claims; they are not general lower bounds
for address-free recurrent sequence operators and do not provide KSKBL's
complete-prefix kernel. See P213 and
`KERNEL_ATTENTION_CAPACITY_PRIOR_ART_SCREEN.md`.

## MinMax algebra is an established recurrent sequence mechanism

MinMax RNC uses a max/min affine recurrence with an associative scan and
reports bounded-state, gradient, and formal-language properties. It is
address-free but does not specify an operative positive-definite prefix
kernel. Its recurrence and theoretical claims are established adjacent
mechanisms, not available KSKBL novelty claims. Future efficiency and
long-range expressivity comparisons must include this family where the task
and resource assumptions match. See P214 and
`MINMAX_RNC_PRIOR_ART_SCREEN.md`.

## Residual-closure unification does not specify a sequence kernel

Generalized Residual Closure (GRC) presents a broad continual-learning
procedure around an arbitrary backend. Its callable relation “kernel” is
not defined as a positive-definite function on ordered prefixes. The
positive-semidefinite stable–plastic matrix is a constrained response-space
operator, and the finite Hankel–Schur rank test is adjacent to predictive-
state and realization methods. These results constrain claims about generic
residual closure, future-sufficient state, and Schur-based representation
growth; they do not provide a KSKBL sequence-learning core. See P212 and
`GENERALIZED_RESIDUAL_CLOSURE_PRIOR_ART_SCREEN.md`.

## Fixed content-time writes and separate tracking are occupied prior art

Streaming Recurrent Memory (SRM) combines a fixed content-time key-value
write and learned query-addressed read with a separate Householder tracking
state. Its fixed matrix does not make the read Keyless: the current query
still selects historical values by matching stored keys. The one-step-BPTT
motivation for fixing the write is specific to streaming credit assignment
and is not a KSKBL requirement. Reusing these components or appending a
kernel label does not establish a distinct KSKBL mechanism. See P211 and
`STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md`.

## Query feedback inside delta writes is occupied prior art

Q-Delta's recurrence uses a mixed direction \(k_t+\lambda_tq_t\) in the
prediction residual and writes the correction along \(k_t\). Its read still
contracts a query with a key-value state and expands to query matching over
time-evolved historical keys. This does not satisfy KSKBL's strict Keyless
criterion and is not a complete-prefix sequence kernel. A candidate cannot
claim query-conditioned recurrent writes or mixed key/query correction alone
as its distinction. It must derive a different read/write operator and an
operative positive-definite sequence kernel. See P210 and
`Q_DELTA_PRIOR_ART_SCREEN.md`.

## Factorized higher-order attention is an occupied mechanism family

A product of two separable query–key scores is a dot product after a
Kronecker feature lift. Its causal value-read numerator can be stored as a
matrix in lifted space or as the same rank-one three-way tensor under a
reshape. HLA v1 (2026-02-12) already defines an F-factor shared-query score
and additive lifted state; for F=2 it covers the tied-query subfamily of
TLA's two-query operator under matched features and normalization. TLA and
RunningTensor occupy the broader additive tensor state/read family under an
explicit tensor-mode map. HOLA v2 generalizes to untied factors and analyzes
how tying query maps limits score-matrix rank; the v2 revision postdates TLA
v1. Based and TaylorShift use the tied quadratic component of second-order
Taylor attention, and PolySketchFormer covers sketched higher-degree
polynomial attention. None passes KSKBL's strict Keyless gate, and these
attention formulations do not by themselves establish a positive-definite
kernel on complete prefixes. A new design must derive a different keyless
history-organization/read rule from a specified sequence-kernel problem,
then account for the full lifted-state width and traffic. See P206–P208 and
`HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`.

## Higher-order recurrent address tensors are occupied prior art

RunningTensor and Triadic Linear Attention both lift linear-attention
memory to a third-order tensor, read with two query vectors, and extend the
state with forgetting and delta updates. Their additive core operators are
exactly equivalent under a permutation of tensor modes; the scalar-decay
delta variants also intersect under matched features and gates. TLA adds
per-slice forgetting, and the complete layer designs differ. These papers
occupy broad claims about higher-order recurrent interaction state and
multiple query/address axes. Count the \(d_vd_kd_r\) or \(d^2E\) state and
update cost; linearity in sequence length assumes fixed feature widths.
An earlier 2018 TPR-RNN also puts third-order tensor-product memory in an
RNN for graph-style reasoning; its operations and task differ, but tensor
product binding and multi-vector unbinding are not new primitives. The
recent linear-attention reads fail the strict Keyless criterion, and neither
defines a complete-prefix Mercer kernel as its core. A KSKBL proposal in
this area must derive a materially different keyless operator and establish its
kernel domain and resource-matched value. See P203, P205,
`RUNNINGTENSOR_PRIOR_ART_SCREEN.md`, and
`TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md`.
## Innovation-driven recurrent selectivity is established prior art

KOSLM and KOSS parameterize recurrent/state-space transitions with a gain
learned from the innovation between current input and predicted state. KOSS
adds a continuous-time formulation, whole-window spectral differentiation,
and segment-wise scan. These works occupy broad claims about
innovation-conditioned, context-aware state selection; neither defines an
operative positive-definite sequence kernel. Also distinguish the
innovation from the covariance state: the scalar counterexample in P202
shows that a single residual value does not identify the exact Kalman gain
across prior-covariance regimes. A future uncertainty-aware kernel update
must state what covariance/history information it retains and what optimality
claim it proves. See
`KALMAN_GAIN_SELECTIVITY_PRIOR_ART_SCREEN.md`.

## Causal embeddings already encode deterministic infinite histories

Manjunath et al.'s Causal Embedding Theorem shows that, under the unique
solution property (USP), its associated history functional, state-input
invertibility, and homeomorphic input
dynamics, a pair of consecutive driven-system states embeds the
left-infinite input history. This occupies broad claims about causal
recurrent history representation, state-pair observables, and deterministic
forecasting from those pairs. It does not specify a Mercer sequence kernel
or a generic stochastic sequence-learning mechanism. Keep finite-bit memory
claims separate: the theorem is topological and provides no quantization or
bit-budget guarantee. See P199, P200, and
`CAUSAL_EMBEDDING_PRIOR_ART_SCREEN.md`.

## Recursive kernel belief states have direct prior art

Kernel Bayes filters maintain conditional RKHS mean embeddings of latent
state, apply a kernel Bayes update for each new observation, and propagate
the posterior through a learned transition conditional embedding. This
provides recursive closure for the stated latent-Markov filtering problem;
it does not imply that an arbitrary finite-horizon future marginal is
closed. HSE-PSRs provide closely related conditional predictive-state
updates. The empirical filter state is expressed over training supports,
so its coefficient and Gram storage depend on training sample count. A
candidate cannot claim a new kernel belief update, conditional embedding, or
recursive posterior state without a narrower task and mechanism. See P198
and `KERNEL_BAYES_FILTER_PRIOR_ART_SCREEN.md`.

## Online kernelized state maps have direct prior art

Tang (2023) combines a causal KKL observer with online kernel PCA. Its kernel
dictionary is populated from the observer-state stream, its current read
compares against those support states, and its KPCA coefficients adapt
online. This occupies the broad direction of a causal kernelized state map.
The broader finite latent-state/RKHS observation and sequence-kernel family
was already established by the KSS models of Siyahjani et al. (2014) and
Motiian et al. (2017). Tang's construction is a different KKL-to-KPCA
realization within this occupied area. Replacing the KKL recurrence, the
base Mercer kernel, or the coordinate update alone does not establish a
distinct KSKBL mechanism. The support dictionary's query-address semantics
remain Potential Overlap under the project Keyless rule because it stores
stream-derived states but returns basis coordinates rather than those
states as values. Any candidate must give its exact read/write graph,
learning objective, state semantics, and a falsifiable capability beyond
online kernel feature maps. See P196 and
`KERNEL_KKL_KPCA_ONLINE_PRIOR_ART_SCREEN.md`.

Online KPCA memory is only conditionally bounded. With a Gaussian kernel,
positive novelty threshold, fixed observer dimension, and compact
post-transient observer-state domain, support points are separated and a
finite packing bound follows. The bound depends on the domain, dimension,
bandwidth, and threshold; include the inverse-Gram and coefficient memory
when counting resources. Do not infer universal fixed-size state or low
latency from the word “online.”

## Adaptive fractional order is occupied prior art

Do not treat a state- or input-conditioned fractional order as an
independent KSKBL contribution by itself. NvoFDE (AAAI-25, 2025) conditions
fractional order on time and hidden features, and earlier work studies
variable-order fractional recurrent networks. A candidate in this area must
derive a separate sequence-level positive-definite kernel that materially
changes causal state formation or readout, satisfy the project Keyless
condition, and state the full-history or compressed-state cost. The
fractional calculus lag operator alone does not supply a Mercer sequence
kernel. LOFT-RNN's exact publication date and full-text details remain
unresolved; this scope is recorded in P192 and
`LOFT_RNN_PRIOR_ART_AUDIT.md`.

## Causal normalization must use only available history

Echo's fixed-statistic kernel-ridge retrieval is adjacent prior art, but its
sequence-wide key-norm maximum creates a causal boundary: the ridge readout
depends on the maximum scale even when the query statistics use only a
prefix. A KSKBL candidate must include every normalization statistic in its
causal dependency graph, state how regularization transforms under rescaling,
and pass a future-perturbation check. This is a research constraint, not a
proposed mechanism. See P191 and
`ECHO_PRIOR_ART_CAUSALITY_AUDIT.md`.

## Purpose

This note records structural tests for rejecting superficial candidates before
implementation. It does not propose a KSKBL algorithm or establish global
novelty.

## Initial-state sensitivity features

The Frobenius Gram of terminal-state Jacobians is PSD by the usual feature
identity, but the identity alone provides no content guarantee. For an
additive LTI transition, \(D_{s_0}s_N=A^N\) and the full input Jacobian is
independent of input values. A nonlinear transition can make sensitivity
content-dependent, but a learning rule, predictive sufficiency argument, and
resource advantage still need to be derived. Keep derivatives with respect
to initial state, token inputs, and model parameters distinct; the last is
the RNTK construction, while Tino's temporal reservoir kernel uses the
state feature itself. Graves's sequential Jacobian is a sensitivity
diagnostic and does not equate sensitivity with contextual importance. P188
rejects the bare sensitivity-Gram direction before
candidate registration. See
INITIAL_STATE_SENSITIVITY_KERNEL_SCREEN.md, P147, and P179.

## Online optimization over sequence-kernel features

Applying RKHS stochastic gradient descent to complete causal prefixes is a
generic online learner over sequence examples. Its representer form grows a
support expansion; truncation and budget control are established approaches.
An explicit finite feature map gives ordinary online linear optimization.
The online optimizer does not supply a new causal state operator. Audit
support-example storage separately from token-indexed history retrieval, and
count the prefix feature state together with learner parameters. See
ONLINE_RKHS_PREFIX_LEARNING_BOUNDARY.md and P187.

## Polynomial fingerprints and collision kernels

A finite-field Horner recurrence can maintain an order-sensitive
fixed-width prefix fingerprint. Averaging the collision indicator over
random seeds gives a PSD kernel through a one-hot feature map. Neither fact
defines the learner: kernel prediction may require storing training
fingerprints, while a one-hot bucket classifier introduces bucket
parameters and indexed access. P186 rejects this direction before candidate
registration because it specifies no distinct learning objective or
capability. Future work must specify the learner, derive a
kernel-dependent property, and account for all state, table, support-set,
and per-token costs. See
ROLLING_FINGERPRINT_SEQUENCE_KERNEL_SCREEN.md.

## Finite-state linear mechanisms

Consider a linear time-invariant state update with input \(x_t\), state
\(s_t \in \mathbb{R}^H\), and output \(y_t\):

    s_t = A s_(t-1) + B x_t
    y_t = C s_t + D x_t

With zero initial state, unrolling gives:

    y_t = D x_t + Σ_(j=1)^t C A^(t-j) B x_j

The sequence kernel is therefore \(K_k = C A^k B\). Its block Hankel matrix
has rank at most H because each block factors through the H-dimensional
state. A change from diagonal to companion coordinates, a different
parameterization of A, or an equivalent convolution or scan does not change
the represented mechanism.

The K0 diagnostic is the special case \(A = \operatorname{diag}(\lambda)\),
\(B = I\), \(C = I\), and \(D = 0\). Its per-channel rescaling is simple
exponential smoothing. These exact relationships are recorded in
SIMILARITY_AUDIT.md.

There is also a direct kernel-derived neural precedent. Lei et al. (2017)
define a String Kernel NN state \(c_1[t] = \lambda c_1[t-1] + W^{(1)}x_t\).
The paper reports a learned constant-decay vector. Its n = 1 specialization
with identity input map and identity activation exactly recovers K0's
recurrence and channelwise decay. This is a direct prior-art match, not a
distinct KSKBL kernel-learning principle.

## Associative computation

An affine token transition has the form \(f_t(s) = a_t \odot s + b_t\).
Composing two transitions gives another affine transition:

    (a_2, b_2) after (a_1, b_1)
      = (a_2 ⊙ a_1, a_2 ⊙ b_1 + b_2)

Composition is associative, so a prefix scan can parallelize the recurrence.
Associativity is a computational property; using a scan over affine maps does
not, by itself, define a new sequence model.

## Kernel feature statistics and fast weights

A fixed feature map \(\phi\) permits an additive state such as

    S_t = S_(t-1) + φ(k_t) v_t^T
    y_t = φ(q_t)^T S_t

This is the recurrent sufficient-statistic form of feature-map linear
attention. Linear Transformers relate this construction to recurrent
computation, and fast-weight work studies the outer-product memory update.
Tying queries and keys or changing the feature map is not enough to establish
a distinct core mechanism.

Kernel-derived recurrences have direct sequence-model precedent beyond linear
attention. Lei et al. derive recurrent neural operations from string kernels;
Chen et al. derive Recurrent Kernel Networks by turning the dynamic program
for a relaxed, gap-allowing substring kernel into a recurrent feature map.
Deriving a recurrence from a new-looking subsequence weighting or motif
dynamic program is therefore not sufficient on its own. A candidate must
identify what kernel, feature map, learning objective, or computational
property differs and why that difference matters.

Liang et al. (2019) derive a recurrent kernel machine with a memory cell. In
their linear-kernel case, the update has static input and forget weights. If
the input contribution has no recurrent feedback and the input map is matched,
the shared-scalar-decay case reduces to K0's update. Their dynamic input,
forget, and output gates yield an LSTM-like model, so replacing a fixed decay
with a learned input-dependent gate is also insufficient by itself. Hermans
and Schrauwen (2012) had already established recursively defined kernels from
reservoir dynamics, while Al-Shedivat et al. (2017) constructed GP kernels
that encode LSTM inductive biases. These works are not all equivalent to a
finite-state neural sequence mixer; they establish that kernel/recurrent
connections span several established formulations.

The RKM memory recurrence is sequential as written when its pointwise kernel
map is nonlinear. Yau et al.'s Prefix-Scannable Models (ICLR 2026) provide
parallel scans for associative affine updates and a tree-based parallel
construction for general, potentially non-associative aggregators. For a
non-associative aggregator, the fixed tree defines the model semantics and
can differ from the left-to-right RKM recurrence; online inference uses a
logarithmic stack of chunk summaries. Therefore, scanability alone is not an
RKM distinction, and the PSM framework does not by itself supply a kernel or
the project's Keyless guarantee. In the PSM paper, “state kernel” denotes
the state-transition map `U: M × A → M`, not a symmetric positive-definite
function. The terminology must not be counted as Mercer-kernel prior art or
as proof that a PSM is Kernel-Based under KSKBL's definition. See
`PREFIX_SCAN_SCREEN.md` and P137 in `PITFALLS.md`.

The full RKM formulation is also direct prior art under the project's
operational Keyless criterion: it recursively carries a finite memory state
and does not query token-indexed historical values by token address. Its
kernel construction and state update therefore occupy the broad intended
KSKBL category. A future candidate needs a mathematical and task-level
distinction from the RKM, not merely the absence of a Transformer key matrix.

Kernel regression also has a recent fixed-state recurrent precedent. Kernel
Ridge Attention (Chen et al., arXiv:2611.23896v1) maintains regression
coefficients and covariance, applies covariance-guided writes and
content-dependent OU forgetting, and has an exact product content-time kernel
interpretation. Its recurrent primal has fixed coefficient/covariance state
and does not store a token-key table. The exact dual function nevertheless
reads through query-to-historical-key cross-covariances over a key Gram
matrix, so it fails the repository's full function-level Keyless rule. This
does not imply the implementation materializes the dual Gram at inference. A
proposal based on recursive least squares, covariance-aware writes, learned
kernel features, product temporal kernels, or associative block updates must
be compared equation by equation with KRA. This is a scoped prior-art
boundary, not complete-model equivalence. See
`KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`.

Other recent work occupies nearby design directions. Lattice (Karami et al.,
2025) derives state- and input-dependent memory-slot updates from online cache
compression, including orthogonal writes and chunkwise parallelization. A
candidate based on novelty residuals, orthogonalized memory writes, or
fixed-slot cache compression needs a direct comparison. SelectLTI (Gwak et
al., 2026) places input-dependent modulators around an LTI state-space block;
adding lightweight gates around a fixed transition is therefore not enough to
separate a candidate. MaRK (Omer et al., 2026 preprint) conditions the SSM
operator parameters from context and studies the resulting Markov-parameter
sequence. Context-conditioned transitions or temporal kernels also require a
direct comparison. These papers solve different tasks and are not asserted to
be mathematically equivalent to K0.

Online HiPPO Sparse Variational Gaussian Processes (Chen et al., 2025) interpret
time-varying HiPPO projections as interdomain inducing variables and update
Gaussian-process kernel matrices recurrently. This is not a deterministic
neural mixer, but it is prior art for recurrently maintained kernel memory and
projection-based history compression.

Kernel-based associative memory also has a unifying treatment. Iatropoulos et
al. (2022) derive recurrent and feed-forward memory rules from kernel
classification or interpolation and recover Hopfield-type models as special
cases. Recurrent Restricted Kernel Machines (Pandey et al., 2022) introduce
temporal latent-variable correlations for forecasting. Neither is K0's
recurrence, but both are relevant if a candidate is motivated as kernel
memory or latent sequence dynamics. For parallel recurrence, Movahedi et al.
(2025) study dense linear RNNs as fixed points of parallelizable diagonal
linear RNNs; a diagonal-to-dense iteration scheme is therefore also known.

The project name's “Keyless” wording also has direct prior art. Keyless
Attention (Gao and Xu, 2026) removes the key projection but retains queries,
value-space routing, pairwise softmax attention, and a value-only cache. Thus
the absence of a key projection alone cannot distinguish KSKBL. Interdomain
Attention (Kiyohara et al., 2026) combines kernel feature maps with SSM-based
recurrent compression and query-conditioned readout. A candidate using that
combination would need a mathematical distinction beyond changing feature
maps or state parameterization. These attention models are not asserted to be
equivalent to K0.

Other non-equivalent aggregation precedents include MemSizer (Zhang and Cai,
2022), which uses compact source projections and parametric memory keys, and
Contextual Priority Attention (Ben Khaled and Monticolo, 2025/2026), which
scores tokens against a global context and sparsifies the resulting weights.
These works constrain proposals based on compact parametric memory or
global-summary-driven sparse token selection.

Sources:

- Tao Lei, Wengong Jin, Regina Barzilay, and Tommi Jaakkola. 2017. [Deriving
  Neural Architectures from Sequence and Graph
  Kernels](https://proceedings.mlr.press/v70/lei17a.html).
- Angelos Katharopoulos et al. 2020. [Transformers are RNNs: Fast
  Autoregressive Transformers with Linear
  Attention](https://proceedings.mlr.press/v119/katharopoulos20a.html).
- Imanol Schlag, Kazuki Irie, and Jürgen Schmidhuber. 2021. [Linear
  Transformers Are Secretly Fast Weight
  Programmers](https://proceedings.mlr.press/v139/schlag21a.html).
- Dexiong Chen, Laurent Jacob, and Julien Mairal. 2019. [Recurrent Kernel
  Networks](https://proceedings.neurips.cc/paper_files/paper/2019/hash/d60743aab4b625940d39b3b51c3c6a78-Abstract.html).
- Haowei Chen, Yichen Wang, and Congfu Xu. 2026. [Kernel Ridge Attention:
  Nonlinear Memory with Selective
  Forgetting](https://arxiv.org/abs/2611.23896). arXiv preprint, submitted
  2026-11-18. Full equations and experiment protocol were inspected; reported
  results were not independently reproduced. See
  `KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`.
- Mahdi Karami, Razvan Pascanu, and Vahab Mirrokni. 2025. [Lattice: Learning
  to Efficiently Compress the Memory](https://arxiv.org/abs/2504.05646). arXiv
  v2, revised 2025-12-30; not independently reproduced.
- Minseon Gwak, N. Benjamin Erichson, and PooGyeon Park. 2026. [Recovering
  Selectivity with LTI State Space Operators for Portable Long-Context
  Inference](https://openreview.net/pdf?id=sUzfGWAzOy). AdaptFM at ICML 2026;
  PDF endpoint requires browser verification in the current environment.
- Wenlong Chen, Naoki Kiyohara, Harrison Zhu, Jacob Curran-Sebastian, Samir
  Bhatt, and Yingzhen Li. 2025. [Recurrent Memory for Online Interdomain
  Gaussian Processes](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c402501846f9fe03e2cac015b3f0e6b1-Abstract-Conference.html).
- Syed Ibrahim Omer, Ginny Y. Wong, and Xiangyu Zhao. 2026. [MaRK:
  Markov-adapted Recurrent Kernels for Dynamic Operator Conditioning in State
  Space Models](https://arxiv.org/abs/2610.09092). arXiv v3; not independently
  reproduced.
- Michiel Hermans and Benjamin Schrauwen. 2012. [Recurrent Kernel Machines:
  Computing with Infinite Echo State
  Networks](https://doi.org/10.1162/NECO_a_00200).
- Maruan Al-Shedivat et al. 2017. [Learning Scalable Deep Kernels with
  Recurrent Structure](https://www.jmlr.org/papers/v18/16-498.html).
- Kevin Liang, Guoyin Wang, Yitong Li, Ricardo Henao, and Lawrence Carin.
  2019. [Kernel-Based Approaches for Sequence Modeling: Connections to Neural
  Methods](https://papers.nips.cc/paper_files/paper/2019/hash/7e9e346dc5fd268b49bf418523af8679-Abstract.html).
- Georgios Iatropoulos, Johanni Brea, and Wulfram Gerstner. 2022. [Kernel
  Memory Networks: A Unifying Framework for Memory
  Modeling](https://proceedings.neurips.cc/paper_files/paper/2022/hash/e55d081280e79e714debf2902e18eb69-Abstract-Conference.html).
- Arun Pandey et al. 2022. [Recurrent Restricted Kernel Machines for
  Time-series Forecasting](https://www.esann.org/sites/default/files/proceedings/2022/ES2022-120.pdf).
- Sajad Movahedi et al. 2025. [Fixed-Point RNNs: Interpolating from Diagonal
  to Dense](https://openreview.net/forum?id=KT8y9pFgJE).
- Alan N. Amin, Debora S. Marks, and Eli N. Weinstein. 2025. [Biological
  Sequence Kernels with Guaranteed
  Flexibility](https://www.jmlr.org/papers/v26/23-0455.html).
- Xin Gao and Xingming Xu. 2026. [Keyless Attention: Value-Space Routing and
  Value-Only Caching for Efficient Transformers](https://arxiv.org/abs/2606.21848).
- Naoki Kiyohara, Harrison Bo Hua Zhu, Riccardo El Hassanin, Zhuo Sun, Wenlong
  Chen, Samir Bhatt, and Yingzhen Li. 2026. [Interdomain Attention: Beyond
  Token-Level Key-Value Memory](https://arxiv.org/abs/2605.24330).
- Yizhe Zhang and Deng Cai. 2022. [Linearizing Transformer with Key-Value
  Memory](https://aclanthology.org/2022.emnlp-main.24/).
- Karim Ben Khaled and Davy Monticolo. 2025/2026. [Contextual Priority
  Attention Enables Linear Time Sequence Modeling in
  Transformers](https://doi.org/10.1038/s41598-025-32639-x).

## Input-dependent transitions

Making \(A_t\), \(B_t\), or a gate a function of the current input changes the
time-invariant system into an input-dependent recurrence. Selective state
space models explicitly study input-dependent propagation and forgetting.
Such a change needs comparison with selective SSMs and gated recurrent
networks; adding a different scalar gate is not, by itself, evidence of
originality.

Source:

- Albert Gu and Tri Dao. 2023. [Mamba: Linear-Time Sequence Modeling with
  Selective State Spaces](https://arxiv.org/abs/2312.00752).

## Order sensitivity

An update of the form \(s_t = s_{t-1} \oplus \psi(x_t)\) with a commutative
operation \(\oplus\) is invariant to permutations of the inputs, assuming the
same initialization and no position signal. It cannot distinguish sequences
that contain the same elements in a different order. A causal sequence model
must therefore introduce order through position-dependent operations or a
noncommutative state transition. Both choices require their own prior-art
review.

## Predictive sufficiency and finite-horizon kernel embeddings

For a history \(h\), define the conditional law of the next \(m\) observations
as \(Q_h^{(m)}\). If \(k_m\) is a characteristic positive-definite kernel on
ordered \(m\)-tuples and its feature map is conditionally Bochner integrable,
then

    μ_h^(m) = E[φ_m(X_(t+1:t+m)) | H_t = h]

is injective over the specified family of conditional laws. Equality of
embeddings is therefore equivalent to equality of the length-\(m\) predictive
laws. This proves finite-horizon sufficiency only. It does not show that the
state predicts longer futures or that the state can be updated recursively
from the new observation.

The update-closure failure is explicit. In one process, let two distinct
observed histories induce the pair laws

    Q_0 = [[1/2, 0], [0, 1/2]]
    Q_1 = [[0, 1/2], [1/2, 0]].

Both one-step marginals, and thus both delta-kernel embeddings, are
\((1/2,1/2)\). After observing the same first symbol 0, their next-symbol
laws are \((1,0)\) and \((0,1)\). No exact state update that sees only the
one-step embedding and the new symbol can be sufficient for both histories.
The finite PyTorch construction and tests are under candidates/K1 and
tests/test_k1_finite_horizon_counterexample.py.

This is not a new kernel-state principle. Kernel conditional embeddings for
dynamical belief states and Hilbert-space predictive state representations
already provide conditional operator states and update rules. In particular,
the HSE-PSR update uses a kernel version of Bayes' rule, which supplies the
joint/conditional information missing from a single marginal future
embedding. See PRIOR_ART.md and candidates/K1/DERIVATION.md.

## Predictive-state equivalence and information budgets

The exact all-horizon predictive state identifies two histories when every
finite future event has the same conditional probability under both
histories. The resulting quotient is a minimal exact predictive
representation, up to null histories and regular-conditional versions.
Predictive state representations and causal states establish this concept.
It is a useful lower-level specification, not a new KSKBL computation rule.

For a discrete future target with finite conditional entropies, if \(H\) is
the past, \(F\) the future, and \(Z\) a code with \(Z-H-F\), then

    H(F | Z) - H(F | H) = I(H; F | Z).

Thus minimizing predictive loss subject to a code-rate bound is the
predictive rate-distortion / past-future information bottleneck problem.
Adding a causal transition constraint \(Z_{t+1}=U(Z_t,X_{t+1})\) does not by
itself solve or distinguish the mechanism: the transition must be derived,
its closure proved, and its resource budget defined. Mutual information,
coordinate width, finite-precision bytes, FLOPs, and latency are different
quantities.

For unbounded process classes, a fixed block distribution can omit
continuation information, while an all-horizon predictive quotient can have
unbounded state complexity. A finite number of real coordinates alone does
not imply a bounded number of stored bits under unrestricted precision.
Research claims about bounded memory must specify precision, coding, map
regularity, and the process class.

## Predictive-law packing as a necessary capacity constraint

For a fixed horizon m, let P_h^(m) be the future-block law after history h.
If J histories have pairwise total-variation distance greater than 2 epsilon,
any deterministic encoder with a decoder that uniformly predicts every such
history to error at most epsilon needs at least J distinct states. Otherwise
two histories share a state, and the triangle inequality bounds their
predictive-law distance by 2 epsilon, a contradiction. A fixed b-bit state
therefore obeys

    b >= log2 N_pack(2 epsilon; {P_h^(m)}_h),

where N_pack is the supremum over finite pairwise-more-than-2-epsilon-
separated subsets.
The complete assumptions, proof, exact point-mass example, and scope
limits are recorded in `candidates/K2/RESOURCE_BOUND.md`.

This is a standard metric-packing obstruction, not an algorithm or a new
KSKBL result. It is a worst-case fixed-horizon statement. It gives no
expected-risk guarantee without history probabilities and no recursive
update construction. A future-token update must preserve continuation-relevant
distinctions; a model that generates its own outputs also has a separate
accumulated-loss problem. Recent finite-state and finite-bit prediction work
studies both issues, while task-specific linear-state results quantify
forecast risk for selected long-memory processes. See `PRIOR_ART.md` and the
K2 record before using a capacity argument to motivate a candidate.

## Current status

These tests narrow the search space; they do not exhaust it. No candidate has
yet passed an originality review. A future candidate must begin with a
specified learning problem, derive its state and kernel from that problem,
prove the claimed computational properties, and be compared against the
families above before implementation as a KSKBL core.

K4 additionally screened a finite-horizon continuation distance. It is a
behavioral pseudometric over output traces, related to approximate
bisimulation and bounded-trace equivalence. Because it supplies neither a
learned update nor a positive-definite kernel, it was rejected before code
implementation. See `candidates/K4/DERIVATION.md`.

K5 screened a finite-rank Hankel realization. Its state and symbol updates
are the established weighted-automaton and spectral-PSR construction; it
does not specify a positive-definite kernel. It was rejected before code
implementation. See `candidates/K5/DERIVATION.md`.

K6 screened a discounted continuation distance and its exponential kernel.
The distance is closely related to established discounted trace metrics, and
the positive-definite result follows from the general Schoenberg theorem.
Because the construction does not derive a learned state update or learning
objective, it was rejected before code implementation. See
`candidates/K6/DERIVATION.md`.

K7 screened finite-state predictive filtering with belief quantization under
a Hellinger-derived kernel. Positive-transition HMM filtering, recursive
finite-state quantization, and quantized filter error control already have
direct prior art. Replacing the quantizer's Hilbert metric with Hellinger
distance does not establish a new filter mechanism, and K7 proves no
Hellinger-specific stability result. Learning the HMM with next-observation
loss also overlaps differentiable HMM filtering. K7 was rejected before
implementation. See `candidates/K7/DERIVATION.md`.

A separate P1 screen covered recurrent kernel state with bounded memory.
Fan and Song (2014) describe recurrent-gradient reuse and error-dependent
sparse kernel updates; Fan et al. (2015) describe kernel-hidden-state
feedback and joint online adaptation. Fixed-budget kernel dictionaries and
stable kernel-based nonlinear state-space learning are also established
components. No candidate was derived from their combination; combining them
mechanically would repeat the composition error recorded in P34 and P38. Zhao
et al. (2024) further establish the combination of multiple delayed output
feedback, separate Gaussian random Fourier feature maps, a concatenated
finite feature vector, and a normalized LMS update for online scalar
time-series filtering. This closes off that generic combination as a novelty
claim. The article is not asserted to be equivalent to a general
offline-trained neural sequence architecture; the publisher-indexed excerpts
are not a substitute for full-paper review. See `PRIOR_ART.md` and
`SIMILARITY_AUDIT.md`.

## Candidate admission test

Do not promote a formula to a candidate merely because it is new to this
repository. Before implementing a proposed core, record:

1. The concrete sequence-learning problem and the limitation of existing
   methods that motivates the work.
2. A derivation from that problem's mathematical constraints, written before
   adapting any published architecture.
3. The proposed mechanism's defining invariant or capability and a proof or
   counterexample that separates it from the closest reviewed mechanisms.
4. Exact special-case, reparameterization, state-coordinate, and kernel-dual
   checks against the cited prior art.
5. A minimal falsifiable experiment that can fail, with a task-specific
   metric and a simple baseline.

Failure at items 2–4 means reject or redesign the candidate. Passing them
permits only a provisional similarity status; it does not prove worldwide
originality. The current project has no candidate that passes this gate.

### Volterra sequence-kernel screen

The Volterra reservoir kernel provides a recursively computable positive-
definite kernel over semi-infinite input sequences, built from an
infinite-dimensional ordered tensor feature map. Its RKHS has a universality
result for bounded-input fading-memory filters. Kernelized next-generation
reservoir computing also identifies finite polynomial history regression
with polynomial-kernel ridge regression and extends to Volterra kernels.
These results close off generic novelty claims based on recursive kernel
evaluation, ordered high-order history interactions, or kernelized lag
features. The studied estimators use sample Gram matrices and are not
mathematically identical to a finite-size, differentiable neural state
update. That difference is a constraint for future derivation, not a
research contribution. No candidate equation was generated from this
screen. See PRIOR_ART.md and SIMILARITY_AUDIT.md.

### Finite-feature universality obstruction

This is a standard functional-analysis constraint derived from the Volterra
kernel's stated universality theorem; it is not a new KSKBL theorem.

Let K_M be the infinite compact set of uniformly bounded semi-infinite
histories with the product topology, and let C(K_M) carry the uniform norm.
Suppose a kernel over K_M has a feature map φ: K_M → R^H for fixed finite H.
Its RKHS consists of linear combinations of at most H coordinate
functions of φ, so it is finite-dimensional. Finite-dimensional subspaces
of C(K_M) are closed, while C(K_M) is infinite-dimensional. Therefore this
RKHS cannot be dense in C(K_M). It cannot preserve the Volterra kernel's
universality over all continuous history functionals exactly.

The conclusion applies only to finite-rank kernels with linear RKHS
readouts. It does not rule out task-specific approximation, increasing H as
the error tolerance shrinks, or finite-state neural systems with a
different nonlinear readout class. A fixed-size KSKBL design must state
which of these scopes it targets; it cannot claim exact equivalence to a
universal infinite-dimensional kernel from a finite feature truncation.

Scope check: Grigoryeva and Ortega (2018) prove universality for families
of reservoir systems whose dimension can vary; their results include
nonlinear readout families and a restricted linear-readout family. This
does not contradict the fixed-H finite-rank kernel argument, and it rules
out extending that argument to every finite-state neural architecture.


### Recurrent-state kernel boundary

A causal state map φ(h) induces a positive-definite kernel on histories by
k(h,h′) = ⟨φ(h), φ(h′)⟩. This is a valid kernel construction, but not an
originality result. Tino (2020) studies this construction for contractive
linear reservoirs and analyzes the temporal motifs encoded by the dynamics.
Al-Shedivat et al. (2017) use a learned recurrent embedding inside a
base-kernel pullback and train it with a GP marginal-likelihood objective.
Therefore, any candidate using state-induced similarity must compare both
the actual history kernel and its estimator to these mechanisms. No
candidate formula was derived from this screen. See PRIOR_ART.md and
PITFALLS.md.

### Multi-state recurrent kernel feedback boundary

The publisher record for Zhao, Chen, and Li's MSRKGMC describes kernel hidden
states from multiple past moments as feedback, a generalized maximum
correntropy objective, and joint online adaptation of recurrent and kernel
weights. This occupies the generic direction “multi-state feedback + kernel
online learning + robust loss.” A new proposal must identify a different
problem class, state/update semantics, learning objective, and falsifiable
capability. Because the method equations were not available in the inspected
record, no equation-level equivalence is claimed. See `PRIOR_ART.md` and
`SIMILARITY_AUDIT.md`.

### Online recurrent kernel adaptive filters

The equation-level LRKOL-MCC screen in Wang et al. (2018) clarifies a
separate boundary from fixed-width neural recurrence. Its sample Gram matrix
is built from the training inputs observed through step `i`, and its
prediction combines the current kernel row with a delayed output-feedback
term. The feedforward and feedback coefficient vectors grow with `i`; the
paper reports `O(i)` work for its LRKOL-MCC per-step update components.
Therefore, kernelized output feedback in an online scalar adaptive filter
does not by itself establish fixed-size recurrent memory or a new KSKBL
operator. The article is an MCC extension and does not reveal the full 2014
LRKOL paper; do not infer exact identity beyond its stated comparison.
Whether a particular sample-support read is Keyless must be decided from the
candidate's exact history-address semantics, not from its use of a kernel.
See `PRIOR_ART.md` and P34 in `PITFALLS.md`.

### Adaptive kernel principal subspaces

KAPS uses dominant eigenfunctions of the kernel operator to form an explicit
low-dimensional RKHS representation, updates that basis incrementally from
new samples, proposes filter-weight transport across basis changes, and uses
novelty selection to limit its dictionary. These are established mechanisms
for online kernel adaptive filtering. The related 2025 arXiv v1 paper's
transfer equations were inspected and fail exact predictor preservation in a
one-dimensional linear-kernel example; the full 2026 journal equations remain
unavailable, so the counterexample is version-scoped. A KSKBL proposal cannot
claim adaptive eigenspaces, online kernel-basis updates, or novelty-selected
kernel dictionaries alone as new. A neural sequence-layer distinction would
need a different objective and operator with a falsifiable capability. See
`PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, and `KAPS_TRANSFER_AUDIT.md`.

Saide et al. (2015) add a distinct but adjacent component: they move selected
kernel dictionary centers by gradient steps on the instantaneous supervised
filter error, subject to a coherence constraint, and combine this with KRLS,
KAPA, or KNLMS. This is prior art for online adaptation of kernel centers.
It does not define a kernel over arbitrary ordered prefixes or a recurrent
history-state transition, and it is not equation-level equivalent to K8's
coordinate transport or K17's RKHS projection recurrence. See
`KERNEL_DICTIONARY_ADAPTATION_PRIOR_ART_SCREEN.md` and P181.

Colburn et al.'s Functional Wiener Filter occupies a closer sequence-level
direction: under strict stationarity it forms a data-dependent positive-
semidefinite second-moment operator over nonlinear lag features and solves a
finite-history MMSE predictor by a pseudoinverse projection. The read is
Keyless under the project's operational definition because it does not
retrieve token contents by query-to-address comparison. For fixed tap sizes,
it has bounded raw-history storage, but no learned compressed recurrence.
This is not equation-level equivalence to K0–K17. It blocks broad novelty
claims for finite-lag nonlinear RKHS filtering, feature-time covariance
fitting, and the closed-form \(U^\dagger\rho\) solution. A future candidate
must establish a materially different kernel domain, state transition, or
learning objective with a falsifiable capability under matched assumptions.
See `FUNCTIONAL_WIENER_FILTER_PRIOR_ART_SCREEN.md` and P182.

The natural drift extension—replace stationary FWF moments with
forgetting-weighted finite-history feature moments and solve online—was
derived as K18. Its normal equations are exactly exponentially weighted
least squares in an explicit sequence-kernel feature space. The KRLS Tracker
already provides principled forgetting and a fixed support budget in kernel
adaptive filtering, and the linear-kernel/full-coordinate limit is
exponentially weighted RLS. DynaPOLK adds memory-controlled nonstationary
RKHS learning with dynamic-regret analysis. K18 therefore adds no distinct
learning rule or sequence operator and was rejected before implementation.
This is not complete-model equivalence to any one source. See
`candidates/K18/DERIVATION.md`,
`NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md`, and P183.

## Finite-dimensional LTI lag responses

For a causal linear time-invariant filter, the Markov-parameter Hankel
matrix factors through any state-space realization. Its rank therefore
lower-bounds every exact state dimension, and classical minimal-realization
theory attains this rank under its standard assumptions. A rational transfer
function, finite exponential mode bank, and linear recurrent filter are
different descriptions of the same LTI realization family. This rules out
novelty based only on rewriting a finite lag response as a state recurrence
or attaching a post-hoc state Gram kernel. It does not extend to nonlinear,
input-dependent recurrence maps. No K19 was opened. See
`RATIONAL_LAG_FILTER_PRIOR_ART_SCREEN.md` and P184.

## Nonlinear realization boundary after P184

Do not extend the LTI Markov-parameter rank argument to arbitrary nonlinear
recurrences. A one-coordinate recurrence with a nonlinear readout can have
an infinite-rank ordinary word-Hankel matrix; generalized Hankel and
nonlinear minimal-realization results depend on the selected system class.
This scope correction is not a candidate and gives no KSKBL kernel or
learning rule. Exact-real state dimension must also be separated from
finite-bit memory. See
`NONLINEAR_REALIZATION_HANKEL_BOUNDARY.md` and P185.

### Basis-transported kernel mean state

K8 derived the coordinate update obtained by projecting the recursive
empirical kernel mean into a changing RKHS subspace. The update is an
algebraic restatement of recursive kernel mean estimation plus projection;
the recursive reconstruction error includes all prior projection residuals
and obeys the exact recurrence and residual-weighted bound in the candidate
record. The one-step discarded-subspace residual formula applies only when
the input state is reset to oracle coordinates. If the basis changes only by
an orthogonal rotation, the readout transform is ordinary coordinate
invariance. With a moment-derived basis, the state maps token permutations to
the same value, so it fails general order-sensitive sequence modeling. K8
specifies no path-dependent basis update and did not establish that basis-change
bookkeeping addresses an unmet task-level limitation in existing methods.
Its isolated NumPy script checks the projection identities only. K8 was
rejected before core implementation. See
`candidates/K8/DERIVATION.md` and `PITFALLS.md`.

### Nonstationary adaptation and forgetting

Nonstationary online prediction is already addressed through expert
aggregation over transformed predictors (NonSTOP), adaptive forgetting in
streaming spectral estimation, and adaptive kernel dictionaries and kernel
structure in online RKHS prediction. These works occupy the general ideas of
temporal adaptation, forgetting-rate selection, and online kernel-structure
selection. Merely moving one of these mechanisms into a neural block, replacing
the prediction loss, or combining it with a recurrent state would not establish
a new KSKBL contribution.

The spectral estimator has a task-specific finite-frequency state. With a
fixed forgetting factor, its Fourier accumulator and squared-weight
normalization obey distinct recurrences; the latter has a squared decay factor.
The published adaptive-factor Eq. (9) prints an unsquared factor despite
defining the normalization as a sum of squared taper weights. This is recorded
as a source consistency issue, not used as a KSKBL design opportunity or
research result. No independent candidate follows from this screen. See
`PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, and P46–P47 in `PITFALLS.md`.

### Positive mixtures of exponential memory modes

K9 tested whether a task-derived power-law response could motivate a
positive finite mixture of exponential modes and a positive-definite kernel
over recurrent prefix features. The Laplace integral supplies a standard
derivation of the response mixture; the finite-mode state is a diagonal
linear system. FRAC directly uses finite exponential modes to approximate
fractional long-memory dynamics. VORT also uses positive exponential modes
to approximate Grünwald–Letnikov power-law weights, with token routing among
fixed-order banks and query-key retrieval. RetNet uses fixed decay factors
across retention heads for multiple time scales; recurrent-state kernels
supply the feature-inner-product construction. VORT's mode recurrence is
component prior art, while its keyed retrieval is outside KSKBL's Keyless
criterion and its complete architecture is not equivalent to K9.

Song (2026, arXiv:2610.08816v2, Theorem 1) also proves a matching
state-count/forecast-risk exponent for stable regular-spectrum stationary
forecasting with a power-law target and finite-dimensional linear states.
Under the one-step lag-index alignment, the theorem covers K9's fixed
power-law filter component when `alpha > 1`. Its risk and process assumptions
do not transfer to arbitrary sequences, K9's learned feature map, or its
cross-entropy objective. It supplies prior approximation theory, not a new
K9 result. K9 still has no instantiated quadrature bank, horizon-specific
error validation, or distinct kernel-learning capability and remains
rejected before core implementation. VORT's displayed SOE theorem is not
used as a validated approximation guarantee because its v1 equations contain
an index discrepancy, a counterexample to the stated lower-tail truncation
bound, and a missing Jacobian factor as printed; see
`VORT_PRIOR_ART_AUDIT.md`. An isolated numeric witness checks one conditional
state-coordinate identity and finite Gram positivity only.
See research/candidates/K9/DERIVATION.md,
PRIOR_ART.md, SIMILARITY_AUDIT.md, and P48–P50 in PITFALLS.md.

The official FRACTAL arXiv v1 full text has now been checked. It directly
extends the fractional-memory prior-art boundary beyond finite exponential
approximations: its fractional measure generates Jacobi/HiPPO projection
dynamics, which are relaxed to an LTI multi-mode SSM. The unaugmented scalar
LTI filter intersects the general K9 fixed-mode form, but FRACTAL's complete
LTV and neural architecture is not equivalent to K9. Its temporal measure
and projection basis also do not by themselves define a Mercer kernel over
histories. The v1 matrix equations have endpoint-integrability and operator
definition inconsistencies; see `FRACTAL_PRIOR_ART_AUDIT.md`. These issues
do not create a new candidate or a reason to reuse the mechanism.

### Query-free stable weighted pooling

K10 asked whether learned itemwise scalar scores could provide a causal,
constant-size online summary. Deriving the update from the normalized
weighted-sum objective yields the standard running maximum, normalizer, and
weighted-value numerator used by online softmax. The chunk merge is an
associative rescaling of those same sufficient statistics, and the terminal
itemwise pool is permutation invariant. Long et al. (2018) and Liu et al.
(2024) provide “Keyless Attention” pooling prior art; Milakov and Gimelshein
(2018) and Dao et al. (2022) cover the online normalization and weighted-value
accumulation. A post hoc dot product of pooled vectors is a generic feature
kernel and not a kernel-dependent learning mechanism. K10 is rejected before
core implementation. See `candidates/K10/DERIVATION.md`, `PRIOR_ART.md`,
`SIMILARITY_AUDIT.md`, and P51–P52 in `PITFALLS.md`.

### Recurrent signature features with adaptive forgetting

Signature features provide ordered, noncommutative path information, but
signature kernels and recurrent feature approximations are established
sequence-kernel methods. Tóth et al. (AISTATS 2025) further report RFDSF, a
data-driven forgetting mechanism over random Fourier signature features
inside a recurrent Gaussian-process forecaster. This rules out generic
“signature state plus learned decay” as a standalone KSKBL contribution.

The paper's level-wise state recurrence is an exact overlap for any candidate
that reuses its decayed-signature feature definition; a changed readout or
implementation does not distinguish that core operator. Under KSKBL's
operational definition, RFDSF's described sequence state is itself keyless
and its approximate signature kernel participates in a variational GP
learning rule. This is therefore close prior art for the intended KSKBL
mechanism, not an example of Transformer Key removal. It does not establish
that every possible KSKBL architecture is equivalent to RS\(^3\)GP.

The authors' public implementation constrains the trainable decay parameters
to \([0,1]\); it does not treat them as variables in the main stated
variational posterior. This source-code inspection was read-only and no code
was copied. See `PRIOR_ART.md` and `SIMILARITY_AUDIT.md`.

The equations and objective were inspected in the official proceedings PDF
and arXiv HTML, but not independently re-derived in executable code or
reproduced experimentally. Any remaining proposal must begin with a
specified process class, continuation probes, loss, and state budget, then
show a kernel-dependent keyless update with a proved or measured task-level
difference beyond this and related prior art. That narrower problem is
unresolved and has not yet passed a broader literature search. See
`PRIOR_ART.md` and `SIMILARITY_AUDIT.md`.

### Kernel causal states and predictive embeddings

Kernel ε-machines already represent a history by an RKHS embedding of its
conditional future law, use predictive equivalence to define causal states,
and support prediction through causal-state evolution. Their empirical
estimators may compare a current history to stored training windows and form
a weighted future embedding. These mechanisms prevent generic claims of
novelty for kernelized predictive states or causal-state kernels. At the
same time, the empirical sample-basis estimator is not an exact,
data-independent fixed-state streaming algorithm as written, and the
published reduced coordinates do not prove recurrent closure. A viable
research problem must make the process class, continuation set, loss, state
budget, storage model, and exact or approximate update requirement explicit.
No such candidate is currently defined. See
KERNEL_CAUSAL_STATE_SCREEN.md.

RFF-PSR and RPSP add another boundary: finite random-feature predictive
states, recursive kernel conditioning, and differentiable prediction-trained
filters are established for controlled partially observed systems. A
fixed-dimensional kernel feature map or prediction-trained recurrence is
therefore not enough by itself. Any future KSKBL mechanism must specify a
different task-level property and compare under matched prediction horizon,
state dimension, parameter budget, and training objective. See
KERNEL_CAUSAL_STATE_SCREEN.md.

Wieck-Sosa and Shalizi (2026, arXiv:2609.38524v4) extend the predictive-state
boundary to infinite-memory stochastic processes. They use \(2p+1\) or more
random Fourier witness functions of a finite future block to identify a state
space with intrinsic Hausdorff dimension \(p\) under explicit geometric and
analytic assumptions, then estimate it with an RNN and the conditional
density with an MDN. The authors frame the random features as identification
witnesses, not kernel approximations. However, the finite feature map induces
a finite-rank positive-definite kernel on future blocks and a kernel on
histories through conditional feature means. Injectivity also gives an
abstract conjugate transition on the embedded state space; the estimator
does not compute that transition. This is substantial prior art under the
project's equivalent-feature-map and keyless criteria. Its \(2p+1\) witness
count uses Amir et al.'s general finite-witness theorem, not a
sequence-learning contribution specific to that model. See
PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md.

## Finite-horizon minimax regret for infinite-memory prediction

Aggarwal (2026) gives a precise regret benchmark for a particular source
class: independent sign inputs, binary logistic marks, summable bounds on
lag coefficients, and cumulative excess log loss. Its per-lag quantity
$n_{T,j}r_j^2$ combines the coefficient envelope with how many prediction
rounds can observe lag $j$. The minimax scale is
$\Gamma_T(r)=\sum_{j\leq T}\log(1+n_{T,j}r_j^2)$, up to the theorem's
constants.

The matching known-horizon online predictor is an ONS procedure over
explicit scaled lag coordinates. Its active set depends on $T$ and its
curvature matrix costs quadratic storage in the active-lag count. With an
infinite-support envelope, every fixed positive lag eventually becomes
active, so this construction does not provide a fixed-dimensional recurrent
state independent of horizon. This is not a lower bound against all neural
state representations: it describes the particular predictor's online
parameter and input-buffer storage.

Research constraint: define the source/process class and prediction loss
before making long-memory claims; account separately for parameter-learning
state, input history buffer, and model hidden state. A valid future KSKBL
candidate must additionally define a positive-definite kernel if it claims
Kernel-Based learning, and cannot inherit novelty from this ONS bound or
from replacing its explicit lag window with a different parameterization.
No candidate is proposed by this screen; see PRIOR_ART.md,
SIMILARITY_AUDIT.md, and pitfall P65.

## Online Bayesian sequence prediction versus temporal sequence state

Ohn (2026) provides two useful but distinct resource results. In its
infinite-dimensional exponential-family example, a category context selects
a coordinate parameter, and a truncated product posterior stores counts
and response sums for the first m categories. The selected rank grows as
T^(1/(a+2s+1)) under the paper's oracle smoothness and horizon assumptions;
this is sublinear memory, not constant-size state. The result controls
predictive regret for that i.i.d.-context model.

Its sparse variational GP example uses a Mercer basis and recursive
rank-one covariance updates, but the task is random-design regression.
The inducing rank grows with the horizon to retain the stated regret rate,
and the update is the established Bayesian linear-Gaussian posterior update
in a finite spectral feature basis.

These methods are online because they process observations over time.
Their terminal sufficient statistics are commutative aggregates of the
observed sample pairs; they do not encode temporal order as a latent
sequence state. A KSKBL candidate must specify whether order changes its
predictive state and output under a fixed multiset of observations, and
must distinguish that causal mechanism from an online learner's posterior
state. Neither source supplies a fixed-size causal history state or a new
kernel sequence operator. See PRIOR_ART.md, SIMILARITY_AUDIT.md, and
pitfall P66.

## Predictive sufficiency depends on target horizon and loss

For a history `H`, compressed state `S=f(H)`, and a specified finite future
block `Y`, log loss gives the exact excess Bayes risk

`R(S) - R(H) = E[KL(P(Y|H) || P(Y|S))]`.

Thus exact predictive sufficiency is target-specific: it requires equality of
the conditional laws for the chosen future block, almost surely under the
process. A one-step partition at a fixed prefix need not preserve longer
futures. If exact one-step conditional laws are represented at every
reachable prefix and a closed state update is proved, induction does imply
all finite-horizon prediction. The all-continuation predictive quotient is
established PSR/computational-mechanics territory, and RKHS causal-state
estimation is prior art. A positive-definite kernel does not by itself
provide recursive closure, a learning rule, or a novelty gap.

Research constraint: define the process class, target horizon, loss, state
budget, and exact or approximate sufficiency criterion before deriving a
kernel update. For approximate log-loss prediction, state the conditional-KL
risk target. Compare any candidate to predictive-state and kernel causal-state
methods under the same task and budget. This is a design constraint, not a
candidate or a new theorem; see `PREDICTIVE_SUFFICIENCY_BOUNDARY.md` and P67.

## Kernel scoring objectives for future paths

The generic kernel score is a proper distributional objective when its
feature embedding distinguishes the target laws. For a path kernel, this can
train or evaluate a distribution over future sequences. Path-signature scores
and prequential scoring-rule training of generative sequence forecasters are
already documented in `PREQUENTIAL_KERNEL_SCORE_SCREEN.md` and `PRIOR_ART.md`.
They occupy the objective and path-kernel components, while the reviewed
models do not provide the KSKBL fixed-size recurrent state update. This is a
scope distinction, not a novelty claim.

Research constraint: do not treat a kernel in the loss as evidence for a new
kernel state mechanism. Specify whether the kernel acts on history, state,
transition, or future outcome; establish strict propriety only on the stated
law class; and separate objective overlap from state-transition differences.
Strict propriety identifies the true law as the unique population optimum
when the model class contains it. It does not guarantee recovery under model
misspecification, finite samples, or failed optimization. See P69–P70 in
`PITFALLS.md`.

For exact prediction, any strictly proper score yields the same
history-equivalence classes: histories are merged exactly when their target
conditional laws agree on the process support. Kernel choice changes the
divergence geometry for approximate compression; a non-characteristic kernel
can additionally merge distinct laws. A new exact state quotient cannot be
claimed solely from switching among characteristic strictly proper scores.
See `PREDICTIVE_SUFFICIENCY_BOUNDARY.md`.

The signature-kernel forecaster's sample score also entails pairwise
forecast-path comparisons. Its source-stated score evaluation count is
quadratic in ensemble size before generator/backward costs. This is relevant
to the project's minimal-computation objective, but it is not a KSKBL
benchmark or a measured end-to-end speed result.

## Randomly projected signature-kernel features

RFSF-DP and RFSF-TRP combine independent random Fourier lifts across ordered
signature levels, finite feature maps, and positive-semidefinite sequence
kernels. Both feature equations admit exact causal recurrences. RFSF-DP
keeps tensor state with dimension exponential in truncation order; RFSF-TRP
uses tensor random projection for fixed-width levels. Consequently, adding
diagonal or tensor random projection to a signature state, deriving its
online update, or claiming linear sequence-length feature construction does
not define an unoccupied KSKBL mechanism.

The reported RFSF learner is an SVM over fixed sequence features. This leaves
the complete autoregressive learner question open, but that scope difference
alone is not a novelty argument. Any future candidate must state a task and
resource budget, then prove a property beyond this feature construction and
the recurrent decayed signature-feature, predictive-state, and kernel-state
prior art. The recurrence and evidence limits are documented in
RFSF_STREAMING_AUDIT.md.

## Global sequence-kernel generation versus causal prediction

Spectral Mean Flows (Kim et al., NeurIPS 2025) embeds a fixed-length joint
sequence law with the product RKHS kernel, uses a spectral factorization of
an HMM conditional-mean transition operator, and learns an MMD/flow-matching
vector field over the entire sequence. The paper reports a tensor-network
contraction linear in sequence length, but the flow state is the full
sequence-valued sample, not a causal history state. It is strong prior art
for kernel-based sequence generation and spectral operator factorization,
but does not specify a causal next-token update. Its partial-observation
conditioning is stated as future work; kernel Bayesian inference and
conditional mean embeddings are already established. A KSKBL candidate must
distinguish its prefix kernel and update from this global sequence kernel
and from existing conditional-embedding filters. See
SPECTRAL_MEAN_FLOW_SCREEN.md.

## Predictive-state and compression boundary

Kernel-embedded predictive states with observation-conditioned recursive
updates are established in HSE-PSR. Past-to-future compression under an
information-rate penalty is established in predictive rate-distortion and
NPRD. These sources are not full-model equivalents to an unspecified KSKBL
architecture, but they occupy the generic semantics and objective. A new
direction must identify a process family and budget where a distinct
sequence-kernel update gives a falsifiable capability beyond those methods.
See `PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md`.

## Kernel learning with bounded support buffers

Li and Liao's memory-constrained online kernel selection retains selected
supervised examples, represents each expert as an RKHS expansion over its
buffer, and combines experts online. Its abstract budget regulates support
examples; it does not directly bound a causal state tensor or bytes. A
sequence-context adaptation would read a kernel over stored histories and
must account for support storage and query cost. It is established online
kernel learning, not a new recurrent sequence-kernel update. Do not claim
novelty from its buffer, expert aggregation, or adaptive sampling. See
`ONLINE_KERNEL_SELECTION_MEMORY_SCREEN.md`.

### Bounded online kernel classifiers are not fixed recurrent states

Projectron and Ahpatron provide prior art for online kernel hypotheses with
bounded support representations. Their memory budgets compress the learned
RKHS function over supervised examples. If examples are replaced with causal
prefixes, the predictor still compares the current prefix with stored support
prefixes. This is support retrieval, not a keyless recurrent sequence-state
update. The support count also does not bound the byte cost of a growing
prefix. Do not use these methods as a KSKBL design template or claim novelty
from their projection-based budget policy. See
`BOUNDED_MEMORY_ONLINE_KERNEL_SCREEN.md` and P106 in `PITFALLS.md`.

## Gated CDE features and signature-mediated interactions

Cirone et al. (NeurIPS 2024) show that input-controlled linear recurrences can
be expressed as Linear CDEs and expanded into ordered signature terms of
gated input paths. Dense transitions have a broader target class than
diagonal transitions in the stated theorem; chaining diagonal systems can
recover the target class with sufficient depth and width. Their random
reservoir states with linear readout are direct prior art for a causal,
fixed-state path feature map. The state induces a finite-rank PSD kernel by
the feature inner product, but this is not a new kernel-update algorithm.
Do not claim novelty from gated signature interactions, dense/diagonal CDE
state choices, random reservoir features, or the induced feature kernel
alone. See `SELECTIVE_SSM_ROUGH_PATH_SCREEN.md`.

## Kernel embeddings of recurrent state occupations

Inui et al. (JSAI 2026) apply a kernel mean embedding to the empirical
occupation measure of an oscillatory RNN's hidden-state trajectory and use a
linear classifier. Gaussian random Fourier features make the readout a
finite-dimensional average, while retaining only the hidden-state
distribution and not the order of states within that trajectory. This is
direct prior art for kernelized recurrent trajectory readouts and phase-robust
sequence classification. It does not define a causal next-token state
transition. A prefix-wise running mean is the same empirical-KME recurrence,
not a new sequence operator. See `KERNEL_OCCUPATION_READOUT_SCREEN.md`.

### Temporal filters called kernels

K-prop (Liu et al., 2026) decomposes nested causal exponential filters to
propagate online gradients through leaky networks. Its exponential impulse
response is not symmetric when interpreted as a lag function and therefore
is not itself a Mercer kernel. This is prior art for gradient propagation
through temporal filters, not a kernel-based causal sequence-state operator.
Keep impulse responses and RKHS kernels distinct in any candidate definition.
See `TEMPORAL_FILTER_KERNEL_SCREEN.md`.

Sutskever and Hinton's TKRNN is also prior art for learned exponential
weights over all past inputs and hidden activities, implemented by recursive
leaky traces. Its “temporal kernel” is a causal weighting profile, not a
Mercer kernel on sequence histories. This is recurrence-level component
overlap, not full-model equivalence to K0 or a KSKBL core. See
`TKRNN_PRIOR_ART_SCREEN.md` and P107 in `PITFALLS.md`.

### Learned-center polynomial Volterra atoms

kVNN uses the homogeneous polynomial kernel `K_r(x, x') = (x^T x')^r` and
order-specific finite expansions at learned centers to parameterize truncated
Volterra filters. This occupies the local higher-order atom mechanism. Using
the same atoms on a recurrent hidden state does not by itself supply a new
sequence kernel or causal state operator. A candidate needs an independent
sequence-level computation beyond the center expansion. See
`KVNN_PRIOR_ART_SCREEN.md`.

## Memory-weighted path signatures and sequence kernels

EWS already occupies learnable matrix-exponential weighting of ordered
signature levels, path-dependent causal clocks, a finite-truncation tensor
state, feature-kernel readout, and associative parallel scans. The Volterra
signature occupies ordered path interactions weighted by general causal
temporal kernels, the induced positive-definite path kernel, and a
finite-mode tensor-algebra realization for exponential-type kernels. Their
exact distinction is level-dependent: they coincide at depth one for a
matching exponential kernel and diverge at higher levels because EWS weights
relative to the terminal time while the Volterra signature weights relative
to the next integration vertex.

Do not reopen the signature direction by changing decay spectra, generator
constraints, learned clocks, truncation order, or chunk-scan algebra alone.
A candidate must establish a specific process or resource regime and prove a
kernel-dependent capability that survives comparison with EWS, Volterra
signatures, RFDSF, recurrent kernel machines, and the other sequence-kernel
records. See `EWS_PRIOR_ART_SCREEN.md` and
`VOLTERRA_SIGNATURE_PRIOR_ART_SCREEN.md`.

## Kernel state-space models

The finite latent-linear/RKHS-observation family
\(x_{t+1}=Ax_t+v_t,\;\phi(y_t)=Cx_t+w_t\) is prior art for causal,
keyless sequence modeling with an operative Mercer kernel. KSS work also
uses a kernel between modeled trajectories and online kernel-PCA/state-model
updates. A candidate cannot claim novelty from fixed latent state, an RKHS
observation lift, or a sequence/model kernel alone. The exact application
system is not complete-model equivalent to an unspecified KSKBL model, so
any comparison must state the candidate's actual learning objective and
readout. See `KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md`.

## Exact realization of linear history statistics

For a prescribed linear history map \(x_k=\mathcal{K}_k h_k\) and transport
\(h_{k+1}=\mathcal{S}_k h_k+\mathcal{E}_{k+1}u_{k+1}\), exact state closure
requires \(\mathcal{K}_{k+1}\mathcal{S}_k=A_k\mathcal{K}_k\). Under the
paper's surjectivity assumption, this is equivalent to
\(\ker\mathcal{K}_k\subseteq\ker(\mathcal{K}_{k+1}\mathcal{S}_k)\).
Zhou et al. (2026) also characterize minimum linear augmentations and give a
structured Meixner realization. A KSKBL proposal based on linear history
projections must compare against this exact-closure result and cannot claim
novelty from a generic projected recurrence. The source has no Mercer kernel
or sequence-learning objective, so it does not by itself meet KSKBL's
Kernel-Based gate. Its scalar Meixner case intersects K0 up to invertible
scaling; the larger state has a conditioning cost that must be considered.
See `DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md`.

## Automata-based sequence-kernel computation

Bellaouar et al. (2017, 2021) report a weighted-automaton framework for
subsequence features and pairwise string-kernel evaluation through
intersection automata. This is prior art for automata-based sequence-kernel
computation, but the publisher abstracts do not specify a bounded causal
state update or a next-observation learning objective. Full equations and
positive-definiteness assumptions were not available for audit. Do not
identify an automaton state with a KSKBL recurrent state without checking its
dependence on input length and its exact update semantics. See
`WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md`.

## Finite-rank prefix-kernel closure

For a finite feature map \(\phi(p)\) inducing a PSD kernel on prefixes, an
exact affine append update exists if and only if every finite linear
dependency among lifted features \((\phi(p),1)\) remains a dependency after
appending each symbol. This follows by defining the append operator on the
span of reachable lifted features; dependency preservation is exactly the
condition that makes the operator well-defined. The full proof and scope are
in `KERNEL_FEATURE_CLOSURE_CONSTRAINT.md`.

This criterion is a linear-realization boundary, not a candidate. On a finite
alphabet its lifted transitions are weighted-automaton linear
representations, and a count-feature kernel satisfies the condition while
collapsing `AB` and `BA`. Therefore finite rank, PSD, exact streaming closure,
and Keyless operation do not by themselves imply order-sensitive prediction,
task sufficiency, or a new kernel-learning mechanism. Do not extend the
criterion to arbitrary infinite-rank kernels or nonlinear state encoders.

An RKHS-valued affine state transition is also established in Kernel
Dynamical Modeling for nonlinear time-series prediction. That model embeds
the current observation or fixed-delay vector, fits feature-space dynamics,
and learns a preimage readout. A prefix-kernel proposal is not distinguished
from this family merely by describing its state as a kernel feature. Compare
the domain, state width, update, decoder, and learning objective. See
`KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md`.

Kernel analog forecasting also estimates future observables from delay-
embedded histories with Nyström or kernel-smoothing regressors. It is direct
prior art for kernel-based non-Markovian time-series forecasting, but its
history is a fixed delay window and its kernel estimator is sample based; it
does not define a learned recurrent summary of an arbitrary-length prefix.
Compare the task, state memory, sample-basis costs, and readout before
claiming a distinction. See `KERNEL_ANALOG_FORECAST_PRIOR_ART_SCREEN.md`.

Giannakis et al. (2023) further show that random Fourier features plus
streaming low-rank covariance statistics can remove training-sample
dependence from forecast-time cost for fixed approximation dimensions. This
is important prior art for finite-feature kernel forecasting without
training-sample lookup at inference. The kernel acts on current covariate
vectors; the fitted matrix predicts future observables and does not update a
separate learned latent state summarizing a token prefix. A KSKBL proposal
must distinguish its sequence domain and state evolution, not only its
streaming cost. See
`STREAMING_KERNEL_ANALOG_FORECAST_SCREEN.md`.

SPARE (Wan et al., 2026) adds direct prior art for low-rank, fixed-subspace
representations of recurrent matrix states. Its Mamba-2 application has no
token-address lookup, but the method is post-training state compression and
does not define a sequence kernel or a kernel-based learning objective.
Therefore a different projected state, rank schedule, or compact read/write
equation is not sufficient novelty evidence. A KSKBL mechanism must show
what the kernel acts on and how it changes the learned causal operator. See
`SPARE_PRIOR_ART_SCREEN.md`.

The state-compression boundary is broader than fixed offline projections.
Prior art now includes effective-rank diagnostics, output-aware coordinate
pruning, joint write/read balanced subspaces, cross-layer rank allocation,
adaptive low-rank runtime storage, and training-time Hankel
singular-value regularization for state-space models. A new candidate must
identify a sequence-kernel operator or learning objective that is
mathematically load-bearing and show that it cannot be reduced to one of
these state compression or spectral-shaping procedures. See
RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md.

### Deep state-space output-error allocation

Sakamoto and Sato's finite-horizon bound is a relevant constraint on claims about layerwise state-order allocation in stable LQO cascades with residual and LayerNorm blocks. It does not establish minimax sequence-prediction error, a Mercer kernel, or a general learner guarantee. The theorem proof remains incompletely audited in this project. See `RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md`.

Finite-time H2 model-order reduction for deep diagonal SSM blocks is also prior art (Sakamoto and Sato, 2025). A proposed kernel mechanism must state how its history kernel and learning rule differ from per-block H2 reduction and from layer-coupled output-error allocation. See `RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md`.

### Kernelized function-space memory

HiPPO Functional Memory (Guo and Feng, arXiv:2611.28465, 2026) combines
kernel-smoothed Legendre coordinates, a Gram-corrected fixed-rank write, and
coordinate-based function reads. This constrains proposals based on
kernelized finite-rank history functions. The full encoder applies
query-key self-attention before compression, and the reported support-based
normalization is not accompanied by an exact append-state recurrence.
OHSVGP (Chen et al., NeurIPS 2025) already derives recurrent HiPPO
interdomain kernel cross-covariance and inducing-covariance updates, with
RFF-based covariance evolution in its practical method. Its online
time-series setting also meets the broad operational Keyless, Sequence,
Kernel-Based, and Learning criteria by equation-level inference. Its GP
kernel is defined over process/time inputs, while explicit causal HiPPO
functionals of latent history and their kernel covariances drive posterior
updates and prediction. It does not define a pairwise kernel over observed
complete histories or an arbitrary observed-prefix feature lift. This
narrows what the paper establishes, but does not erase its broad prior-art
overlap or establish complete-model equivalence to a neural KSKBL learner.
Neither detail establishes an originality gap: a future mechanism still
needs its own task, kernel domain, causal update, learning objective, and
equation-level comparison, including OHSVGP's exact equations and
variational posterior update. Its dense Gaussian posterior state is
quadratic in the inducing dimension, and Appendix E's printed posterior
transport appears to omit inverse factors implied by its main-text
definition. See
`HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`.

## Linear prefix states and Hankel rank

For finite alphabets, Carlyle and Paz (1971) and Fliess (1974) give the
classical result that the Hankel rank of a scalar string function is the
minimum exact weighted-automaton dimension. A direct residual-function
argument extends finite-rank realization to any token set: prefix residuals
span a finite-dimensional space invariant under prepending each token, so
each token induces a linear transition on that space. For an \(H\)-dimensional
row feature with \(z(px)=z(p)A_x+b_x\) and output \(f(p)=z(p)c+d\), adding a
constant coordinate factors the Hankel matrix through \(H+1\) dimensions.
Petreczky, Tóth, and Mercère (2017) also establish Hankel-rank realization
and minimality for LPV state-space systems with affine static dependence on
continuous scheduling variables, under their impulse-response assumptions.
These are existing realization boundaries, not KSKBL candidates. The
algebraic arbitrary-token result does not ensure a continuous, measurable, or
efficient parameterization of the token-indexed transition family, nor does
it provide a kernel learning rule. See
FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md.

Kernel-assisted LPV/bilinear subspace identification is also established:
Verdult and Verhaegen (2005) use sample-indexed Gram matrices and regularized
least squares to recover an affine-scheduled state-space model. Their kernel
computation is part of model identification; the screened inference model is
the resulting LPV state-space system. This does not meet the project's
inference-time kernel criterion by itself. See
KERNEL_LPV_SUBSPACE_PRIOR_ART_SCREEN.md.

## Finite-feature Bayesian likelihood closure

On a compact metrizable latent domain, a continuous likelihood with infinite
image has linearly independent powers. Therefore no finite-dimensional linear
space of continuous test functions containing the constant function is
invariant under multiplication by that likelihood. An exact linear update
of unnormalized moments for every prior would require precisely this
invariance, so it cannot exist under those assumptions. Connectedness is
unnecessary; it is one sufficient way for a nonconstant continuous
likelihood to have infinite image. The proof and its quantifiers are recorded
in `FINITE_FEATURE_BAYES_CLOSURE.md`.

The finite-image boundary has an exact control: partition the latent domain
into likelihood level sets and store their prior masses. Bayes' rule updates
each mass by multiplication with its likelihood value and one normalization.
This is a mathematical scope example, not a kernel learner or KSKBL
candidate.

This is an elementary Phase 2 design constraint, not a candidate or a
novelty claim. It does not rule out nonlinear normalized sufficient
statistics on a restricted reachable family, as the K15 uniform-prior
count control illustrates. For the unrestricted prior class, the separate
normalized-moment proof also rules out any deterministic update function
whose state is still a finite vector of linear expectations. It does not
cover general nonlinear state encoders, latent transitions, approximate
closure, or finite latent domains. The exact finite-dimensional filtering
literature includes discrete-time exponential-family characterizations and
exact filters for selected families; compare Sawitzki (1981), Ferrante and
Runggaldier (1990), Runggaldier and Spizzichino (2001), Hazewinkel et al.
(1983), and Brigo (1997/2000) in the source list in the note. The Sawitzki
and Ferrante full texts were unavailable; the 2001 paper was inspected via a
non-publisher mirror. Equation-level overlap remains unresolved.

For a finite observation alphabet, the same multiplication-operator
argument applies to every observation likelihood. An infinite-image
likelihood prevents exact closure of any nontrivial finite normalized
linear-moment state over all priors. If the joint likelihood profile has
finite image, the profile-cell masses update exactly and span the smallest
common invariant feature space; they preserve only targets constant on each
cell. This is a design constraint for static-latent Bayesian filtering, not
a sequence-learning candidate. See
`FINITE_FEATURE_BAYES_CLOSURE.md`.

## Orthogonal-polynomial and moment-filter direction

Recursive moment filters already recover approximate filtering distributions
from finite moment vectors using moment-derived quadrature, state-transition
propagation, and observation-likelihood reweighting. Polynomial-chaos
filters also directly recur basis coefficients through Galerkin prediction
and projected measurement updates. A truncated polynomial kernel mean is
another coordinate system for a finite polynomial-moment span; an
invertible basis change does not create closure under likelihood
multiplication. For a likelihood `L_y`, each posterior feature expectation
requires `E[phi_i(X) L_y(X)] / E[L_y(X)]`, which need not remain in that span.
See `MOMENT_FILTER_PRIOR_ART_SCREEN.md` and `PRIOR_ART.md`.

This family is screened as occupied at the component level, not ruled out as
a whole. A future direction would need a kernel that changes the causal
inference computation and a falsifiable capability beyond moment/PCE filters
and the previously audited kernel filters. No candidate is registered from
this screen.

## Canonical predictive states and state-induced kernels

Canonical realization theory identifies histories that every finite future
continuation makes observationally indistinguishable. Under input forgetting,
the equivalence classes form a canonical causal state, and appending an input
induces a well-defined transition on those classes. For an existing recurrent
state functional `H^F`, the pullback `K(u, v) = <H^F(u), H^F(v)>` is a
positive-semidefinite history kernel whose RKHS is the reachable-state span;
representer theory can kernelize fitting of a readout. These constructions
are established prior art, not a new KSKBL mechanism. They also do not
provide a bounded finite state in general: canonical realizations may be
infinite dimensional, and the representer expansion depends on training
histories. See `CANONICAL_RECURRENT_REALIZATION_SCREEN.md`.

A future candidate would need a learning or approximation result for a
specified predictive quotient under an explicit state and compute budget,
with a kernel that determines part of the causal update. Merely selecting a
history-equivalence state or adding its pullback kernel to a recurrent model
is insufficient.

## Stability constraints and long-delay memory

Stable kernel-based sequence prediction and kernel-based causal operator
learning are established directions. Scandella et al. constrain a finite-lag
RKHS predictor to obtain nonlinear system stability guarantees; van Waarde
and Sepulchre constrain causal kernel operator learning through
nonexpansiveness and incremental dissipativity. A KSKBL proposal cannot claim
novelty from these components or their generic combination.

There is also a direct design tension: if every same-input state transition
contracts distances by a uniform factor below one, the reachable state set
is bounded, and the readout is Lipschitz, then an old single-token
distinction has output influence at most \(L R q^k\) after \(k\) common
tokens. A nonvanishing, delay-independent recall margin is therefore
incompatible with these joint assumptions over unbounded delays. This is an
elementary recurrence bound, not a new theorem. It does not apply to BIBS
stability alone, nor to nonuniform or selective retention. A future design
must state its task horizon, robustness margin, state precision, and exact
stability notion before selecting a state update. The derivation and scope
are recorded in STABLE_KERNEL_SEQUENCE_SCREEN.md.

Andrieu et al. (2026, arXiv:2611.09217v1) prove an adjacent observer result:
under differential observability and a filter-rank condition, a contracting
observation-driven recurrent state can encode the current physical state
injectively. This does not contradict the same-input recurrence bound above,
because different physical states generally generate different observation
paths. It does not establish arbitrary delayed recall after a shared,
uninformative suffix, and it does not define a sequence kernel. See
`CONTRACTING_RNN_OBSERVER_PRIOR_ART_SCREEN.md` and P194.

## Kernel memory functionals and fading-memory realizations

The closest reviewed prior art for the broad “kernel-based sequence”
description is Huo, Chaffey, and Sepulchre's kernel learning of a
past-to-present memory functional. The kernel acts directly on entire
past-input histories in a fading-memory Hilbert space, and the learned
readout has a representer expansion over training histories. This meets the
broad keyless causal sequence-kernel description, but it does not provide a
fixed-size recurrent state or a support-independent per-token cost.
Therefore, neither a kernel on sequence histories nor a kernel readout is
enough to distinguish KSKBL.

Boyd and Chua's classical results approximate time-invariant fading-memory
operators by finite-dimensional LTI dynamics with polynomial readouts and,
in discrete time, by finite-window nonlinear moving-average operators.
Bainier et al. give a state-space fading-memory definition and relate it to
delta-ISS under explicit assumptions. A future KSKBL candidate must derive
how its kernel produces a recurrent online state update and establish a
capability or approximation guarantee under a stated state, support, and
compute budget. The current evidence does not establish that this remaining
resource-constrained problem is novel. See STABLE_KERNEL_SEQUENCE_SCREEN.md.

## Input-conditioned scalar kernel recurrences

A recent reservoir-derived construction gives a positive-definite
sequence-history kernel through \(\kappa_t=b(u_t,v_t)+a(u_t,v_t)\kappa_{t-1}\).
It has constant scalar update state per history pair and \(O(L)\) pairwise
evaluation for length \(L\), under its kernel setup. Therefore, a recursive
kernel over a sequence pair, input-conditioned retention, or an
injection-plus-retention decomposition is not by itself a new KSKBL
mechanism. A candidate must be compared against its exact positive-
definiteness conditions, asymptotic reservoir assumptions, finite-dimension
error, training-support readout, and compute budget. This source does not
supply a per-sequence trainable recurrent network. See
STABLE_KERNEL_SEQUENCE_SCREEN.md.

## Multiscale kernel filters and RKHS recursions

Kernel gamma-filters already combine a fixed-size causal multi-tap IIR state
with an SVM kernel readout, including sum, product, and cross-information
kernels across time scales. Tuia et al. (2011) also define the gamma-filter
directly in an RKHS and derive recursive per-tap Gram kernels. Van
Vaerenbergh et al. (2017) correct a missing term in Tuia et al.'s 2014
journal formula and adaptively combine the resulting time-scale kernels in
batch and online learning. These sources preclude novelty claims based only
on multiscale causal memory, RKHS-valued recursive filtering, recursive Gram
evaluation of these states, or learned linear weighting or selection of
their time-scale kernels. These findings do not establish complete-model
equivalence to an unspecified KSKBL neural layer. Any new candidate needs a
distinct problem, update or learning rule,
and a direct equation-level comparison. Keep support-dependent kernel
readout cost separate from fixed-size state cost. See
`KERNEL_GAMMA_FILTER_SCREEN.md`.

## RKHS-parameterized latent transition

Tobar et al. (2015) already place a Gaussian RKHS expansion directly in a
latent state transition and adapt its mixing weights and support dictionary
online with particle filtering and pseudo-marginal MCMC. This occupies the
generic “evaluate a state-domain kernel expansion to advance a causal latent
state” mechanism family. Their dictionary may grow as new latent states are
added, so the method does not establish the project's fixed-size-state goal.
It is a probabilistic state-space learner, not complete-model equivalence to
a neural sequence layer. Keep this source distinct from kernel state-space
methods whose kernels act on observations or whole modeled trajectories.
Future work must define a specific property beyond kernelized transition
regression and compare the full inference and learning equations. See
`KERNEL_TRANSITION_STATE_SPACE_PRIOR_ART_SCREEN.md`.

## Kernel recurrent systems and KRTRL

Zhu's 2013 Kernel Recurrent System and Kernel Real-Time Recurrent Learning
occupy the family of kernel-dependent recurrent state transitions trained by
online recurrent gradients. Its product-RKHS transition evaluates the current
state-input feature against a sample-indexed support expansion. The numeric
state width is fixed, but support, coefficient, and sensitivity dimensions grow
with time. This is direct family-level prior art, not complete-model equivalence
to a KSKBL layer; it also fails to establish support-independent memory or
compute. Any future kernel-recursive candidate must compare its full inference
and learning equations with KRS/KRTRL and apply the project's strict Keyless
criterion to the support lookup. See research/KERNEL_RTRL_PRIOR_ART_SCREEN.md
and P140 in PITFALLS.md.

## KeRNL and temporal eligibility filtering

KeRNL (Roth et al., ICLR 2019) approximates the RTRL influence tensor with a
sensitivity factor and an exponentially filtered eligibility trace. Its temporal
kernel acts in the training update; the forward RNN is unchanged. Marschall et
al. (JMLR 2020) place KeRNL among implicit RTRL approximations and report O(n²)
memory and compute for hidden width n. This is adjacent prior art for online
recurrent learning and fixed-in-stream credit assignment. It is not a Mercer
sequence kernel under the project definition because the one-sided lag weighting
is not specified as a symmetric pairwise PSD function and does not participate
in inference. See KERNL_PRIOR_ART_SCREEN.md and P141.

## Orthogonal state-slot updates

Lattice derives per-slot projected residual updates by differentiating a
normalized-column reconstruction decoder. This occupies state-conditioned,
fixed-slot memory compression with online reconstruction-gradient updates.
The projection is orthogonal to the current slot vector only; it does not
generally project onto the complement of the full slot span. Lattice also
retains a learned key code and query/retrieval read, and its paper does not
define a Mercer sequence kernel that changes the inference operator. Therefore
this family is adjacent prior art, not a qualifying KSKBL core. Do not treat
orthogonal slot writes or their normalization as novelty. Any future candidate
must state a different independently derived problem and operator, and must
compare complete write/read equations. See
`ORTHOGONAL_STATE_RECURRENCE_PRIOR_ART_SCREEN.md` and P142.

## Dynamical kernel attention and bounded cache windows

DKA derives robust query/key weights from a stationary stochastic dynamical
model and proves a per-head bound on the effect of evicting distant cached
tokens. This occupies dynamical derivations of attention scores, bounded
evidence, abstention through a null slot, and parameter-derived cache windows.
The implementation still projects Q/K/V, compares current queries against
past token keys, and aggregates token values. Its error bound therefore does
not establish Keyless state formation or a fixed-size recurrent summary. The
displayed attention scores are not specified as a symmetric PSD history
kernel. Compare any content-lag kernel, bounded evidence, or cache-eviction
claim to DKA without implying full-model equivalence. See
`DYNAMICAL_KERNEL_ATTENTION_PRIOR_ART_SCREEN.md` and P143.

## Finite-order recurrent-operator constraints

Yotov's 2026 Algebraically Periodic RNN Cell occupies trainable similarity
families with W^k = I, including an orthogonal-conjugacy family that also
preserves orthogonality and the base spectrum. The model is a fixed-width,
causal recurrence with no token-addressed reads, so it is relevant prior art
for keyless state evolution. Its “kernel” is the recurrent matrix, not a
positive-definite sequence function under the KSKBL definition. A candidate
must distinguish any finite-order transport, conjugacy, or Givens-based
parameterization from AP-D/AP-Q and independently specify a load-bearing PSD
kernel. See `ALGEBRAICALLY_PERIODIC_RNN_PRIOR_ART_SCREEN.md`.

## Constant-size feature-attention states

The 2026 constant-memory linear-attention paper uses a fixed recurrent state
but reads it by `phi(q_t)^T S_t`, which unrolls to query-to-key kernel
weights over past token values. It therefore does not meet the strict
Keyless rule. Its learned feature map, decay/gating, and parallel-to-recurrent
reformulation lie in the established linear-attention family; no KSKBL
candidate or global novelty conclusion follows. Audit feature-map positivity
after every normalization: PSD of `<phi(q), phi(k)>` does not imply
nonnegative scores or a positive normalization sum. See
`CONSTANT_MEMORY_LINEAR_ATTENTION_SCREEN.md` and P145.

## Random-feature dynamical surrogates

Mandal and Gottwald (2025) use data-informed hit-and-run sampling for fixed
tanh features, ridge-fit next-state or tendency readouts, separately trained
depth, and spatial localization. Their repeated one-step map is a useful
baseline for Markov dynamical forecasting and finite-feature kernel
regression. It does not establish a learned state transition for arbitrary
causal input sequences. Distinguish the Markov state supplied by a physical
system from an architecture state that summarizes an input history. See
`HIT_AND_RUN_RANDOM_FEATURE_MAP_PRIOR_ART_SCREEN.md` and P146.

## Tensor-power recurrence and polynomial state updates

Qiu et al. (AISTATS 2021) define fixed-width recurrent state transitions as
tensor-power polynomials of the current input and previous hidden state.
Their degree-two family contains K3's \((s,A)\) update and K13's order-two
truncated-signature update as coefficient-restricted transition maps, after
a constant-coordinate augmentation; the same linear readout also gives
function-class containment of their sequence-to-output computations. This
does not identify their training algorithms or kernel interpretations. The
source therefore closes off generic quadratic/tensor-power recurrence and
learned-degree claims as standalone novelty arguments, while leaving any
distinct kernel-dependent inference mechanism to be compared on its own. Its
non-Lipschitz theorem is global over unbounded states and inputs under a
nonzero state-only tensor block; it is not a bounded-trajectory divergence
claim. See `TENSOR_POWER_RNN_PRIOR_ART_SCREEN.md` and P148.

## Fixed-state capacity for arbitrary associative recall

The v1 of Zhou's *The Impossibility Triangle of Long-Context Modeling* is
withdrawn. Its official v2 notice identifies two proof errors, so the v1 main
theorem and architecture taxonomy are not established evidence. A conditional-
Fano argument still gives a standard scoped constraint: if a finite state
with at most `q` bits must answer each of `n` independent, uniform value
queries with error at most `epsilon`, then

    n * (log2(A) - h2(epsilon) - epsilon * log2(A - 1)) <= q

for alphabet size `A` and above-chance accuracy. Condition on all
value-independent task randomness, including query keys, before applying data
processing. The denominator is positive for every
`epsilon < 1 - 1/A`; the coarser constant `(1 - epsilon) * log2(A) - 1`
used in the withdrawn v1 need not be positive throughout that range.

This limits arbitrary-value recall from bounded state. It does not limit
prediction on structured sources or establish a general lower bound on
sequence-learning quality. The kernel choice cannot increase the state
entropy available for this task. See
`LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md` and P149.

## Renewal-age hazard is an occupied baseline direction

For binary renewal sequences, age since the last event is a standard
sufficient descriptor and the next-event probability is the discrete
interarrival hazard. Kernel smoothing over that scalar age is an ordinary
conditional-hazard estimator; related prior art includes nonparametric
trend-renewal hazard estimation and survival kernets' kernel-weighted
risk-set estimator. The kernel is operative in the prediction readout, so
this model should not be dismissed as merely a post-hoc state kernel. Its
readout and renewal-state assumptions are nevertheless occupied by prior
work, and its direct support storage grows with the number of distinct ages.
Recursive and streaming kernel hazard estimators are also established.
However, an online sample index is not a token index, and a one-pass
estimator does not imply a fixed-size recurrent sequence state. Some one-pass
estimators retain a growing number of scalar averages. See
`candidates/K16/DERIVATION.md` and
`K16_STREAMING_HAZARD_PRIOR_ART_SCREEN.md`.

For K16's Gaussian age kernel, strict positive definiteness makes every
finite Gram matrix on distinct ages full rank. Consequently, an exact
finite-dimensional feature map over unbounded integer ages is impossible;
on a capped domain `0..A_max`, the minimum exact feature dimension is
`A_max + 1`. The empirical age-hazard estimate nevertheless has a standard
exact online count-table form on that capped domain. After `n` observations,
it uses `2 * (A_max + 1)` counter slots, or
`O(A_max * log(n + 1))` bits, and `O(A_max)` prediction operations under
fixed-cost scalar arithmetic. The slot count is independent of `n`; the bit
width is not. This is a scoped kernel-capacity and resource constraint, not a
new theorem or KSKBL contribution. See
`K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md`.

## Exact scan closure for nonlinear recurrent kernels

Associativity of transition-function composition is not sufficient for an
efficient exact scan. A candidate must give a fixed summary monoid and an
exact action on recurrent states. Failure of that closure does not imply that
nonlinear recurrence training must be sequential: DEER and ParaRNN parallelize
Newton corrections through whole-sequence systems, while tree models change
the recurrence semantics. For the RKM-compatible scalar transition
(T_x(c)=x+c^2), composed polynomial degree grows as (2^n); this excludes
only fixed-maximum-degree polynomial summaries. It does not prove that all
fixed-dimensional summaries are impossible. Broad keyless sequence-kernel
features with scan or streaming are already constrained by RKM, EWS,
Volterra signatures, and RFSF. This is a design constraint and not a KSKBL
candidate. See `ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md` and P157.
Training-path prior art is screened in
`NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md` and P158.
The generic interpretation of recurrent predictors as linear functionals in
a signature RKHS is also established; it does not itself specify an online
kernel-state computation. See `RNN_SIGNATURE_RKHS_PRIOR_ART_SCREEN.md`.
More generally, any predictor can induce a PSD kernel after the fact, so a
candidate must use an explicitly defined kernel in its causal update or
inference read. The full admission gate and proof are in
`KERNEL_OPERATIONALITY_GATE.md` and P160.

## Kernel features that only change state coordinates

An injective feature map on a recurrent system's reachable states induces a
conjugate update and readout with the same input-output behavior. A PSD
state Gram kernel therefore does not by itself establish a distinct
sequence operator. If the feature map is non-injective, an exact quotient
requires equal readouts and equal successor feature states for every pair of
reachable states in each fiber. This standard conjugacy boundary is recorded
in `STATE_FEATURE_CONJUGACY_BOUNDARY.md` and P162. It does not rule out
contributions from constrained parameterizations, cheaper updates,
approximation guarantees, or distinct learning objectives; those need
separate evidence.

## Sparse online Koopman operators

Online RKHS operator learning from Markov trajectory pairs is established.
Hou et al. learn a conditional mean embedding/Koopman operator with
stochastic operator gradients and sparsify its sample-centered tensor
expansion by a projection-error test. This is a kernel-dependent online
operator estimator, but its adaptive support set has no hard size cap and
the observation is assumed to be a Markov physical state. That differs from
a fixed-size causal state for arbitrary token histories. A new mechanism
must compare its objective, state semantics, support-addressing behavior, and
memory bound directly; “online,” “kernel,” or “sparse” alone is not a
distinction. See `KOOPMAN_SPARSE_ONLINE_PRIOR_ART_SCREEN.md` and P163.

## Explicit history-window transport

HS-FNO uses a finite history segment as state, predicts only a newly exposed
slice, and transports known slices by exact shift-append. This closes off
generic novelty claims to explicit finite-window history movement or to
learning only the unknown slice. It does not supply the operative Mercer
sequence kernel or fixed-size token-history state required by the KSKBL
contract. A KSKBL proposal must distinguish both its kernel computation and
its resource semantics; changing only the predictor is insufficient. See
`HISTORY_SPACE_SHIFT_APPEND_PRIOR_ART_SCREEN.md` and P164.

## State memory for post-streaming model replacement

Qureshi's affine recurrent migration results identify the causal information
needed to answer later parameter-replacement queries. This narrows claims
about replay-free model migration and separates continuous state dimension
from finite-bit tolerance bounds. It does not establish a fixed-model
sequence predictor, a positive-definite sequence kernel, or KSKBL's required
state lower bound. Treat the migration task as distinct unless KSKBL
explicitly adds parameter replacement to its objective. See
`REPLAY_FREE_STATE_MIGRATION_PRIOR_ART_SCREEN.md` and P165.

## Fixed-state associative recall

The fixed-matrix recall experiment uses query-addressed fast-weight
associations. It is evidence that a bounded numeric state can learn one
restricted recall distribution, not evidence for query-free KSKBL operation
or for an operative sequence kernel. Its recurrent-state byte count omits
other inference memory and cannot support a total-memory comparison. A new
proposal must specify its read/write semantics, kernel role, task guarantee,
and complete state accounting. Keep empirical average-case results separate
from worst-case capacity bounds. See
FIXED_MATRIX_ASSOCIATIVE_RECALL_PRIOR_ART_SCREEN.md and P166.

## Process-path composition is not endpoint path independence

Hu's Proc-to-Spec paper compares multiple recurrent updates along an observed
path with a one-step update from the final graph. This tests whether the
representation factors through an endpoint-only process category that
identifies paths with the same endpoints. A causal sequence model instead
represents an ordered input word by composing its per-observation transition
maps; identity is the empty word, while re-observing an unchanged state
remains an input event. Functorial composition of word maps is automatic and
does not provide a bounded-size scan summary. A KSKBL proposal must define
whether its objects are observations, paths, or endpoint-only physical
processes before using path independence as a design requirement. This is a
semantics constraint, not a KSKBL mechanism. See
FUNCTORIAL_PROCESS_SEQUENCE_AUDIT.md and P168.

## Mamba-3 SSM boundary

Lahoti et al.'s Mamba-3 adds an exponential-trapezoidal state-input rule,
data-dependent rotations through a complex SSM, and a rank-R MIMO recurrence
with chunked SSD training. Treat these as established component-level prior
art when screening a decayed update with a previous-input tap, rotating
state, matrix-valued state, or chunked recurrence. Its SSD parallel form
identifies C and B with query and key factors, and its exact SSD equation
weights historical values through those factors. It therefore fails the
project's strict function-level Keyless gate, though recurrent inference
does not materialize a token-indexed key cache. The inspected paper defines
no Mercer sequence kernel or kernel-dependent learning rule, so it is not a
complete KSKBL equivalent. Do not open a candidate by changing the SSM's
input taps, rotation parameterization, rank, or chunk size; a candidate must
derive an operative sequence kernel and a measurable property beyond these
known components. See `MAMBA3_PRIOR_ART_SCREEN.md`.
## Kernel mean embedding dynamics for online filtering

Wang and Nüsken's 2024 KME-dynamics and the related Maurais–Marzouk 2024
KFR flow already use RKHS velocity fields to transport particle
distributions along Bayesian target paths. Wang, Nüsken, and Oates' 2026
KMED-PrO work adapts this family to a predictively oriented update path. Its
kernel acts on latent state values and determines kernel-gradient particle
interactions; the current observation enters through a likelihood ratio.
This does not establish a token-history kernel, a neural sequence learning
rule, or a fixed-width token state. It excludes broad novelty claims based
only on applying an operative kernel to streaming state updates. Any KSKBL
candidate must distinguish its task, kernel domain, state semantics,
objective, and resource profile. See
PRO_FILTERING_KMED_PRIOR_ART_SCREEN.md.

## Finite-state prediction under a state-only budget

When the complete persistent history state has at most 2^S encodings, any
deterministic kernel predictor induces a finite transition table and
distribution-valued readout. It therefore lies inside the unrestricted
2^S-state predictor class. This gives no KSKBL-specific prediction bound:
the comparator has uncharged transition-table description and computation.
Exact-real states are excluded. Future work must define an additional
resource budget and a restricted source family before a kernel-dependent
advantage can be meaningfully tested. See
`FINITE_STATE_KERNEL_PREDICTION_PROBLEM_SCREEN.md` and P172.

## Computability limits for universal sequence prediction

Leshem's PR-superpredictor provides an asymptotic zero-one-loss comparator
for every fixed primitive-recursive predictor on every individual binary
sequence, with an explicit square-root regret term. In the paper's binary
setting, a finite-state, deterministic-transition model with effectively
represented forecasts is a finite-state predictor and hence lies in that
expert class. This does not give a practical or resource-matched
baseline: the master is computable but not primitive recursive and evaluates
an increasing expert set. It does rule out broad claims of universal
individual-sequence superiority for a fixed computable KSKBL model. A
candidate must target a narrower source family, loss, and resource budget.
See `PRIMITIVE_RECURSIVE_SUPERPREDICTOR_PRIOR_ART_SCREEN.md` and P173.

## Input-dependent Householder state transitions

An RKHS projection onto the current token's normalized section gives the
rank-one update (f_t=(I-\beta_tP_{x_t})f_{t-1}). In a finite feature
space this is the generalized Householder recurrence. DeltaProduct uses
products of the same factors, and SRM has the same factor on a separate
tracking channel. The norm bound and noncommutativity are established
properties, not novelty claims. An exact infinite-RKHS section expansion may
grow with sequence length; finite explicit features retain fixed state but
remain within the known transition family. See `candidates/K17/DERIVATION.md`
and the equation-level screens in `DELTAPRODUCT_PRIOR_ART_SCREEN.md` and
`STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md`.

## Event information versus future-law change

One-step event surprisal, −log P(x_t | x_<t), measures how unlikely the observed token was under a predictor. It does not measure whether that token changes the conditional law of the future suffix. Schmidhuber, Mozer, and Prelinger (1993, Section 5) already define irrelevant noise by comparing future laws conditioned on the past with and without the current event, and propose future-oriented prediction to control an upper-level memory update. This is substantial problem and design-direction overlap. Conditional-kernel discrepancies, including AMCMD, are also established. The displayed MMD is therefore a diagnostic in an existing metric family, not a candidate mechanism. See `PREDICTIVE_RELEVANCE_COMPRESSION_SCREEN.md` and P176.

## Active-state width versus total history memory

Selective re-scanning can reduce active recurrent-state capacity by retaining
and revisiting a raw prefix. This exchanges added compute for memory and does
not satisfy a fixed total-history-memory requirement. Count raw tokens,
indices, replay buffers, and active state in resource claims. See
`DYNAMIC_COMPRESSION_PRIOR_ART_SCREEN.md`.

## Mixed precision for recurrent state

DAMP allocates a fixed high-precision budget to recurrent key channels using
calibration estimates of local quantization error and decay-based retention.
This is established component prior art for compressing a recurrent matrix
state. Its GDN/KDA update reads key–value associations with a query, so the
model is not a Keyless KSKBL core. The exact quantization-error evolution is
matrix-valued; any KSKBL precision guarantee must propagate local residuals
through the full state-transition products and readout rather than equating a
scalar decay score with a worst-case bound. See
`RECURRENT_STATE_QUANTIZATION_PRIOR_ART_SCREEN.md` and P190.

## Causal observer state with an operative kernel readout

Tang's data-driven KKL observer combines a fixed-size causal linear state
with an inference-time KRR readout. The state-space Mercer kernel pulls back
to a PSD kernel on observed prefixes, so this is broad mechanism-family
prior art for causal history state plus kernel-dependent readout. Its KRR
support points are dataset-level observer states, not current-stream token
values; count their memory and query cost separately. Do not claim the broad
combination as new or equate the paper to a generic sequence predictor. See
`KERNEL_KKL_OBSERVER_PRIOR_ART_SCREEN.md` and P195.
