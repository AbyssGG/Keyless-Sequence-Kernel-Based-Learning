# Working mathematical definition of KSKBL

## Status

This document defines an audit contract for future candidates. It does not
define an accepted KSKBL algorithm. K0 is rejected and remains diagnostic
only. No candidate currently supplies an accepted core computation operator.

The definitions below are project-specific operational definitions. They do
not claim that the words or the underlying mathematical concepts are new.

## Sequence

Let \((X_t)_{t\geq 1}\) be an ordered process on a measurable observation
space \(\mathcal{X}\). Its observed history through time \(t\) is
\(H_t=(X_1,\ldots,X_t)\), and its information filtration is
\(\mathcal{F}_t=\sigma(X_1,\ldots,X_t)\).

A causal prediction at time \(t\) is a measurable function of
\(\mathcal{F}_t\). In particular, a prediction for \(X_{t+1}\) must not
depend on \(X_{t+1:}\). A deterministic input sequence uses the same prefix
condition without a probability model.

Order is part of the input. A model that is invariant to every permutation of
the prefix does not satisfy a sequence-learning task that distinguishes
order, unless the task definition explicitly makes order irrelevant.

## Kernel-based

A real-valued function \(k:\mathcal{U}\times\mathcal{U}\to\mathbb{R}\) is a
positive-definite kernel here if it is symmetric and every finite Gram matrix
\([k(u_i,u_j)]_{i,j=1}^n\) is positive semidefinite. Such a kernel defines a
feature map \(\phi\) into a reproducing kernel Hilbert space with
\(k(u,v)=\langle\phi(u),\phi(v)\rangle\).

Calling a KSKBL core kernel-based requires a specified domain and a
positive-definite kernel, or an equivalent feature map whose inner products
define that kernel, to determine or materially alter the inference-time causal
sequence operator. The kernel must participate in forming or updating the
history state, or in reading a prediction from that state. A kernel used only
in a training loss, regularizer, initialization, or post-hoc diagnostic does
not satisfy the core-mechanism requirement. Such uses can be auxiliary
components. The use of a scalar decay, an arbitrary similarity, or a function
called a kernel does not meet this condition. If a proposed function is not
positive definite, its actual role must be named without claiming an RKHS
kernel.

Generalized Residual Closure (GRC) is a terminology boundary for this
definition. Its callable relation “kernel” is not specified as a Mercer
function on sequence prefixes, while its positive-semidefinite stable–plastic
operator acts on response residuals. GRC's finite Hankel–Schur rank test is
adjacent to predictive-state and realization methods, not by itself a
sequence-kernel operator. See P212 and
`GENERALIZED_RESIDUAL_CLOSURE_PRIOR_ART_SCREEN.md`.

Kernelized Linear Attention Activations (KATA) gives a token-feature kernel
inside a query-to-key associative read. The feature inner product may be
positive definite on token features, but this does not make the read
Keyless or define the required kernel on complete ordered prefixes. Recent
feature-rank lower bounds for nonnegative kernel attention are scoped to
their stated attention and communication models; they do not bound all
keyless recurrent sequence learners. MinMax RNC supplies adjacent
address-free recurrence and scan prior art without an operative sequence
kernel. MaRK uses “kernel” for context-to-operator parameterizations and for
an SSM Markov response sequence; neither is defined as a PSD Gram function
on ordered prefixes. Its position-distance weighting is in the CART
training loss, while the evaluated SSM backbone is bidirectional. See
P213–P215 and the linked prior-art screens.

### Sequence-kernel scope

For this project, a sequence kernel must be defined on ordered prefixes or
on an explicit causal history representation. A base token kernel
\(k_X(x,x')\) is a permissible mathematical component, but it is not by
itself a sequence kernel. A candidate that uses a token kernel must specify
and justify its sequence-level lift, for example a feature map
\(\Psi:\mathcal{X}^*\to\mathcal{H}\) with
\(K(u,v)=\langle\Psi(u),\Psi(v)\rangle_{\mathcal{H}}\), and show how the
lift's kernel or feature operator participates in causal state formation,
state update, or prediction readout. The lift may be evaluated implicitly
with a bounded recursive feature state; the candidate must still establish
positive definiteness on the sequence domain and order behavior relevant to
its task.

An arbitrary recurrent hidden state always induces a post-hoc Gram kernel,
as shown below, so writing \(K(u,v)=\langle s(u),s(v)\rangle\) after
defining a non-kernel recurrence does not satisfy this requirement. A
kernel-attention computation may define sequence similarities, but it fails
the project-specific Keyless condition when those similarities retrieve
token-indexed historical values by query-address. These are admission rules,
not novelty claims; recurrent sequence kernels and kernelized state
estimators are established prior art.

Manjunath, de Clercq, and Steynberg's causal embedding result is additional
representation-level prior art: under its unique solution property and
state-input invertibility assumptions, a pair of consecutive driven-system
states embeds the inverse-limit history space for invertible input dynamics.
This does not supply an operative kernel or make the recurrent map
kernel-based. It rules out novelty claims for causal recurrent encoding of
an infinite deterministic past or state-pair observables alone. See
`CAUSAL_EMBEDDING_PRIOR_ART_SCREEN.md` and P199.

KOSLM and KOSS are additional prior art for state/input-dependent recurrent
selection: they modulate state-space updates with a learned function of the
innovation. Their reviewed equations do not define an operative
positive-definite sequence kernel. KOSS's whole-window spectral derivative
also does not establish strict per-token causal streaming. See P202 and
`KALMAN_GAIN_SELECTIVITY_PRIOR_ART_SCREEN.md`.

RunningTensor is prior art for higher-order recurrent memory, with a
third-order value–key–address state and two query axes. Its tensor-product
score has a PSD feature interpretation only when query and stored-feature
maps are tied; the full read is query-addressed historical-value retrieval.
It does not define a Mercer kernel over complete prefixes and does not meet
the strict Keyless condition. See P203 and
`RUNNINGTENSOR_PRIOR_ART_SCREEN.md`.

Triadic Linear Attention is equation-level prior art for the same broad
operator: its key–second-key–value additive state is exactly RunningTensor's
value–key–address additive state after permuting tensor modes. The scalar
decay delta updates coincide under matched features and gates, while
per-slice forgetting and the full layer designs differ. It also retrieves
historical values by query-key scores and does not define a Mercer kernel on
complete prefixes. See P205 and
`TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md`.

Factorized higher-order attention gives another exact view of this operator
family. For two factors, a product of query–key inner products is the inner
product of Kronecker-lifted query and key features, and the causal numerator
is ordinary linear attention in that lifted space. Reshaping its state gives
the same third-order rank-one tensor memory as TLA when maps and dimensions
are aligned. HLA v1 (2026-02-12) already defines a shared-query F-factor
score and additive lifted state; its F=2 operator covers the tied-query
subfamily of TLA under matched features and normalization. HOLA v2 formulates
arbitrary-order untied factors and analyzes the rank ceiling caused by tied
query maps; v2 postdates TLA v1. Based and TaylorShift precede these works and
include the tied degree-two query–key monomial, while their complete degree-
two Taylor scores also contain lower-order terms. PolySketchFormer is prior
art for sketched polynomial-kernel attention. These methods retrieve values
by query-key scores and do not define the required Keyless complete-prefix
kernel. See P206–P208 and
`HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`.

Q-Delta adds query feedback to the prediction residual of a key-directed
delta write. Its recurrent output remains a query-to-key read: unrolling the
state expresses it as current-query matching against time-evolved historical
keys. This is prior art for query-conditioned state writes, not a Keyless
sequence kernel or a complete-prefix Mercer kernel. See P210 and
`Q_DELTA_PRIOR_ART_SCREEN.md`.

Third-order tensor-product memory also predates the 2026 linear-attention
formulations in recurrent reasoning models. Schlag and Schmidhuber (2018)
store entity–relation–target bindings in a recurrent tensor-product
representation and use multiple unbindings for graph traversal. This is
component/family prior art, but its task-specific graph operations do not
prove full-model equivalence to TLA or RunningTensor. TLA itself cites this
work and Smolensky's tensor-product representation account; the latter's
full text was not inspected in this screen. See P205 and
`TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md`.

Do not confuse a causal input-output coefficient array with a
positive-definite kernel. For example, an SSM paper may call the lower-
triangular impulse-response coefficients \(M_{t,s}\) an “SSM kernel.” This
array maps the input time series to the output time series; it is not a Gram
matrix on sequence examples. It is generally nonsymmetric and therefore is
not a positive-definite kernel in the RKHS sense. A source's use of the word
kernel does not replace a symmetry and finite-Gram PSD check. See the
two-step counterexample in `SIMILARITY_AUDIT.md` and the source entry in
`PRIOR_ART.md`.

The same distinction applies to a causal temporal filter. K-prop (Liu et
al., 2026) denotes its exponential low-pass impulse response by a temporal
kernel. Interpreting that response as the lag function
`k(t, s) = g(t - s)` yields an asymmetric function, so the displayed object
is not itself a Mercer kernel. A filter may induce a different symmetric
positive-definite function, but that construction must be specified and
audited separately. See `TEMPORAL_FILTER_KERNEL_SCREEN.md`.

For a probability law \(Q\), the mean embedding
\(\mu_Q=\mathbb{E}_{U\sim Q}[\phi(U)]\) requires Bochner integrability, for
example \(\mathbb{E}[\sqrt{k(U,U)}]<\infty\). A kernel is characteristic on a
specified family of laws if this map is injective on that family. Positive
definiteness alone does not imply characteristicness.
A common construction maps each history to a causal state feature φ(H_t)
and defines k(H_t,H_s) = ⟨φ(H_t), φ(H_s)⟩. This is positive definite
when the feature map is defined, but it is an established kernel pattern,
not evidence of an original sequence operator. Temporal reservoir kernels
and recurrent Gaussian-process kernels are prior-art examples. Candidates
must specify whether the kernel acts on histories, recurrent states, or
training examples, and account for estimator storage and computation.

Online interdomain Gaussian processes based on HiPPO are another relevant
family. OHSVGP treats time-varying polynomial projections as inducing
variables, updates their kernel statistics recurrently, and performs online
variational learning. In its time-series setting, this satisfies the
project's broad operational Keyless, Sequence, Kernel-Based, and Learning
predicates by equation-level inference, although it is a probabilistic GP
rather than the target neural architecture. Its kernel acts on process
inputs; explicit causal HiPPO functionals of the latent history and their
kernel covariances determine recurrent posterior updates and prediction.
The paper does not define a pairwise kernel over observed complete
histories or an arbitrary observed-prefix feature lift. This does not erase
its broad prior-art overlap, but it also does not establish a complete
sequence-kernel neural architecture or model equivalence. Its dense
variational covariance
uses \(O(M^2)\) retained storage for \(M\) inducing variables. The paper's
Appendix E posterior-transport equations also have an apparent missing-
inverse inconsistency against its main-text Gaussian definition; see the
detailed audit in `HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`.

Kernel Ridge Attention (Chen et al., 2026) is additional direct prior art for
kernel-feature recurrent ridge regression, covariance-guided writes,
content-dependent OU forgetting, and associative block maps. Its recurrent
primal state is fixed-size and contains no token-key table, but its exact dual
function is a query-to-historical-key regression read. Under the full
function-level Keyless criterion below, it fails the query-addressing test;
this does not imply that the implementation materializes the dual Gram at
inference. This is a scoped mechanism-family comparison, not complete-model
equivalence. See
`KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`.

Automata-based string sequence kernels are also established. Bellaouar et al.
report representing subsequence features with weighted automata and
evaluating pairwise string kernels through automata intersections. Their
publisher abstracts do not establish a causal fixed-width learner or expose
the assumptions needed to verify positive definiteness in this review; see
`WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md`.

### A state-induced kernel does not establish a kernel mechanism

Let \(\mathcal{P}\) be the set of finite sequence prefixes and let
\(h:\mathcal{P}\to\mathbb{R}^H\) be any map, including the hidden-state map
of an arbitrary causal recurrent network. Define
\[
k_h(p,p')=\langle h(p),h(p')\rangle_2.
\]
For any finite prefixes \(p_1,\ldots,p_m\), form the feature matrix
\(\Phi=[h(p_1)\;\cdots\;h(p_m)]\). Its Gram matrix is
\(K=\Phi^\top\Phi\), so for every \(c\in\mathbb{R}^m\),
\[
c^\top Kc=\|\Phi c\|_2^2\geq 0,
\qquad \operatorname{rank}(K)\leq H.
\]
This proves that every finite-state feature map induces a finite-rank PSD
kernel. It does not prove that the underlying recurrence computes a kernel
operation: a state update and an ordinary parametric readout can run without
evaluating this Gram function. Defining \(k_h\) afterward therefore does not
by itself make an arbitrary recurrent model kernel-based or establish a
distinct sequence-learning mechanism.

The same degeneracy applies directly to an arbitrary predictor, even if no
state representation is specified. For any scalar \(f:\mathcal{P}\to\mathbb{R}\),
\(k_f(p,p')=f(p)f(p')\) is PSD because every finite Gram quadratic form is
\((\sum_i c_i f(p_i))^2\geq 0\); its rank is at most one. A vector-valued
predictor \(F:\mathcal{P}\to\mathbb{R}^q\) similarly induces
\(k_F(p,p')=F(p)^\top F(p')\) of rank at most \(q\). These output-induced
kernels encode the result of prediction and do not establish kernel-based
computation. This is a standard feature-map identity, not a new theorem. See
`KERNEL_OPERATIONALITY_GATE.md` for the focused admission test.

For this project, a candidate must specify its sequence domain and kernel
family, then derive how the kernel or its constrained feature map participates
in at least one core operation: causal state formation or update, or
prediction readout. It must also specify a learning rule consistent with that
kernel representation. The derivation must make the kernel an operative part
of the proposed computation rather than a post-hoc Gram interpretation. This
is a project-specific scope rule; it does not claim that kernel methods
require explicit pairwise evaluations in every implementation. The induced
CDE-state kernel in
`SELECTIVE_SSM_ROUGH_PATH_SCREEN.md` is a concrete example of why the
distinction matters. This proposition is an audit lemma, not a new KSKBL
contribution.

### Memory-weighted path-signature feature families are prior art

The Volterra signature and exponentially weighted signature (EWS) already
provide causal, keyless, ordered path features with memory-dependent
interactions. The Volterra signature develops a path using a temporal
response kernel, defines an induced positive-definite kernel between paths,
and gives an integral-equation characterization. For exponential-type
response kernels, it has a tensor-algebra state-space representation. EWS
uses a learnable matrix generator and causal clock to weight iterated
integrals, gives a tensor-state differential equation and associative scan,
and includes ordinary signature, EFM, and depth-one state-space models as
special cases. Its finite-truncation feature inner product is a PSD path
kernel by the standard Gram identity.

These are mechanism-family prior art, not full-model equivalence to every
KSKBL design. A new candidate cannot claim novelty from causal kernel-weighted
iterated path interactions, learned exponential memory, higher signature
orders, a finite tensor truncation, an induced path Gram kernel, or
associative chunk composition alone. A distinct KSKBL mechanism must specify
what its sequence kernel does beyond these feature families and recurrent
kernel learners. The detailed equation-level boundaries are recorded in
`EWS_PRIOR_ART_SCREEN.md` and
`VOLTERRA_SIGNATURE_PRIOR_ART_SCREEN.md`.

Recurrent signature-feature Gaussian processes are another established
sequence-kernel family. Tóth et al. (AISTATS 2025) define recurrent,
data-driven exponential forgetting over random Fourier signature features
(RFDSF), with a variational Gaussian-process learner. Its feature state uses
ordered higher-order interactions and, as described, does not retrieve
token-indexed historical values by query; it is therefore close to KSKBL's
operational Keyless and Kernel-Based criteria. The same decayed-signature
state recurrence is not available as a KSKBL novelty claim. This does not
establish equivalence to every possible KSKBL architecture. The released
implementation parameterizes its learned decay in the interval \([0,1]\).
See the equation-level audit in `SIMILARITY_AUDIT.md`.

Liang et al. ([NeurIPS 2019](https://proceedings.neurips.cc/paper/2019/hash/7e9e346dc5fd268b49bf418523af8679-Abstract.html)) derive a recurrent kernel machine
with memory state `c_t = X̃ x_t + q_θ(c_{t−1})`, feature output
`h′_t = q_θ(c_t)`,
and learned readout `y_t = A h′_t`. They impose Mercer conditions on the
kernel construction. Under the operational Keyless criterion below, this
is direct prior art: the model carries a recurrent state rather than
retrieving token-indexed historical values through token-address queries.
This classification follows from the paper's equations; it is not the
paper's own use of the term “Keyless.” The paper occupies the broad category
of keyless recurrent kernel sequence learning, without establishing full
model equivalence to any unspecified KSKBL architecture. See
`KERNEL_CAUSAL_STATE_SCREEN.md` and `PRIOR_ART.md`.

## Keyless

For this project, Keyless means that the core does not store token-indexed
address vectors and retrieve past token contents by comparing a current query
against those addresses. Renaming a key, deleting one projection while
retaining equivalent query-conditioned retrieval, or replacing a dot product
with a kernel similarity does not satisfy this definition.

Keyless does not mean parameter-free, projection-free, or input-independent.
This operational definition is a scope boundary, not an originality claim.
It must be reviewed against the exact read and write equations of each
candidate.

Apply the test to both the stored state and the function represented by that
state. A fixed-size primal state does not by itself make a mechanism Keyless:
if its exact dual form is query-to-key kernel regression over historical
values, the read remains query-addressed even when inference does not
materialize a token-indexed key table or Gram matrix.

For KSKBL admission, “no Key projection” is not a sufficient mechanism
definition. A candidate must specify (a) the causal history/state domain of
its positive-definite kernel, (b) how that kernel changes inference-time
state formation, state update, or prediction readout, and (c) how the state
is updated without token-indexed historical addresses or query-conditioned
retrieval of stored token contents. A kernel in the training objective may
support learning, but it cannot substitute for a kernel-dependent causal
sequence operator. A kernel that only compares final outputs, or a recurrent
model with an arbitrary similarity added after the fact, does not meet the
core-kernel condition. A finite support set or learned basis must be described
separately from sequence-history storage and audited for address-based
retrieval. These conditions are an admission contract, not a claim of
novelty; recurrent sequence kernels and RKHS filters are established prior
art.

Tang's 2025 data-driven KKL observer is a concrete broad-category boundary: it
combines a fixed-size causal observer state with an inference-time kernel
ridge readout. Pulling its state-space Mercer kernel back through the causal
state map yields a PSD kernel on observed prefixes. Its support set contains
training observer states and physical-state targets, not token-indexed
values from the active stream; therefore distinguish support memory from
stream-history memory when applying the Keyless test. This is substantial
mechanism-family prior art, but does not establish a generic sequence
prediction model. See `KERNEL_KKL_OBSERVER_PRIOR_ART_SCREEN.md` and P195.

Tang's 2023 online KKL-KPCA observer is a separate boundary case. It grows a
kernel-PCA dictionary from the active stream's causal observer states and
computes each current coordinate by kernel comparison against those stored
states. The outputs are KPCA basis coordinates rather than the stored past
observations, so the equations do not establish retrieval of historical
token contents; however, this is still query-to-stream-support access and
must not be silently treated as an independent dataset-level basis. Record
its KSKBL Keyless classification as Potential Overlap pending human review.
See `KERNEL_KKL_KPCA_ONLINE_PRIOR_ART_SCREEN.md` and P196.

Kernel Bayes filters provide another causal kernel-state boundary. They
maintain an RKHS embedding of a latent-state posterior, update it by kernel
Bayes' rule after each observation, and propagate it through a learned
transition conditional embedding. The current observation is compared with
fixed training supports, while the posterior coefficient vector scales with
the support count. This is direct prior art for recursive kernel belief
states, not a support-independent fixed-width neural sequence layer. See
`KERNEL_BAYES_FILTER_PRIOR_ART_SCREEN.md` and P198.

Published mechanisms use the term Keyless Attention in different ways. Long
et al. (AAAI 2018) score each bidirectional annotation independently and
softmax-pool the sequence; Liu et al. (2024) use similar item-wise scores in
hierarchical EHR embedding pools. Gao and Xu (2026) remove a dedicated key
projection but score each query against cached value vectors. These papers
use their own terminology; the KSKBL criterion remains the project-specific
exclusion of query-addressed token retrieval. The first two examples are
sequence-level pooling modules, not causal streaming state operators. See
PRIOR_ART.md and the equation-level screen in SIMILARITY_AUDIT.md.

Kernel attention remains a relevant boundary even when the similarity is a
valid positive-definite kernel: if the current query evaluates the kernel
against token-indexed historical keys and uses those scores to retrieve token
values, the mechanism is not Keyless under this project's definition.
Racioppo's 2026 Dynamical Kernel Attention (DKA) is a recent example: it derives
attention scores from a stationary latent stochastic differential equation,
but its algorithm still projects queries, keys, and values and reads values by
scoring each query against historical keys. Its cache-eviction bound truncates
that key-addressed computation; it does not establish a Keyless recurrent state.
See `DYNAMICAL_KERNEL_ATTENTION_PRIOR_ART_SCREEN.md` for the equation-level
screen and scope limits.

The phrase “recurrent kernel” is also used for a recurrent matrix in Yotov's
2026 Algebraically Periodic RNN Cells. That work constrains a fixed-state RNN
operator by W^k = I and uses similarity or orthogonal conjugation; it does
not define the symmetric positive-definite function required by this project.
The recurrence is operationally Keyless, but that property alone does not
satisfy the Kernel-Based requirement. See
`ALGEBRAICALLY_PERIODIC_RNN_PRIOR_ART_SCREEN.md`.

Liu et al. (2026) give a recent constant-memory linear-attention example.
Its recurrent feature state is fixed in size, but the read expands exactly
to a query-to-historical-key weighted value sum, so it remains addressed
under this project's full-function Keyless test. Their stated feature map
also applies centered LayerNorm after softplus; softplus before centering does
not guarantee nonnegative final feature coordinates or a positive kernel
normalizer. See `CONSTANT_MEMORY_LINEAR_ATTENTION_SCREEN.md` and P145.

Mandal and Gottwald (2025) fit a fixed-feature ridge map from a complete
dynamical-system state to its next state, then repeatedly apply that map for
autonomous forecasting. This is temporal prediction under a Markov-state
assumption; it does not by itself define a recurrent memory update for an
arbitrary input sequence. It remains a valid sequence predictor for a
restricted fully observed Markov process, and it is close prior art for that
task. A finite feature inner product gives a PSD kernel
on the state domain, while the modeling task remains one-step system
identification. See
`HIT_AND_RUN_RANDOM_FEATURE_MAP_PRIOR_ART_SCREEN.md` and P146.

Alvarez (2026) also shows that, for its specified strictly positive
query-key score family, the normalized readout is not a
continuation-sufficient state; the unnormalized numerator and denominator
are identifiable from allowed continuations. The general dimension theorem
does not require Mercer positive definiteness; the exponential-dot-product
special case is positive definite. The exact assumptions are recorded in
`PRIOR_ART.md` and `SIMILARITY_AUDIT.md`; they are not generalized to all
sequence models.

A causal weighted pool of itemwise scores has an exact stable streaming
implementation using a running maximum, a normalizer, and a weighted-value
sum. This is the standard online-softmax sufficient-statistic algebra, and
its terminal result is permutation invariant when each score and value is a
function of that item alone. A post hoc feature inner product over pooled
vectors is positive definite by construction, but does not make the pooling
update a kernel-learning mechanism. See the K10 rejection record and
Milakov and Gimelshein (2018) in PRIOR_ART.md.

## Learning

Learning means estimating model parameters or a data-dependent state rule
from a stated sequence distribution or finite sample under an explicit
objective. For next-observation prediction, one example is minimizing
expected conditional log loss,
\(\mathbb{E}[-\log p_\theta(X_{t+1}\mid H_t)]\).
The objective, data assumptions, estimator, and generalization target must be
specified for each candidate. An untrained tensor program is an operator
prototype, not evidence of learning capability.

## Core computation operator

Every candidate must define a concrete causal operator
\(\mathcal{A}_\theta\) that maps an observed prefix to its output:

    y_t = A_theta(X_1, ..., X_t).

If the candidate claims fixed-state streaming, it must additionally specify a
state space \(\mathcal{S}\), initialization, update map
\(\Phi_\theta:\mathcal{S}\times\mathcal{X}\to\mathcal{S}\), readout, reset
behavior, and exact correspondence between full-sequence and streamed
execution. A candidate need not use a recurrence merely to be considered as
sequence learning; recurrence is required only when claimed as an objective
or used by the proposed operator.

The operator is KSKBL-admissible only when its kernel role, causal semantics,
learning objective, state/read equations, resource costs, and prior-art
relations are all defined. This contract is not itself an algorithm. At
present, no KSKBL core operator has been accepted.

### Core-mechanism admission checklist

Before assigning a candidate status beyond Pending Review, answer each item
with equations and a scoped comparison:

1. Does the kernel's domain consist of complete causal prefixes, a specified
   causal state, or another explicitly justified history representation?
2. Does the kernel determine or materially alter inference-time history-state
   formation, transition, or prediction readout? A kernel in the training
   objective alone is insufficient.
3. Can the complete read/write computation be expressed without comparing a
   current query with token-indexed addresses for the purpose of retrieving
   stored past-token contents?
4. If streaming is claimed, is state storage bounded independently of
   sequence length, and are initialization, update, reset, and chunk semantics
   specified?
5. What function class, data-generating process, or resource-constrained task
   is not adequately handled by the closest kernel filters, recurrent kernel
   models, sequence-kernel estimators, or delay-window kernel forecasters?
   The comparison includes streaming KAF's finite random-feature model, not
   only sample-indexed kernel regression. It also accounts for SPARE's
   post-training low-rank compression of keyless Mamba-2 recurrent states.
6. What theorem, exact counterexample, or matched-budget experiment could
   falsify the claimed distinction?

The first four items test whether the proposal fits the project-specific
name and engineering scope. They do not establish originality. Items five
and six are needed to motivate and review a research contribution. The
K11 screen in `candidates/K11/DERIVATION.md` shows why a generic RKHS
prediction/innovation correction fails this gate. The 2003 GRETSI kernel
Kalman filter is direct prior art for feature-space state prediction and
observation-innovation correction; see
`KERNEL_KALMAN_FILTER_2003_SCREEN.md`.
Kernel analog forecasting is additional prior art for kernel regression from
delay-embedded histories to future observables; see
`KERNEL_ANALOG_FORECAST_PRIOR_ART_SCREEN.md`.
SPARE adds adjacent prior art for low-rank fixed-subspace compression of
keyless recurrent state-space memory, without a sequence-kernel learning
mechanism; see `SPARE_PRIOR_ART_SCREEN.md`.

## Necessary properties and optional engineering goals

| Property | Status | Audit meaning |
| --- | --- | --- |
| Causal dependence on the observed prefix | Necessary for the first-stage causal sequence task | Future inputs cannot alter earlier outputs. |
| A specified positive-definite kernel or equivalent feature map that determines or materially alters the inference-time causal sequence operator | Necessary for the name Kernel-Based | A kernel used only in training is insufficient; otherwise revise the project name or mechanism description. |
| A defined learning objective and estimation procedure | Necessary for Learning | State how parameters are fitted and what risk is minimized. |
| No token-address lookup through query-to-key comparison | Necessary for the project-specific Keyless definition | Audit the actual computation graph, including implicit feature-space similarity. |
| An explicit mathematical computation operator | Necessary before a candidate can be reviewed | No formula is currently accepted as the KSKBL core. |
| Fixed-size state and streaming update | Project research objective; required for a candidate that claims these properties | State size must be measured in values and precision, not only tensor dimensions. |
| Linear sequence-interaction work | Project research objective | Separate it from projection cost, backward cost, and training activation memory. |
| Parallel training, chunking, mixed precision, and accelerator support | Optional engineering properties until proved and measured | They do not establish mathematical originality. |
| Intel-first, hardware-agnostic execution | Engineering policy | Keep the core equations independent of vendor-specific operations. |

## Originality boundary

These definitions organize the investigation; they are not originality
criteria by themselves. Predictive states, RKHS embeddings, conditional
embeddings, recursive filters, kernel methods, and information bottlenecks
have extensive prior art. A future candidate must show a specific mathematical
contribution beyond using these established objects or changing their names.

The project must not claim complete global originality. A defensible review
can only report what was searched, what was compared, what overlap was found,
and which claims remain unresolved.

For arbitrary real-valued histories, do not require a fixed-dimensional
continuous state to preserve every history distribution injectively. The
topological obstruction and its precise scope are recorded in
`research/FIXED_STATE_CHARACTERISTICNESS.md`. This is a design constraint,
not an accepted KSKBL mechanism.

For a universal exact predictive-law state over a q-symbol alphabet and an
m-token horizon, the law simplex has dimension \(q^m-1\). Any continuous
injective real-vector encoder therefore needs at least that many coordinates
by invariance of domain. This scoped state-dimension bound is not a new
sequence-learning result and does not apply to restricted process families
or approximate prediction; see `research/candidates/K14/DERIVATION.md`.

Kernel state-space (KSS) models are direct prior art for one admissible
family: they combine a finite latent linear recurrence with an RKHS-valued
observation model and use kernel methods for model fitting, residual
monitoring, and sequence-model comparison. They meet the project's
operational Keyless criterion when no token-indexed historical address is
used for retrieval. This classification is a scope finding, not a novelty
claim. It rules out generic claims based on “kernel + fixed causal state +
no Transformer keys.” See
`research/KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md`.

For any candidate that represents a linear statistic of the full history,
exact streaming closure has a sharper test than “the state is small.” Under
the surjectivity assumptions in Zhou et al. (2026), every history direction
discarded by the current state must remain invisible to the next analysis
after history transport. Their factorization and minimum-augmentation
results apply to linear realizations; they do not automatically cover
nonlinear state encoders. A finite state's induced Gram kernel also does not
turn this history realization into a kernel-learning mechanism. See
`research/DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md`.

`research/KERNEL_FEATURE_CLOSURE_CONSTRAINT.md` gives a scoped exact-affine-
closure criterion for finite-rank prefix feature kernels. The criterion is
a Phase 2 design constraint, not a new algorithm or originality result. Its
finite-alphabet realization is structurally within weighted-automaton linear
representations, and its count-feature counterexample shows that closure
alone does not retain order or guarantee predictive value.

Kernel Dynamical Modeling (Ralaivola and d'Alché-Buc, NIPS 2003) is direct
prior art for causal prediction with an operative Mercer feature map and
affine dynamics in the resulting RKHS. Its finite-sample coordinates and
preimage regression differ from a general fixed-width prefix-state learner,
but the broad “kernel feature state + causal dynamics” category is occupied.
See `research/KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md`.

Follow-up prior-art screens add rank-based reduction of linear-attention
states, output-aware Mamba-2 coordinate pruning, balanced write/read
subspaces, spectral rank allocation across layers, and adaptive low-rank
state serving, as well as balanced truncation and Hankel singular-value
regularization in neural state-space models. The Hankel operator of an
input/output sequence map is not a similarity kernel on histories. These are
established operations on recurrent states, not sequence kernels merely
because their statistics involve covariance or matrix factorizations. For
the candidate gate, separate (1) the state representation, (2) the causal
state transition, (3) the mathematical sequence kernel and its domain, and
(4) the learning objective. See
RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md.

### Output-error bounds are not sequence kernels

A finite-horizon upper bound on the output difference between a pretrained deep SSM and its reduced model is a model-reduction guarantee under stated assumptions. It is not, by itself, a positive-definite similarity between histories, a kernel-based learning objective, or a minimax statistical prediction guarantee. Sakamoto and Sato's bound is scoped to stable LQO cascades with residual connections and LayerNorm; its proof was not fully audited here. See `RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md`.

The finite-time H2 norm used to compare a stable state-space system with a reduced model measures input/output approximation error. It does not define a positive-definite similarity on token histories. Sakamoto and Sato's 2025 DDSSM compression paper is direct SSM model-reduction prior art, not kernel-based sequence learning.

### Observation-likelihood closure is not a KSKBL mechanism

For a finite observation alphabet with continuous positive likelihoods
`L_y`, exact updates of nontrivial finite normalized linear-moment states
for every prior require a common invariant feature space under every
multiplication operator `M_{L_y}`. An infinite-image likelihood rules out
such a finite space. If the joint likelihood-profile map has finite image,
its profile-cell indicators form the minimal common invariant space; the
normalized cell masses preserve only targets that are constant on each cell.
The constant-only normalized state is a vacuous exception because it stores
no prior information. These are scoped filtering constraints, not a sequence
kernel, a learner, or an originality claim. See
`research/FINITE_FEATURE_BAYES_CLOSURE.md`.

## Canonical state and pullback-kernel boundary

Canonical realization theory supplies a precise reference for causal state:
histories are equivalent when every common finite continuation produces the
same outputs. Under input forgetting, the quotient classes admit a canonical
append transition and readout. For an already chosen recurrent state map, its
state inner product also induces a positive-semidefinite kernel on histories;
the resulting RKHS can reduce empirical-risk fitting of a linear readout to
the span of reachable states. Neither fact alone gives a new learned
kernel-based transition or guarantees a finite, cheap streaming realization.
See `research/CANONICAL_RECURRENT_REALIZATION_SCREEN.md`. Any candidate based
on predictive quotients, state-induced kernels, or implicit readout reduction
must compare against this construction and account for the state dimension
and training-sample support.

## Direct prior art for kernel memory functionals

Huo, Chaffey, and Sepulchre learn a time-invariant causal system by applying
a positive-definite kernel to past input histories in a fading-memory
Hilbert space, then fit the current-output memory functional in the
associated RKHS. The representer expansion evaluates the current history
against stored training histories. This directly satisfies the broad
description “kernel-based learning on sequences” without token-addressed
key/value retrieval. It does not give the fixed-size recurrent state and
support-independent streaming cost required by the KSKBL engineering
objective. Therefore, kernelization of a past-to-current readout alone is
not a distinct KSKBL contribution. A candidate must derive a different
causal state update and show its mathematical and resource distinction.
See STABLE_KERNEL_SEQUENCE_SCREEN.md.

Colburn et al.'s Functional Wiener Filter is additional direct prior art for
this broad category. It uses a data-dependent, positive-semidefinite
second-moment operator over nonlinear feature-time coordinates to fit a
causal finite-lag predictor by an MMSE projection. Its readout does not
retrieve token contents through query-addressed keys. The source uses a
bounded raw tap window for fixed embedding/window sizes, rather than a
learned compressed recurrent state, and it does not define a single Mercer
similarity over arbitrary complete prefixes. This is a formal boundary, not
a basis for excluding it from broad keyless kernel-filtering prior art. See
`FUNCTIONAL_WIENER_FILTER_PRIOR_ART_SCREEN.md`.

Nonstationary kernel adaptation is also established. Van Vaerenbergh et al.'s
KRLS Tracker incorporates forgetting into Bayesian kernel recursive least
squares with a fixed dictionary budget; its usual support read must be
checked separately under the Keyless rule. Bedi et al.'s DynaPOLK combines
RKHS online gradient updates with greedy kernel-subspace compression and
dynamic-regret guarantees. Zhang and Li analyze recursive regularized RKHS
learning under nonstationary streams. These works do not establish a
complete KSKBL equivalent, but they rule out novelty based only on adding
forgetting, online RKHS fitting, or a memory budget to a kernel predictor.
See `NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md` and P183.

## Recursive kernel evaluation is established prior art

Wang (2026) derives a positive-definite temporal kernel with the paired-
history update \(\kappa_t=b(u_t,v_t)+a(u_t,v_t)\kappa_{t-1}\), where the
coefficient functions are kernels arising from a particular quantum
reservoir. The paper also specifies a fixed-size finite-reservoir state
update and learned linear readout, so it is direct prior art for
support-independent kernelized sequence prediction. Its separate Haar
feature expansion grows exponentially with sequence length in the generic
rank configuration. It does not specify a trainable classical neural
transition or establish equivalence to an unspecified KSKBL core. A proposal
using the same scalar recurrence, a finite-reservoir state/readout mechanism,
or either mechanism's parameter specializations must compare its exact
equations, state budget, readout, and learning rule with this work and the
existing reservoir-kernel literature. See STABLE_KERNEL_SEQUENCE_SCREEN.md.

Under the project's current necessary-property table, Wang's finite QRC
model is a concrete example of the broad KSKBL descriptor: it is causal, its
positive-definite state kernel determines a learned inference-time readout,
and it has no token-addressed query-to-key retrieval. These category-level
properties are not an originality contribution. They do not imply that a
future, fully specified classical KSKBL core is equation-level equivalent to
the QRC model; that comparison requires its actual transition, parameters,
kernel, and estimator.

## Multiscale kernel sequence filters

The gamma-filter literature combines finite tap-state recurrences with
kernel-SVM readouts. Camps-Valls et al. (2009) explicitly construct
composite sum, product, and cross-information kernels across gamma-filtered
time scales. Tuia et al. (2011) define the filter directly in an RKHS and
give recursively computed per-tap Gram kernels; Van Vaerenbergh et al. (2017)
give the corrected recurrence and adaptively combine its time-scale kernels
in batch and online learning. Generic multiscale kernel memory,
RKHS-recursive gamma filtering, and adaptive time-scale kernel weighting are
therefore occupied prior-art directions. This does not imply equivalence to
an unspecified neural architecture or rule out distinct state and learning
mechanisms. The exact changes in Tuia et al.'s 2014 journal follow-up remain
unreviewed. The RKHS state update itself is non-addressing, but its representer
readout compares against stored training states; under the project's
operational Keyless rule, that read requires a separate query-address audit
and is not automatically an admissible Keyless core. See
`KERNEL_GAMMA_FILTER_SCREEN.md`.

### Kernel recurrent systems and support-addressed reads

Zhu's 2013 Kernel Recurrent System makes a positive-definite product kernel
operative in a recurrent transition. Its representer form evaluates the current
state-input pair against prior sample supports. This is not a Transformer QKV
mechanism, but the support-indexed kernel read is not a clear pass under the
project's strict Keyless rule. The hidden vector has fixed width while the
support expansion and KRTRL sensitivities grow over online updates, so the
numeric state alone does not establish fixed total memory. See
research/KERNEL_RTRL_PRIOR_ART_SCREEN.md and P140 in PITFALLS.md.

### KeRNL eligibility filters are not the KSKBL sequence-kernel predicate

KeRNL (Roth et al., 2019) calls its exponential lag weighting a temporal kernel,
but the displayed object filters an eligibility trace in the RNN training rule.
The paper does not define this one-lag function as a symmetric positive-definite
kernel on histories, and it does not alter the inference-time recurrence. Under
the project definition, it is prior art for online recurrent-gradient
approximation, not a Kernel-Based sequence core. See KERNL_PRIOR_ART_SCREEN.md
and P141 in PITFALLS.md.

Lam, Sirignano, and Spiliopoulos (arXiv:2308.14555v4) derive an NTK
bilinear form in the infinite-width training limit of an RNN on ergodic
sequences. The forward sequence operator remains an RNN recurrence; the
kernel governs the limiting parameter-training equation. This is a useful
boundary case: a valid kernel in learning theory does not automatically make
the inference-time sequence computation Kernel-Based under the project
definition. See `RNN_NTK_ERGODIC_DATA_PRIOR_ART_SCREEN.md` and P147.
