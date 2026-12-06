# Originality review

## E4 recursively maintained third-level TensorSketch — 2026-12-06

Applying TensorSketch to the standard depth-three Chen recurrence yields the
E4 projected-state update through the established circular-convolution
identity. KSig already gives recursive TensorSketch signature-feature
updates; the recurrence is attributed prior art, not an Isvik-Team
algorithm. The tested delta keeps levels zero through two exact and
maintains only the projected third-level block. This level allocation is a
scoped engineering hypothesis whose novelty has not been established by the
targeted review. E4 is an attributed adaptation with Potential Overlap and
no originality claim.

The prototype matches the same fixed projection of the dense third-level
state and its input gradient. On three fixed-one-hot associative-recall
splits, mean accuracy was 0.788 at \(R=512\) versus 0.872 for the dense
feature, while recurrent state-coordinate count fell by 43.9%. A CPU pilot
also measured the repository's reference core, but does not establish broad
speed or system-level efficiency. See the E4 derivation, prior-art screen,
and raw result record.

A separate trainable-embedding follow-up on three fresh seeds reached mean
test accuracy 0.336 for dense depth three and 0.275, 0.295, and 0.318 for
E4 widths 8, 16, and 32. Dense depth three was higher on all paired seeds.
At R=32, E4 used 29.6% fewer parameters with 1.79 points lower mean test
accuracy. The result is weak capability evidence and does not change E4's
attributed status.

A frozen one-hot follow-up on a different set of three seeds reached mean
test accuracy 0.473 for exact depth three and 0.289, 0.318, 0.372, and 0.423
for E4 widths 128, 256, 512, and 1,024. E4 R=1,024 reduced feature width by
84.7% with 5.08 points lower mean accuracy. Dense depth three fit all
training examples and had a test generalization gap. This is task-specific
capacity evidence, not an originality or generalization claim.

A paired trainability ablation copied each dense and E4 R=32 initialization
into a frozen-embedding condition and reused the same three data splits. The
mean trainable-minus-frozen test-accuracy changes were -0.23 and +0.88
percentage points, respectively, with mixed per-seed signs. This changes no
mechanism or prior-art assessment; E4 remains an attributed adaptation with
Potential Overlap and no originality claim. See
`E4_PAIRED_EMBEDDING_TRAINABILITY.md` and its raw result.

## Contribution scope

The project does not require every KSKBL contribution to be a wholly new
algorithm. An attributed implementation, adaptation, or extension of an
established method may be investigated when the inherited mechanism is
identified and the proposed contribution is stated and tested separately.
Do not claim inherited equations, state updates, or results as Isvik-Team
work. A renamed reproduction or mechanical combination without a distinct,
verifiable contribution does not pass the research gate. Any novelty claim
must be limited to the specific delta and the prior-art search actually
completed; human review remains required.

## K13 attributed implementation scope — 2026-12-06

K13 remains rejected as a novel or distinct core because its truncated
signature state and induced PSD feature kernel are established methods.
Following the research lead's scope update, the recurrence is permitted as an
explicitly attributed baseline for implementation and learning tests. This
does not change K13's originality status and does not establish a new
contribution. Any future claim must identify and test a separate extension.
See K13's derivation and docs/SIGNATURE_BASELINE.md.

## E1 attributed extension scope — 2026-12-06

E1 implements the established step-two log-signature in compact Lie
coordinates and uses an explicit feature inner product. Its BCH recurrence,
dimension reduction, and PSD property are known mathematical consequences
of the log-signature construction. Direct model and software prior art
includes Logsig-RNN, pathsig, and LogSig-SSM. The feature kernel differs
from K13's ordinary signature kernel, but that mathematical difference is
not an originality claim. E1 is an attributed adaptation and is not assigned
Distinct Candidate status. See its derivation and
LOGSIGNATURE_FEATURE_KERNEL_PRIOR_ART_SCREEN.md.

## E2 selective TensorSketch allocation — 2026-12-06

E2 retains the standard exact step-two antisymmetric log-signature
coordinates and applies the established TensorSketch construction to the
symmetric endpoint outer product. KSig directly develops TensorSketch for
signature features; random-feature signature methods and signature
compression are additional prior art. The project-specific choice of which
coordinates to keep exact is an attributed engineering variant, not a
Distinct Candidate or an originality finding. Across three path samples and
dimensions 2, 4, and 8, the measured approximation crossover depended on
dimension and width. E2 had lower error at some intermediate widths for
dimensions 4 and 8, while the whole-level sketch was lower at the largest
tested dimension-2 width. Both reached the same mean score on a tiny
one-token quadratic probe. This suggests an allocation tradeoff but does not
establish a general advantage. A five-seed finite
event-order task gave K13, E1, and both E2 widths 1.0 test accuracy on four
held-out examples per seed. This shows task feasibility only. No runtime
comparison or human review has been completed. See the E2 candidate and
SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md.
The degree-two TensorSketch variance bound is inherited from Pham and Pagh;
the project only specializes it to E2's feature scaling. An exhaustive
counterexample also prevents treating the exact generic CountSketch
variance formula as an exact TensorSketch result. Neither result supports an
originality claim.

The official full text of Ghanem and Finkbeiner (2026),
arXiv:2611.13005v1, adds direct prior art for the depth-two symmetric /
antisymmetric signature decomposition and reports little accuracy change
from removing the redundant symmetric coordinates in its program-induction
experiments. The paper does not use TensorSketch or E2's hybrid feature map,
so full equivalence is not established. This evidence further limits E2 to
an attributed, task-specific engineering hypothesis: its general
feature-allocation benefit remains unproven. The status remains Potential
Overlap pending broader search and human review.

Cuchiero et al. (2021) and Compagnoni et al. (2023) establish low-dimensional
randomized signature projections and their recurrent reservoir realizations.
The anonymized ICLR 2022 submission *Randomized Signature Layers for Signal
Extraction in Time Series Data* gives a concrete random-vector-field
realization and time-series classification evaluation. It is direct prior
art for low-dimensional random signature representations, but its displayed
state update is not E2's TensorSketch block map. The anonymized PDF does not
allow us to verify its author/version relationship to arXiv:2201.00384, so
the records are treated as related, not independent, evidence.
In orthogonal depth-two coordinates, E2 is the block map that keeps the
constant, endpoint, and area components unchanged while TensorSketching only
the symmetric endpoint outer product. The sources inspected do not give
this exact TensorSketch block map, but E2 is a structured specialization of
the existing projected-signature feature family rather than a new general
compression principle. See the expanded equation-level screen.

A follow-up synthetic teacher probe found a task-specific learning signal:
at equal feature widths, E2 outscored whole-level CountSketch in 30-seed
paired means across all tested budgets at dimensions 4 and 8, while the exact
full signature remained strongest. The teacher was deliberately constructed
from endpoint-quadratic and area features, and some dimension-2 paired
intervals included zero. This supports a limited engineering question only;
it does not raise the originality status. See
`research/E2_AREA_ENDPOINT_ALLOCATION.md`, P221, and the raw JSON artifact.

## Context-conditioned SSM operator modulation — P215

MaRK is adjacent prior art for bounded, context-conditioned changes to SSM
operators and for low-dimensional context-to-parameter maps. Its
“Markov-adapted recurrent kernel” terminology does not establish a Mercer
kernel on ordered prefixes, and its evaluated Hydra BERT backbone is
bidirectional. This is a scoped comparison, not a complete-model equivalence
claim or an assessment of the source's overall originality. No KSKBL
candidate is admitted. See P215 and MARK_PRIOR_ART_SCREEN.md.

## MinMax recurrent sequence computation — P214

MinMax RNC is adjacent prior art for address-free recurrent state updates,
scan-based evaluation, and formal expressivity results. Its max/min
transition is a distinct published mathematical mechanism and must not be
reused or renamed as a KSKBL core. The inspected formulation does not specify
an operative Mercer kernel on sequence prefixes or a kernel-dependent
prediction operator. This is not a complete-model equivalence claim or an
assessment of the paper's overall originality. No KSKBL candidate is
admitted. See P214 and `MINMAX_RNC_PRIOR_ART_SCREEN.md`.

## Kernel-attention capacity boundary — P213

The exponential-rank result for normalized nonnegative kernel attention and
the symmetric-cone KATA feature family establish direct prior art for
query–key kernel feature geometry and associative-recall capacity analysis.
They do not supply a Keyless complete-prefix sequence core, and the lower
bound is scoped to its stated attention and resource model. The sources are
not asserted equivalent to K0–K18; no KSKBL candidate is admitted. This
screen does not audit either paper's overall originality. See P213 and
`KERNEL_ATTENTION_CAPACITY_PRIOR_ART_SCREEN.md`.

## Generalized Residual Closure boundary — P212

GRC (arXiv:2612.04596v1) is a broad continual-learning theory and wrapper
around arbitrary backends, not a specified KSKBL sequence-prediction core.
Its finite Hankel–Schur rank condition and constrained stable–plastic
response operator are relevant component-level precedents. The paper's
“callable relation kernel” is not shown to be a positive-definite function
on complete sequence prefixes, and the positive-semidefinite plasticity
operator is not such a kernel. This screen neither establishes full-model
equivalence nor judges the paper's overall originality. No KSKBL candidate
is admitted; human review is pending. See P212 and
`GENERALIZED_RESIDUAL_CLOSURE_PRIOR_ART_SCREEN.md`.

## Streaming Recurrent Memory boundary — P211

Elsayed, Pham, and Mahmood's SRM (arXiv:2610.34833v1) combines a fixed
content-time key-value write, a learned query-addressed read, and a separate
Householder tracking state under one-step streaming learning. The unrolled
read remains query-to-key retrieval. This occupies that adjacent mechanism
family and fails KSKBL's strict Keyless criterion; it does not define a
Mercer kernel over complete prefixes. This finding does not assess SRM's own
originality or prove complete-model equivalence. No KSKBL candidate is
admitted. See P211 and
`STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md`.

## Query-conditioned delta state writes — P210

Park, Kim, and Park's Q-Delta (ICML 2026) adds query feedback to the residual
of a key-directed delta write. The update uses
\(x_t=k_t+\lambda_tq_t\), while its output reads \(S_tq_t\); the
paper's own recurrence expansion expresses that read as query matching with
time-evolved historical keys. This is direct prior art for query-conditioned
delta feedback, not a Keyless sequence-kernel core. It supplies no Mercer
kernel on complete ordered prefixes. No complete-model equivalence, copying
claim, or KSKBL candidate follows. See P210 and
`Q_DELTA_PRIOR_ART_SCREEN.md`.

## Factorized higher-order attention — P206–P208

The order-two product of query–key scores is exactly a linear inner product
after Kronecker lifting. Its causal numerator can be represented either by a
lifted matrix state or by a reshaped three-way rank-one tensor state, so this
representation change alone is not a distinct mechanism. HLA v1 predates TLA
and already defines the tied-query F-factor score and additive lifted state;
TLA's independent-query and delta-write variants require separate
comparison. RunningTensor and TLA occupy the same additive tensor state/read
family under an explicit mode permutation. HOLA v2 supplies a later
factor-untied formulation and tied-query rank analysis. Based and TaylorShift
are earlier prior art for the tied quadratic Taylor term; their full
degree-two Taylor score also includes constant and linear components.
PolySketchFormer is prior art for sketched polynomial attention. These
methods use query-addressed historical-value retrieval and do not meet the
strict Keyless gate; the reviewed papers do not define an operative Mercer
kernel over complete ordered prefixes. This screen does not establish
plagiarism or priority between authors. No KSKBL candidate is admitted. See
P206–P208 and
`HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`.

## Triadic linear attention — P205

Sieberling et al. (2026) define a third-order key–second-key–value state
whose additive update and two-query read are exactly equivalent, after
permuting tensor modes, to RunningTensor's value–key–address core. The
scalar-decay delta updates also coincide under matched features and gates;
TLA's per-slice forgetting and the papers' surrounding blocks differ. This
is direct prior art for the tensorized linear-attention mechanism family,
not evidence of full-model equivalence between the papers and not a KSKBL
candidate. TLA also cites tensor-product representation foundations and a
2018 recurrent model using third-order tensor-product memory for graph
reasoning; that is component/family prior art with task-specific operations,
not full-model equivalence. The query-key read fails the strict Keyless
condition, and no Mercer kernel on complete prefixes is established. No
candidate is admitted. See P205 and
`TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md`.

## Higher-order recurrent tensor memory — P203

RunningTensor (Herranz-Celotti, Rrapaj, and Guigue, 2026) is direct prior
art for order-three recurrent state, multi-axis query/address reads,
rank-one tensor writes, forgetting, and a lifted DeltaNet-style update.
Its current read uses query vectors to score stored key/address pairs and
weight historical values, so it fails the strict Keyless gate. Its
tensor-product token-feature score is not by itself a Mercer kernel on
complete prefixes. This is family-level prior art, not complete-model
equivalence to K0–K18. No candidate is admitted. See P203 and
`RUNNINGTENSOR_PRIOR_ART_SCREEN.md`.

## Innovation-driven selective state updates — P202

KOSLM and KOSS already occupy the broad mechanism family in which an
input/state prediction residual drives a learned gain that modulates a
recurrent or state-space transition. This blocks novelty claims for
innovation-conditioned selection alone. Their reviewed equations do not
define an operative Mercer sequence kernel, and no KSKBL candidate was
compared at complete-model level. The exact-Kalman-gain interpretation also
requires care: one innovation value does not identify the prior covariance
across regimes. Human review remains pending. See P202 and
`KALMAN_GAIN_SELECTIVITY_PRIOR_ART_SCREEN.md`.

## Kernel Bayes filters — P198

Fukumizu, Song, and Gretton (2013) and Xu et al. (2022) establish recursive
kernel Bayes filters that represent latent-state beliefs by RKHS mean
embeddings, update them with conditional kernel operators, and propagate
them with learned latent transition models. This directly occupies the
family of causal kernel belief-state updates. The empirical representation
uses training-example support coefficients, and the task is latent-state
filtering rather than generic next-token prediction. No complete-model
equivalence to a KSKBL candidate is asserted. A marginal future embedding
without the conditional/joint state is insufficient for unrestricted
recursive prediction; KBF supplies an established solution under its
latent-Markov assumptions. See P198 and
`KERNEL_BAYES_FILTER_PRIOR_ART_SCREEN.md`.

## Online KKL-KPCA observer — P196

Tang (2023) is direct mechanism-family prior art for a causal KKL observer
whose state is mapped by online Mercer-kernel PCA, with a dictionary grown
from the same observation stream and updated alongside the component
coefficients. Its current-state read compares against stored stream-derived
supports, but combines KPCA coefficients rather than returning the stored
past observations as values. This leaves the project's exact Keyless
classification at **Potential Overlap** pending human review. The source is
a nonlinear physical-state observer, not a generic sequence predictor; no
full-model equivalence to any K0–K18 candidate is established. The broader
kernel state-space sequence family is already direct prior art in Siyahjani
et al. (2014) and Motiian et al. (2017). Do not claim the broad causal
kernelized-state-map family as unexplored. See P196,
`KERNEL_KKL_KPCA_ONLINE_PRIOR_ART_SCREEN.md`.

## Causal observer-state kernel ridge readout — P195

Tang's 2025 data-driven KKL observer is broad-category prior art for a causal
fixed-size recurrent state with a kernel ridge readout that remains active
at inference. Its state-space kernel induces a PSD prefix kernel by
composition with the causal state map. This rules out presenting that broad
combination as an unexplored KSKBL mechanism. The paper addresses
system-specific state estimation, not generic sequence prediction. This
screen does not decide equivalence to any individual K0–K18 candidate. It
uses an offline support set, so
support memory and per-stream history memory must remain separate in any
comparison. Human review is pending; this is not a global originality
determination. See P195 and
`KERNEL_KKL_OBSERVER_PRIOR_ART_SCREEN.md`.

## Variable-order fractional memory prior art

LOFT-RNN's accessible abstract describes an input/state-conditioned order
for a type-I Caputo history recurrence. NvoFDE (AAAI-25, 2025) already
defines a learnable order dependent on time and hidden features, while
Huang et al. (2020) study variable-order fractional discrete-time recurrent
networks. This is substantive component-family overlap for any candidate
whose only distinction is an adaptive fractional memory order. It does not
establish complete-model equivalence to a KSKBL mechanism.

The LOFT-RNN article is assigned to a January 2027 issue, but its Crossref
deposit and a secondary abstract page are dated August 2026. The exact
publisher online-first date is unresolved, and direct full-text access
failed. Its fractional lag operator is not, by itself, a symmetric
positive-definite kernel on sequence histories. The available material does
not establish a KSKBL operational sequence kernel or permit complete
Keyless classification. No candidate status changed and no originality
certification is made. See P192 and `LOFT_RNN_PRIOR_ART_AUDIT.md`.
NvoFDE's differential and integral branches are not generally equivalent
when the order varies; the equation-level boundary is recorded in P193.

## Echo prior-art boundary

Echo is established adjacent prior art for fixed-state kernel-ridge
key-value retrieval, cross-temporal covariance, and a learned operator
power filter. Its explicit query and key projections fail KSKBL's strict
Keyless criterion. This component-family overlap does not prove equivalence
to every possible KSKBL mechanism, but it rules out presenting the same
retrieval construction as an independent KSKBL core. The paper's
sequence-wide normalization also requires an explicit causal audit because
its fixed ridge coefficient prevents common-scale cancellation. See P191
and `ECHO_PRIOR_ART_CAUSALITY_AUDIT.md`. No candidate status changed and no
originality certification is made.

## Policy

Every candidate receives a dated derivation record, a prior-art comparison, a
similarity assessment, source provenance, and a human-review field. The
assessment labels are Pending Review, Potential Overlap, Substantially
Equivalent, Distinct Candidate, and Rejected.

Review the individual recurrence traps in research/PITFALLS.md at the start of
each candidate cycle. Record why each applicable item has been ruled out; a
general statement that the candidate is different is insufficient.

An automated or AI-assisted assessment is not academic certification.
Distinct Candidate would mean only that the documented search found a
substantive difference; it would not establish global novelty. The project
owner must review a candidate before any publication or novelty claim.

## P188 initial-state sensitivity direction screen

The Frobenius Gram kernel of initial-state Jacobians is PSD by the standard
feature-map identity. The additive LTI counterexample shows that this feature
depends only on sequence length, not token values. The nonlinear case remains
open in general, but no predictive learning rule or inference operator was
derived. Tino's state-induced temporal kernel and the parameter-gradient
RNTK are adjacent prior art with different feature maps; Graves's sequential
Jacobian is a sensitivity diagnostic, not a sequence kernel. Exact equivalence
is not claimed. The direction was rejected before K19 registration for
failing the project mechanism gate. This is not a global originality
certification. Human review remains pending. See
INITIAL_STATE_SENSITIVITY_KERNEL_SCREEN.md and SIMILARITY_AUDIT.md.

## P186 direction screen

The collision-probability function built from randomized polynomial prefix
fingerprints is PSD by a one-hot feature-map argument. That proof establishes
kernel validity, not algorithmic originality. Polynomial fingerprints,
hash-based kernel computation, general sequentialized kernels, and random
string embeddings are documented prior art. The inspected sources do not
prove that the exact combination is equivalent to a single complete model.
The direction was nevertheless rejected before K19 registration because it
specified no distinct learner, kernel-dependent capability, or
resource-matched advantage. Classification: component overlap and likely
mechanical combination; no global novelty claim. Human review remains
pending. See ROLLING_FINGERPRINT_SEQUENCE_KERNEL_SCREEN.md and
SIMILARITY_AUDIT.md.

## P187 follow-up to the bounded-support boundary

Applying a standard online RKHS update to examples \(u_t=H_t\) gives a
sequence-domain kernel predictor, but the representer expansion and optimizer
are generic online learning. Truncation and support budgeting have prior art;
an explicit finite feature map yields standard online linear optimization.
The cited sources are not shown equivalent to a complete KSKBL model, and a
support set must be audited separately under the operational Keyless rule.
The generic reduction was not registered as K19. This refines P106; it is
not a global originality determination. Human review remains pending. See
ONLINE_RKHS_PREFIX_LEARNING_BOUNDARY.md and SIMILARITY_AUDIT.md.

## Iterative research loop

Prior-art search, mathematical exploration, argument, and prototype work can
proceed in short documented iterations. Iteration does not permit a candidate
to be treated as original before its audit.

1. State the concrete learning problem, constraints, and candidate hypothesis
   before implementing it. Derive the equations from elementary mathematics;
   do not use a published architecture as a template.
2. Keep every derivation and prototype dated and isolated under a candidate
   record. Mark unreviewed work Pending Review. Do not place it in the accepted
   KSKBL core or describe it as original.
3. Continue searching primary literature while exploring. Record sources,
   versions, equations inspected, search dates, and access limits.
4. For every new relevant result, compare equations, update rules, invariants,
   state representations, and computational graphs. If a substantial overlap
   appears, stop promoting that prototype and reject or redesign it.
5. Preserve failed candidates and unfavorable evidence. Tests and benchmarks
   can validate correctness or utility; neither proves originality.
6. Assign Distinct Candidate only after the documented audit finds a
   substantive distinction within its stated scope. This label is provisional,
   requires human review, and does not prove global originality.
7. Keep third-party baseline code isolated. Existing K0 code and tests are
   audit artifacts for a rejected diagnostic; they are not an accepted KSKBL
   core.

An absolute global originality guarantee is not supportable from finite
literature searches. The enforceable commitment is to avoid copying or
intentionally adopting known third-party core mechanisms, disclose any
overlap found, and reject candidates that fail the mathematical audit. The
Tests in tests/test_prior_art_equivalence.py encode known K0 overlaps for
rejection; they do not validate a new candidate.

## Candidate register

| Candidate | Status | Human review | Decision |
| --- | --- | --- | --- |
| K0: constant-decay accumulation | Rejected | Pending | Exact restricted case of a 2017 sequence-kernel-derived recurrent module with a learned decay vector; also a diagonal LTI recurrence and a rescaled simple exponential smoother. TKRNN provides additional component-level prior art for exponential leaky traces, but is not full-model equivalent and does not define a Mercer sequence kernel. Retain only as a diagnostic baseline; see `TKRNN_PRIOR_ART_SCREEN.md`. |
| K1-A: finite-horizon characteristic-kernel future embedding | Rejected | Pending | Its state is an exact restricted HSE-PSR representation specialization under singleton action, matching finite test horizon/kernel, and population operators; this is not full-algorithm equivalence. The marginal finite-horizon embedding is not recursively closed in general. Retain as a documented hypothesis and counterexample. |
| K1-B: bounded-information predictive compression | Rejected | Pending | The derived objective is predictive rate-distortion / past-future information bottleneck; recursive predictive bottleneck methods also exist. No distinct update rule or theorem was derived. |
| K1-C: all-horizon predictive-equivalence quotient | Rejected | Pending | This is the established PSR/causal-state notion of exact predictive sufficiency, not a new learned computation rule. |
| K2: finite-state predictive-law packing bound | Rejected | Pending | The proposition is an elementary metric-packing lower bound, not an algorithm; finite-state prediction and recent recursive-memory work already study state capacity and prediction-versus-continuation costs. Retain only as a design constraint and finite witness. |
| K3: antisymmetric ordered-pair state | Rejected | Pending | A fixed antisymmetric projection of ordered second-order tensor features; related sequence kernels predate this candidate. Retain only as an isolated diagnostic. |
| K4: continuation-sensitive predictive distance | Rejected | Pending | A bounded-trace behavioral pseudometric with no learning rule or positive-definite kernel; overlaps established behavioral pseudometrics, approximate bisimulation, and K1-C continuation equivalence. Retain as a specification constraint only. |
| K5: Hankel-rank predictive realization | Rejected | Pending | The minimal state and symbol update are established weighted-automaton and spectral-PSR realization results; no positive-definite kernel is specified. Retain as a state-realization baseline only. |
| K6: discounted continuation kernel | Rejected | Pending | The discounted trace-behavior distance overlaps established probabilistic-process metrics; exponentiating a conditionally negative definite distance is a standard Schoenberg transform. It defines no learned sequence state or training rule. Retain only as a cited kernelization diagnostic. |
| K7: Hellinger-quantized predictive filtering | Rejected | Pending | The recursive Bayesian filter with finite-state rounding is substantially equivalent to established quantized filtering; the Hellinger kernel changes only the quantizer geometry, with no new stability theorem, learning principle, or capability established. No implementation was made. |
| K8: basis-transported kernel mean state | Rejected | Pending | The update is the standard recursive empirical kernel mean expressed in a supplied changing finite-rank basis; basis transport is ordinary coordinate change. The moment-derived instantiation collides on a two-token reversal, while K8 specifies no path-dependent basis update. KAPS directly occupies adaptive RKHS subspaces and online filtering. The related 2025 arXiv v1 transfer equations fail exact function preservation in a linear-kernel counterexample; the 2026 journal equations remain unavailable and this finding is version-scoped. No unmet task-level gap was established. Retain only as a failed derivation, two-token collision witness, and isolated projection-identity diagnostic. See KAPS_TRANSFER_AUDIT.md. |
| K9: positive exponential-mixture history kernel | Rejected | Pending | A positive Laplace-mixture approximation of a power-law lag response yields a finite diagonal exponential state-space bank; its one-mode case is K0. FRAC (arXiv:2609.36314, 2026) and VORT (arXiv:2605.08966v1, 2026) use finite exponential modes for fractional/power-law memory. FRACTAL (arXiv:2605.08833v1; ICML 2026) derives fractional Jacobi/HiPPO recurrent projection dynamics and an LTI diagonal-mode implementation; its unaugmented scalar LTI filter intersects K9's general fixed-readout mode family under matching rates and coefficients. This is not full-model equivalence. FRACTAL's projection coefficients admit a finite-feature interpretation, but its paper does not formulate a Mercer sequence-history kernel as the learning mechanism; the audit therefore leaves its formal KSKBL Kernel-Based eligibility unresolved. Its displayed v1 matrix equations have endpoint divergence and operator-definition issues (see `FRACTAL_PRIOR_ART_AUDIT.md`), which do not erase its prior-art relevance. A fixed-coefficient K9 filter and a matching FRAC mode bank have an exact input-output intersection under diagonal state rescaling, but this is not equivalence of the complete architectures. VORT's fixed-bank recurrence is a component intersection; its GL weights differ from K9's finite-lag weights, and its full query-key retrieval is not Keyless. VORT's displayed SOE theorem has equation-level issues recorded in `VORT_PRIOR_ART_AUDIT.md`; its guarantee is not relied upon. RetNet (2023) uses fixed per-head exponential decays for multiple time scales; recurrent-state sequence kernels and prefix scans are established. Song (2026, arXiv:2610.08816v2, Theorem 1) gives a matching state-count/forecast-risk exponent for K9's zero-based power-law lag after index alignment, under a specified stable regular-spectrum stationary prediction model and linear-state class. This is prior art, not a K9-specific theorem or kernel-learning contribution; no finite bank was instantiated. The explicit feature inner-product kernel is positive definite but standard. No distinct K9 capability was established, and no core implementation was made. |
| K10: query-free stable weighted pooling | Rejected | Pending | The itemwise softmax-weighted sum is established Keyless Attention pooling (Long et al., 2018; Liu et al., 2024). Its stable running maximum and normalizer follow online softmax (Milakov and Gimelshein, 2018); weighted-value accumulation and chunking are used in FlashAttention (Dao et al., 2022). The terminal itemwise pool is permutation invariant and does not use a positive-definite kernel in its learning rule. An isolated NumPy witness checks algebraic identities only. |
| K11: RKHS prediction and innovation correction | Rejected | Pending | The generic Mercer-feature state prediction plus observation-innovation correction is already a core component of Ralaivola and d'Alché-Buc's 2003 kernel Kalman filter and has a later equation-level development in the Kernel Kalman Rule (Gebhardt et al., 2019). This is component-family overlap, not a finding that either complete state estimator is equivalent to a general neural token predictor. No task-level gap was specified, so no implementation or experiment was warranted. See `candidates/K11/DERIVATION.md` and `KERNEL_KALMAN_FILTER_2003_SCREEN.md`. |
| K12: finite-group product state with kernel readout | Rejected | Pending | Marchetti et al. (ICML 2026) directly study finite-group cumulative products and construct a quadratic RNN whose decoded hidden outputs equal encoded prefix products (arXiv v2 Eqs. 19–21), plus a parallel tree construction. This is overlap in computed task/prefix map, not an assertion that the internal state parameterizations or arbitrary added kernel readouts are identical. The state kernel is a standard PSD pullback, and the product quotient loses histories that share a product. No distinct learning objective or capability was established. See candidates/K12/DERIVATION.md. |
| K13: truncated path-signature state | Rejected | Pending | The finite-order tensor state, its chunk product, and its induced PSD kernel are standard truncated path-signature/signature-kernel constructions. K13 extends K3's order-two projection but does not change the core algebra. Király–Oberhauser (2019) and recurrent signature-feature learning (Tóth et al., 2025) are direct prior art. No distinct learner or task capability was established. See `candidates/K13/DERIVATION.md`. |
| K14: predictive-law quotient kernel | Rejected | Pending | The direct-sum cylinder embedding is a valid characteristic feature map for future laws on a finite alphabet, and the Gaussian transform is PSD by Schoenberg's theorem. Its state semantics and conditioning/shift update substantially overlap RKHS kernel causal states and HSE-PSRs; the radial transform adds no distinct update or learning rule. Exact universal continuous encoding of all horizon-m laws needs at least q^m - 1 real coordinates, by a standard invariance-of-domain argument; this is a design constraint, not a new theorem. The exact all-horizon feature is infinite, and finite-horizon truncation is not recursively closed for unrestricted processes (parity witness). No task-level capability was established. See `candidates/K14/DERIVATION.md` and `KERNEL_CAUSAL_STATE_SCREEN.md`. |
| K15: circular predictive moments | Rejected | Pending | The update is Bayesian circular filtering in Fourier coordinates, with established finite-Fourier circular-filtering prior art. Positive kernel weights are invertible moment-coordinate scalings, and unrestricted finite moments are not closed under the update. A fixed uniform prior also admits an ordinary count sufficient statistic with growing bit width; it supplies no kernel-learning rule. No task-level kernel advantage was established. No core implementation was made. See `candidates/K15/DERIVATION.md`. |
| K16: kernel-smoothed renewal-age hazard | Rejected | Pending | The renewal age and discrete hazard are standard; the next-event likelihood is the ordinary discrete hazard likelihood. The proposed age-kernel estimator is a kernel-weighted conditional event rate, within established kernel hazard estimation and kernel-weighted risk-set methods. Recursive and one-pass kernel hazard estimators are also prior art. The kernel is operative in the prediction readout for this task; the deterministic age transition is not itself kernel-dependent. These are estimator-level/component overlaps, not equivalence of complete architectures. Direct support evaluation grows with the number of distinct training ages; one-pass estimation alone does not imply a fixed-size sequence state. No core implementation or experiment was made. See `candidates/K16/DERIVATION.md` and `K16_STREAMING_HAZARD_PRIOR_ART_SCREEN.md`. |
| K17: RKHS projection transition | Rejected | Pending | For finite features, the transition is a generalized Householder rank-one recurrence; the same factor occurs in DeltaProduct and the same vector equation occurs in SRM's tracking channel. This is scoped transition/component overlap, not full-model equivalence. The exact infinite-RKHS form can require growing section support, and no distinct task or learning rule was established. No implementation or tests were made. See `candidates/K17/DERIVATION.md`. |
| K18: discounted finite-history kernel regression | Rejected | Pending | The objective is standard exponentially weighted least squares in explicit history-kernel features. With discounted ridge, the inverse recursion is EW-RLS; fixed ridge adds an isotropic correction but does not create a new estimator. KRLS-T and nonstationary RKHS online-learning methods constrain the broader direction. No distinct sequence operator, capability, or guarantee was established. This is not complete-model equivalence to one source. No implementation, tests, or experiments were made. See `candidates/K18/DERIVATION.md` and `NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md`. |

## Attributed extension register

| Extension | Status | Human review | Decision |
| --- | --- | --- | --- |
| E1: depth-two log-signature feature kernel | Established-method adaptation; no originality claim | Pending | The recurrence and compact Lie coordinates are standard. The project implements a keyless causal prefix feature kernel and compares it with K13; the five-seed toy result is limited to the event-order task. It is not a Distinct Candidate. See candidates/E1_LOGSIGNATURE_FEATURE_KERNEL.md and LOGSIGNATURE_FEATURE_KERNEL_PRIOR_ART_SCREEN.md. |
| E2: selective TensorSketch of the symmetric degree-two term | Established-method adaptation; Potential Overlap; no originality claim | Pending | TensorSketch of signature features, randomized signature projections, and the depth-two signature decomposition are prior art. A 30-seed-per-dimension task-aligned probe found E2 above equal-width whole-level CountSketch at all budgets for dimensions 4 and 8; two dimension-2 intervals included zero. A separate variable-length order task gave E2 R=4 1.0 held-out accuracy across three seeds at 11 features, while the exact signature averaged 0.9987 at 13 features and exact log-signature used 7 features with 1.0 accuracy. These scoped results test an engineering allocation hypothesis only and do not change the originality status. See candidates/E2_SELECTIVE_TENSORSKETCH.md, E2_AREA_ENDPOINT_ALLOCATION.md, VARIABLE_LENGTH_ORDER_EXPERIMENT.md, and SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md. |
| E3: third-level CountSketch readout | Established-method adaptation; Potential Overlap; no originality claim | Pending | CountSketch and compressed signature features are established. A three-split task experiment tested fixed one-hot associative recall at four sketch widths. R=512 reduced readout parameters by 43.9% and lowered mean accuracy from 0.872 to 0.802; the dense signature core remained unchanged. This is a readout-width tradeoff, not a new sketching mechanism or system-efficiency result. See candidates/E3_LEVEL3_COUNTSKETCH_READOUT.md and SIGNATURE_LEVEL3_COUNTSKETCH_PRIOR_ART_SCREEN.md. |
| E4: recurrent third-level TensorSketch state | Established-method adaptation; Potential Overlap; no originality claim | Pending | KSig already gives recursive TensorSketch signature features. E4 keeps levels zero through two exact and recursively maintains a sketch of level three. Fixed-feature tests and a CPU pilot show a state-width / accuracy / reference-latency tradeoff. A separate trainable-embedding test scored below dense depth three on all three fresh seeds, with weak absolute fit. A frozen one-hot task reached 0.423 mean test accuracy at R=1,024 versus 0.473 for dense depth three, with 84.7% lower feature width. These results do not establish novelty, end-to-end speed, or broad learning performance. See candidates/E4_RECURSIVE_TENSORSKETCH_STATE.md, E4_TRAINABLE_ASSOCIATIVE_RECALL.md, E4_FIXED_ONEHOT_COMPOSITIONAL_RECALL.md, and RECURSIVE_SIGNATURE3_TENSORSKETCH_PRIOR_ART_SCREEN.md. |

K14's base future-path kernel also has an exact formula-level predecessor:
Hamzi and Hutter's 2026 Solomonoff prefix-tree kernel sums the same shared
prefix indicator features with weights \(2^{-|u|}\) (Eq. 16). K14 omits the
empty-prefix feature and extends the convergent formula from finite strings
to infinite paths. This is an exact base-kernel component overlap, not
equivalence of their complete framework to K14. Combined with the predictive
state and update overlap below, it leaves no distinct K14 core mechanism.

The embedding norm in the outer Gaussian is also exactly the standard MMD
distance between future laws under the cylinder kernel. The MMD mean-
embedding identity and its kernel-expectation expansion are established by
Gretton et al. (2012). Thus K14 combines an existing shared-prefix kernel,
kernel mean embeddings/MMD, and a standard radial transform; it does not
define a new predictive discrepancy or fitting rule.

RFSF-DP and RFSF-TRP are additional direct component prior art for causal
signature-kernel features with diagonal or tensor random projection. Both
admit fixed-state recurrences for fixed truncation and feature dimensions;
DP's state grows exponentially in truncation order, while TRP has fixed-width
levels. These are feature-level findings, not complete-model equivalence to
an autoregressive neural learner. This evidence further narrows future
novelty claims and does not change K13's Rejected disposition. See
RFSF_STREAMING_AUDIT.md.

Wieck-Sosa and Shalizi's 2026 predictive-state study is additional
strong prior art for infinite-memory prediction with finite recursively
sufficient states. The authors frame their random Fourier features as
identification witnesses, but the feature map induces a finite-rank positive-
definite kernel on future blocks and a kernel on histories through conditional
feature means. The injective embedding has an abstract conjugate transition,
which is a coordinate change rather than a distinct update mechanism. The
estimator uses an RNN to estimate the embedding and does not compute the
conjugate transition explicitly. This is substantial overlap with KSKBL's
keyless kernel-feature scope, but not a
complete-model equivalence to an unspecified candidate. No KSKBL candidate is
opened. See PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md.

## Consolidated originality finding: 2026-12-05

No candidate currently meets the project's originality gate. This is the
working research conclusion, not a claim that a global literature or patent
search has proved nonexistence. K0–K15 remain rejected as KSKBL core
contributions. K0–K3 code and tests are diagnostic artifacts; K4–K15 were
rejected before a core implementation. K4–K7 have no code; K8 has an
isolated NumPy projection witness, K9 has a derivation plus an isolated NumPy
equivalence witness, and K10 has an isolated NumPy pooling-identity witness.
K15 has an isolated NumPy witness for its prior-class nonclosure example.
These diagnostics are not integrated into the core.
K11–K15 have no core code. No candidate is approved for integration.

The K3 recheck makes its mathematical relation more precise. Under the
explicit convention that input tokens are increments of a piecewise-linear
path, K3's entire feature state is a fixed linear projection of the
degree-two truncated path signature. Its scalar kernel is the corresponding
projected feature inner product, and its chunk composition follows from
Chen's identity. This is not identity with the full signature kernel or a
complete published learning system; it does remove the proposed state and
chunk rule as independent core novelty. The derivation and scope are recorded
in [`candidates/K3/DERIVATION.md`](candidates/K3/DERIVATION.md) and
[`SIMILARITY_AUDIT.md`](SIMILARITY_AUDIT.md).

The next originality work must start from a specified sequence prediction
problem, a process class, a loss, a finite-precision resource model, and a
falsifiable capability not supplied by the reviewed prior art. It must derive
a mechanism before implementation, compare state-coordinate and
kernel-feature transformations against the closest sources, and stop if the
candidate reduces to a known feature map, objective, recurrence, behavioral
metric, generic packing bound, or Hankel-rank realization. K4 adds the
constraint that a continuation distance alone does not provide a learned
update or a valid kernel. K5 adds the constraint that exact finite-rank
state closure is already provided by weighted automata and spectral PSRs.
K6 adds the constraint that applying a general positive-definite transform to
a discounted behavioral metric does not by itself supply a sequence-learning
architecture. K7 adds the constraint that quantized Bayesian filtering plus
a standard belief-space kernel does not become a distinct sequence learner by
changing the quantizer metric; any new error guarantee must be proved in that
metric and compared against recursive filter quantization. The current audit
also screens out a generic combination of recurrent kernel-state feedback,
online kernel adaptation, fixed-budget support pruning, and stability
constraints as insufficient on its own. It does not identify a surviving
KSKBL mechanism or support an originality claim. Human review remains
required.

## K1 and K2 adjudication

The audit does not support an affirmative originality claim for K1 or K2.
K1 is a family of three mathematical hypotheses, not one completed algorithm;
each hypothesis has a different established predecessor:

- **K1-A, finite-horizon kernel embedding:**
  `E[phi(F) | H=h]` is a kernel mean embedding of a conditional future law.
  Characteristicness gives injectivity, but the representation principle is
  already covered by predictive-state representations and Hilbert-space
  embedded PSRs; PSRNNs add learned recurrent predictive-state updates. Under
  a singleton action feature equal to one, matching finite test horizon and
  feature map, and population operators, K1-A is exactly the state obtained
  by evaluating the HSE-PSR conditional operator on that action feature.
  This is restricted representation-level equivalence, not complete-model
  equivalence. Its marginal finite-horizon state also fails recursive
  closure for unrestricted processes. See [Boots et al. (2013)](https://proceedings.mlr.press/r11/boots13a.html)
  and [Downey et al. (2017)](https://proceedings.neurips.cc/paper_files/paper/2017/hash/2bb0502c80b7432eee4c5847a5fd077b-Abstract.html).
- **K1-B, bounded predictive compression:**
  Under the recorded Markov and finite-entropy assumptions, the excess
  log-loss is `H(F | Z) - H(F | H) = I(H; F | Z)`. Constraining `I(H; Z)` is
  the predictive rate-distortion / past-future information bottleneck
  objective. Neural PRD estimation and recursive information-bottleneck
  dynamics predate K1. The K1 record derives no distinct transition or
  guarantee. See [Still (2014)](https://doi.org/10.3390/e16020968) and
  [Hahn and Futrell (2019)](https://doi.org/10.3390/e21070640).
- **K1-C, all-horizon predictive equivalence:**
  Histories are identified exactly when all finite-future conditional laws
  agree. This is the established predictive-state / causal-state quotient,
  not a new learned computation rule. See
  [Littman et al. (2001)](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html)
  and [Shalizi and Crutchfield (2001)](https://doi.org/10.1023/A:1010388907793).
- **K2, finite-state predictive-law packing:**
  The valid lower bound follows from the pigeonhole principle and the
  triangle inequality. It is a generic metric-packing constraint, not a
  sequence-learning algorithm. Finite-state universal prediction already
  studies performance versus state count; recent work gives more structured
  finite-bit prediction and recursive-generation bounds. These results are
  not all algebraically identical to K2, so the finding is scoped: no
  distinct KSKBL contribution is established, rather than a claim that every
  sequence-memory result is the same theorem. See
  [Meron and Feder (2004)](https://doi.org/10.1109/TIT.2004.830749),
  [Alvarez (2026)](https://arxiv.org/abs/2610.13881), and
  [Feng and Meng (2026)](https://arxiv.org/abs/2611.13760).

The local derivations, diagnostics, and tests have repository provenance, but
independent authorship of those artifacts does not establish algorithmic or
theorem-level novelty. K0 remains rejected. No K1 or K2 mechanism is approved
for the KSKBL core. Human review remains pending, and the audit is not a
global literature or patent search.

No candidate is currently approved as the KSKBL core. The K0 recurrence is
implemented under kskbl/candidates/ to test recurrence semantics, gradients,
and reproducibility. Its location does not make it an accepted architecture.

The expanded prior-art search has identified recursive sequence kernels,
kernel-derived recurrent machines, recurrent kernel networks, GP-LSTM,
kernel-based associative memory, temporal restricted kernel machines, and
parallel diagonal-to-dense RNNs. The shared-decay case of K0 also falls within
a linear recurrent-kernel memory update. Kernel Ridge Attention (arXiv
preprint posted 2026-11-18) adds recent prior art for covariance-guided
recurrent kernel regression. The additional 2025–2026 review records online
HiPPO Gaussian-process memory, orthogonal cache writes in Lattice, input-gated
LTI state-space operators in SelectLTI, and context-conditioned recurrent
kernels in MaRK. These findings do not make K0 equivalent to all of those
complete models; they materially narrow the space for future kernel-based
recurrent cores, superficial LTI gate variants, and claims based only on
removing key projections or compressing memory. Recent searches also found
Keyless Attention, Interdomain Attention, Contextual Priority Attention, and
MemSizer. See PRIOR_ART.md and DESIGN_SPACE.md for the mathematical relations
and access limits. The recurring failure patterns and required checks are
listed individually in PITFALLS.md.

The next research iteration formalized the KSKBL terminology and examined
predictive sufficiency under finite-horizon kernels, an information budget,
and all-horizon equivalence. These are established directions: HSE-PSR and
PSRNN work already use conditional future predictions or embeddings as state,
and predictive rate-distortion already formalizes memory-versus-prediction
trade-offs. The finite-horizon marginal state also lacks a closed update for
arbitrary processes. See FOUNDATIONS.md, candidates/K1/DERIVATION.md,
SIMILARITY_AUDIT.md, and PRIOR_ART.md. This is a scoped rejection, not evidence
that all possible KSKBL mechanisms have been exhausted.

The current mathematical finding is Substantially Equivalent at the core
filter level to established recurrence families, including a restricted
instance of a sequence-kernel-derived recurrent module published in 2017. K0
is rejected as a KSKBL research contribution. This does not show that its
complete network is identical to the full String Kernel NN, S4, S4D, DLR,
Mega, or Average Attention architectures.

## Audit coverage

Review formulas, state transitions, aggregation kernels, memory and forgetting
rules, computational graphs, parameterization, training parallelism, recurrent
inference, source code, documentation, figures, and experimental data. Compare
mathematical mechanisms, including special cases and parameter/state
transformations; do not rely on text similarity alone.

The current audit is preliminary. It covers the closest known families listed
in PRIOR_ART.md. It is not a complete search of all literature, patents,
software, or unpublished work.

The test module tests/test_prior_art_equivalence.py encodes two restricted
equation-level matches: K0 against the n = 1 identity-map String Kernel NN
recurrence and the tied-scalar-decay linear recurrent-kernel-memory subcase.
These tests are regression checks for the documented overlap. They do not
prove originality, and they do not implement or validate a new KSKBL core.

### Supplemental K1/K2 search: 2026-12-04

The follow-up primary-source search added two direct K1 comparisons. Brodu
and Crutchfield's kernel ε-machine work combines predictive-equivalence causal
states and RKHS inference. Wang and Dai's 2026 preprint formalizes fixed-target
predictive states, log-loss information loss, and the distinction between a
fixed-horizon state and a recursively closed full-future state. These works
strengthen the K1 rejection at the representation and problem-formulation
levels. Neither is claimed to be identical to a full KSKBL architecture.

The follow-up search did not find the exact K2 TV-packing statement in a
sequence-prediction paper. K2's proof is still a general packing argument
using state counting and the triangle inequality; an unlocated identical
statement does not make that generic lemma an original sequence mechanism.
Feng and Meng's 2026 preprint supplies close, but mathematically distinct,
prior art for state-limited recursive generation and accumulated predictive
quantization error.

The decisions remain unchanged: K1-A, K1-B, K1-C, and K2 are rejected as
originality claims. This targeted search is not exhaustive and does not
certify global originality.

### K2-specific novelty recheck: 2026-12-05

K2's decoder codebook is an epsilon-cover of the realized predictive-law set
under total variation. Every pairwise-more-than-2-epsilon packing requires
distinct codewords, giving the lower bound by the generic packing/covering
inequality. A targeted search still did not find the identical sequence-
specific statement. Finite-state prediction work already studies predictive
performance as a function of state count, although the checked regret bounds
are not algebraically identical to K2. The exact statement's novelty is
therefore not certified; its proof and lack of a process-specific theorem do
not establish substantial innovation. K2 remains rejected as a KSKBL
contribution and retained as a generic design constraint.
### K2 adjacent-field review: 2026-12-05

The follow-up found closer application-level precedent than the initial
finite-state-prediction search alone: approximate information states use
total-variation predictive constraints on compressed histories; HMM
compression minimizes finite observation-sequence TV under state partitions;
and probabilistic automata work studies bounded-error state minimization and
finite-horizon trace approximation. Rate-distortion and metric-entropy theory
provides the generic packing/covering framework. These are not all equivalent
to K2's exact proposition, but they show that its modeling ingredients and
application area are established. No exact matching statement was located.
K2's proof remains immediate from codebook covering and the triangle
inequality. The current decision is unchanged: **no substantial innovation
has been established**; retain K2 as a design constraint, not a core result.

### K2 predictive-compression formulation review: 2026-12-05

The targeted search now includes predictive rate-distortion, predictive state
representations, approximate predictive state representations, and
approximate information states. Marzen and Crutchfield's predictive
rate-distortion formulation compares the conditional future law given the
past with the law given a compressed representation, then minimizes
information rate under expected distortion. The inspected full text defines
the distortion generally and treats f-divergences; it does not explicitly
name L1 or total variation. On a finite alphabet, TV is an f-divergence, so
its inclusion follows by mathematical instantiation, not by an explicitly
reported example. Their reconstruction law is induced by the source and
representation; K2 permits an arbitrary decoder law per state. K2 also uses
a fixed-horizon, deterministic, worst-case finite-codebook guarantee rather
than expected rate-distortion. This is close overlap in predictive target,
not an identical optimization problem. K2's packing statement remains the
generic metric packing/covering consequence.

PSRs and approximate PSRs also establish prediction-based states and compact
approximate state updates. Approximate information-state work adds recursive
transition and reward conditions. These sources further weaken any claim
that K2's representation objective or application is new. This targeted
review does not establish global absence of an identical proposition.

**Decision: Rejected.** No substantial KSKBL contribution is supported. K2
remains a general capacity diagnostic; do not present it as an original
algorithm or novel predictive-compression objective. Human review remains
pending.

### K2 innovation assessment: 2026-12-05

For the realized predictive-law set S, the decoder outputs form an
epsilon-cover in total variation. A strict 2 epsilon-packing must use
distinct cover centers by the triangle inequality. K2's central proposition
is therefore a direct metric-entropy packing/covering corollary, specialized
to finite-horizon predictive laws. The targeted search did not find the exact
same sequence-specific wording, but this does not establish global novelty.

The point-mass minimax expression, fixed-bit count, and recursive collision
claim are elementary consequences of probability normalization, finite
cardinality, and an assumed deterministic state update. K2 provides no new
kernel, learned encoder, state transition, optimization rule, training
procedure, or sequence architecture. The predictive-law compression
problem itself is established prior art; predictive rate-distortion has a
different expected-risk and source-induced-decoder formulation, so it is
close precedent rather than an exact theorem match.

**Finding: no substantial mathematical or algorithmic innovation is
established.** K2 may be retained as a clearly cited design lemma or
diagnostic, not as an original KSKBL contribution. This is a scoped judgment,
not a claim that every wording or application has an exact prior match.
### K2 finite-horizon automata and state-budget audit: 2026-12-05

A further search checked exact finite-state generator identifiability and
state-budgeted approximate automata minimization. The 2026 epsilon-machine
preprint bounds the block horizon needed to identify two exact generators
from equality of their finite predictive summaries. Lacroce et al. (2024)
solve a structured one-letter weighted-automaton approximation problem under
a Hankel spectral norm and a state budget. These results are not the same as
K2: the first is exact identifiability, and the second uses a structured
realization and a different error metric. They nevertheless establish
additional prior art for finite-horizon predictive state and state-count vs
sequence-approximation questions. They do not make K2's elementary packing
lemma a substantial contribution.

### Volterra sequence-kernel direction screen: 2026-12-05

The Volterra reservoir kernel and its recursive Gram computation are
established prior art for positive-definite kernels over ordered sequence
histories and high-order interactions. Infinite-dimensional NG-RC further
establishes kernelization of polynomial lag features and an extension to
Volterra kernels. Neither paper is asserted to be equivalent to a complete
KSKBL neural architecture. No new KSKBL candidate was defined in this
screen, so no originality status is assigned. A finite-state implementation
or trainable parameterization would need an independently derived objective,
operator, and capability; those surface changes alone are insufficient.
Human review remains pending.


### Recurrent-state kernel direction screen: 2026-12-05

The temporal reservoir kernel of Tino (2020) and the learned recurrent GP
kernels of Al-Shedivat et al. (2017) establish strong prior art for
state-induced and learned recurrent sequence kernels. They do not prove
identity with a complete KSKBL architecture, but generic recurrent feature
kernels are not an open novelty claim. No new candidate was defined, so no
candidate status is assigned. Any later proposal needs a distinct objective,
operator, and falsifiable capability. Human review remains pending.

### Multiple-feedback finite-feature kernel-filter screen: 2026-12-05

Zhao et al. (2024) describe an online scalar time-series filter that
concatenates random Fourier features of the current regressor and multiple
delayed desired outputs, then applies a normalized LMS update. This establishes
direct prior art for that generic mechanism combination. The paper is not
asserted equivalent to a general offline-trained neural sequence architecture;
publisher-indexed excerpts were available, but the full article and its
experiments were not reviewed. No candidate was generated and no K0–K7
disposition changed. The screen does not support a global novelty or
non-novelty claim. See `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, and P39 in
`PITFALLS.md`. Human review remains pending.

### Multi-state recurrent kernel boundary: 2026-12-05

The publisher-indexed record for Zhao, Chen, and Li's MSRKGMC further
occupies multi-state recurrent kernel feedback, generalized maximum
correntropy training, and joint online adaptation of recurrent and kernel
weights. This is a prior-art boundary on the generic mechanism combination,
not a finding that the complete algorithm is equivalent to KSKBL: the article
is listed in a February 2027 issue, its explicit online-publication date was
not available, and its full equations were not inspected. No new candidate
was created. The conclusion remains that none of K0–K7 passed the core
originality gate and that no human originality certification has occurred.

### Adaptive kernel subspace boundary: 2026-12-05

Li and Príncipe's 2026 KAPS paper occupies online construction and updating
of a compact RKHS principal subspace, coefficient transport across incremental
eigenbasis changes, novelty-selected kernel dictionaries, and LMS/RLS
filtering. This blocks those components or their generic combination as
standalone KSKBL novelty claims. The paper addresses online kernel adaptive
filtering rather than an asserted identical neural sequence architecture;
its full equations were not inspected. No new candidate was created and no
K0–K7 status changed.

## Scope of any originality statement

The current audit does not establish global or complete originality. A finite,
targeted search cannot prove that no equivalent mechanism exists in all
published, unpublished, proprietary, or differently named work. K0–K12 are
rejected as KSKBL core candidates. No candidate currently has a Distinct Candidate status, and no KSKBL core
has passed the Phase 3 gate. In particular,
an implementation, a passing test, or a new name cannot close that gate.

The adaptive-forgetting screen added on 2026-12-05 rules out generic forgetting
adaptation, expert switching among transformed predictors, and online kernel
structure selection as standalone novelty claims. It creates no candidate and
does not alter prior candidate dispositions. Any future originality statement
must identify the reviewed search scope, closest prior art, mathematical
comparison, unresolved sources, and project-owner review status.

The 2026-12-05 kernel causal-state screen further records direct prior art for
RKHS embeddings of conditional future laws, predictive-equivalence causal
states, and their prediction/evolution. It creates no candidate and makes no
claim that every fixed-state neural sequence model is equivalent to a kernel
ε-machine. See KERNEL_CAUSAL_STATE_SCREEN.md and P58 in PITFALLS.md.

The same screen records RFF-PSR and RPSP as close prior art for finite
kernel-feature predictive states, recursive kernel conditioning, and
differentiable prediction-trained filters in controlled systems. This
narrows the search boundary but does not establish equivalence to every
generic sequence model or create a KSKBL candidate. See P59 in PITFALLS.md.

The equation-level NeurIPS 2019 screen records recurrent kernel machines as
direct prior art for keyless recurrent kernel sequence modeling and
next-word prediction. This occupies the broad intended mechanism category,
but it is not a proof of complete-model equivalence to every possible KSKBL
architecture. At the time of this screen, no K12 candidate had been opened;
K0–K11 dispositions were unchanged.
See KERNEL_CAUSAL_STATE_SCREEN.md, SIMILARITY_AUDIT.md, and P60 in
PITFALLS.md.

The ICLR 2026 Prefix-Scannable Models screen further rules out generic prefix
scans, binary-counter streaming, and fixed-tree non-associative aggregation
as standalone KSKBL novelty claims. It also records that non-associative tree
semantics need not equal a left-fold recurrence and use logarithmic online
state. The framework does not require a Mercer kernel or the project's
Keyless property, and no equivalence to any unspecified KSKBL model is
claimed. At that earlier PSM screen, no K12 candidate had been created and
K0–K11 dispositions were unchanged.
See `PREFIX_SCAN_SCREEN.md`, `SIMILARITY_AUDIT.md`, and P61 in
`PITFALLS.md`.

### K12: group-product state with a kernel readout, 2026-12-05

The finite-group recurrence \(g_t=g_{t-1}x_t\) is the cumulative-product
sequence computation analyzed by Marchetti et al. (ICML 2026), including
recurrent and associativity-based parallel composition. A positive-definite
kernel on the group state pulls back to a PSD kernel on histories, but this is
standard kernel composition and factors every history through its group
product. Distinct histories with the same product therefore receive identical
state features. No learning objective or task-specific capability beyond
known group composition was established. K12 is rejected before code; this is
not a claim of complete-model equivalence between the cited paper and every
kernel readout. See `candidates/K12/DERIVATION.md`, `PRIOR_ART.md`, and P64 in
`PITFALLS.md`.

## Research constraints that are not candidates

`PREDICTIVE_SUFFICIENCY_BOUNDARY.md` records the established conditional-risk
identity for a specified future block and its consequence for state
sufficiency. It is a design constraint derived from proper scoring rules,
not a new theorem or algorithm. Predictive-state representations, causal
states, and RKHS causal-state inference are prior art. No candidate number
or originality status is assigned by this note; K0–K12 remain Rejected as
KSKBL cores, and human review remains pending.

`PREQUENTIAL_KERNEL_SCORE_SCREEN.md` records established prior art for
signature-feature scoring on paths, kernel scores in prequential generative
forecasting, and signature-kernel scoring of future paths. The reviewed
models do not establish full equivalence to a fixed-size KSKBL recurrent
state. The screen creates no candidate and prevents those objective and
path-kernel components from being claimed as original by themselves.

The score-independent exact predictive equivalence consequence and the
path-score operation count are recorded in
`PREDICTIVE_SUFFICIENCY_BOUNDARY.md` and
`PREQUENTIAL_KERNEL_SCORE_SCREEN.md`. These are established theory and
source-specific complexity accounting, respectively; neither opens a
candidate or changes K0–K12 dispositions.

The additional HSE-PSR and NPRD source review strengthens the rejection of
generic predictive-state and predictive-compression novelty claims. HSE-PSR
is direct prior art for an RKHS predictive state with recursive kernel
Bayes conditioning; NPRD directly instantiates the predictive
rate-distortion objective already identified for K1-B. These findings do
not establish equivalence to a complete KSKBL architecture. K0–K12 remain
Rejected as core candidates; no new candidate was opened and human review
remains pending. See `PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md`.

### K13: truncated path-signature state, 2026-12-05

K13 was derived from order sensitivity, fixed-order finite state, causal
streaming, positive definiteness, and exact chunk composition. Its recurrence
is the standard truncated tensor signature update, its kernel is the explicit
signature-feature inner product, and its chunk law is Chen concatenation.
Király–Oberhauser (2019) cover sequence kernels built from ordered tensor
features; Tóth et al. (2025) provide close recurrent signature-feature
learning prior art. K13 only raises K3's signature truncation order and does
not define a distinct core operator or learning contribution. It is rejected
before implementation. This is a scoped overlap judgment, not full-model
equivalence to any one paper and not a global originality certification.
K0–K13 are rejected as KSKBL cores; human review remains pending.

Spectral Mean Flows (Kim et al., NeurIPS 2025) is strong adjacent prior art
for product-kernel embeddings of complete sequences, HMM transition-operator
spectral factorization, tensor-network contraction, and MMD-flow generation.
Its sequence-level vector field does not define a causal prefix state or
next-observation update, so this is not complete-model equivalence to an
unspecified KSKBL candidate. Do not claim novelty from those global sequence
components. See SPECTRAL_MEAN_FLOW_SCREEN.md.

Li and Liao (JCST 2025) provide direct prior art for memory-bounded online
kernel selection with data-dependent regret, using stored supervised-example
buffers and expert aggregation. This is not a causal sequence-state
equivalence, but adopting its buffer or selection framework is not a KSKBL
originality claim. A sequence-context adaptation would require a separate
Keyless and storage audit. No candidate was opened. See
`ONLINE_KERNEL_SELECTION_MEMORY_SCREEN.md`.

Cirone et al. (NeurIPS 2024) provide strong component prior art for causal
input-controlled linear state updates, signature-mediated interactions over
gated paths, and random recurrent features trained with a linear readout.
For fixed state parameters, the state feature induces a finite-rank PSD kernel;
this feature-map interpretation is a standard pullback, not a new kernel
operator. The paper's dense/diagonal expressivity results apply only under
their stated path-domain and gate assumptions. No complete-model equivalence
to a KSKBL candidate is asserted; no candidate was opened. See
`SELECTIVE_SSM_ROUGH_PATH_SCREEN.md`.

Inui et al. (JSAI 2026) provide direct prior art for kernel mean embeddings of
recurrent hidden-state trajectories, Gaussian random Fourier occupation
features, and linear sequence-classification readouts. The method addresses
phase-shift robustness for oscillatory RNNs. Its occupation readout discards
the order of hidden states as a multiset statistic; the upstream recurrent
dynamics may still encode input order. This is a readout-level relation, not
complete-model equivalence to a causal KSKBL operator. No candidate or
originality claim was created. See
`KERNEL_OCCUPATION_READOUT_SCREEN.md`.

Yun, Krim, and Bao's kVNN (2026) directly occupies order-wise learned-center
polynomial-kernel atoms for compact Volterra filtering. Its centers are
parameters rather than token-addressed keys, but this does not make the
operator original for KSKBL. A state-domain substitution alone is not a
substantive novelty distinction. The paper's complete architecture is a
convolutional image/video construction, not a causal sequence-state model;
this is component overlap, not complete-model equivalence. No KSKBL candidate
was opened. See `KVNN_PRIOR_ART_SCREEN.md`.

The exponentially weighted signature (Bloch et al., 2026) is direct
mechanism-family prior art for learnable, causal, memory-weighted ordered
path features with a finite-truncation PSD feature kernel and associative
scan. The Volterra signature (Hager et al., 2026) is direct prior art for
kernel-weighted iterated path interactions, a path-kernel integral equation,
and finite-mode tensor-state dynamics. They are not claimed equivalent to an
unspecified complete KSKBL learner, but their overlap is close to the stated
keyless sequence-kernel core. Changing generator parameterization, clock,
truncation level, or terminal-versus-local kernel weighting is not by itself
a substantive originality argument. See `EWS_PRIOR_ART_SCREEN.md` and
`VOLTERRA_SIGNATURE_PRIOR_ART_SCREEN.md`.

The KSS family is additional direct family-level prior art for a causal,
keyless model with finite latent state, Mercer observation features, and a
kernel used to compare modeled sequences. The 2014/2017 human-interaction
systems are not asserted to be complete-model equivalents to an unspecified
KSKBL model. No K14 was opened. See
`KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md`.

Zhou et al.'s discrete history operators add direct prior art for exact
finite-state realization of linear history analyses and minimum linear
state augmentation. Their result is not a Mercer-kernel learning algorithm.
The Meixner order-one recurrence is a rescaled K0 smoother. No candidate was
opened; see `DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md`.

Bellaouar et al. (2017, 2021) report a weighted-automaton framework for
subsequence sequence kernels. This is prior art for sequence-kernel
evaluation, but the publisher abstracts alone do not establish a causal
fixed-width learner or a formula-level PSD comparison. No KSKBL candidate was
opened; see `WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md`.

## Finite-rank prefix-feature closure constraint

The exact affine-closure condition for finite-dimensional PSD prefix features
is recorded in `KERNEL_FEATURE_CLOSURE_CONSTRAINT.md`. It is an elementary
well-definedness criterion for linear append operators, not a KSKBL candidate
or originality claim. On finite alphabets it gives a weighted-automaton
linear representation; Sp2Learn and the existing K5 audit cover the adjacent
Hankel/automata realization family. The count-feature counterexample also
shows why exact closure does not establish order-sensitive task value. K0–K13
remain rejected and human originality review remains pending.

Ralaivola and d'Alché-Buc's Kernel Dynamical Modeling already uses a Mercer
feature space as the hidden state for nonlinear time-series prediction, fits
affine dynamics there, and decodes predictions with a learned preimage
regressor. This blocks broad novelty claims for kernel-induced causal state
dynamics under the project's Keyless definition. Their model is not asserted
equivalent to a general KSKBL architecture because its domain, finite-sample
state basis, and readout differ. See
`KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md`.

Guo and Feng's HiPPO Functional Memory (2026) is direct mechanism-level
prior art for the standalone kernel-smoothed, finite-rank, coordinate-
readable history operator, which is compatible with the project's
operational Keyless condition. Its complete encoder also uses query-key
self-attention, and the inspected method does not specify append-state
recurrence under its support-dependent time normalization. No K15 was
opened; this is not a complete-model equivalence result or an originality
gap. See
`HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`.

OHSVGP (Chen et al., NeurIPS 2025) already supplies a recurrent HiPPO
interdomain GP construction: it evolves kernel cross-covariances and
inducing covariance online. In its time-series setting, the source equations
meet the project's broad operational Keyless, Sequence, Kernel-Based, and
Learning predicates by equation-level inference. It is direct prior art for
the broad category, not a complete-equivalence result for an unspecified
neural KSKBL architecture. The difference in model class and objective
limits the scope of equivalence but does not erase mechanism overlap. The
paper's GP kernel is over process/time inputs; explicit causal HiPPO
functionals and their kernel covariances drive online posterior updates and
prediction. It does not define a pairwise kernel over observed complete
histories or an arbitrary observed-prefix lift. This is a scope distinction,
not a reason to exclude it from broad prior art. The paper's Appendix E
posterior-transport equations appear to omit inverse
factors required by its main-text Gaussian definition; this uncertainty
limits claims about the literal pseudocode, not the existence of the stated
online GP mechanism. No KSKBL candidate is admitted from this comparison;
see the equation-level audit and P109–P112.

## Kernel Ridge Attention screen: 2026-12-05

The equation-level screen of Chen, Wang, and Xu's KRA preprint records direct
prior art for finite learned kernel features, recursive kernel ridge
regression, covariance-guided writes, content-dependent OU forgetting, the
product content-time kernel, and recurrent/dual regression equivalence. KRA's
fixed-size primal state does not store a token-key table, but the exact dual
equation is query-to-historical-key kernel regression over past values. Under
the repository's function-level operational Keyless rule, it fails the
query-addressing condition without requiring the implementation to
materialize the dual Gram at inference.

The paper cites Särkkä and García-Fernández's established associative
Bayesian filtering framework for Riccati block-map composition. This blocks
generic novelty claims for scanability or associative filtering alone; it
does not establish full equivalence between their smoother and KRA's update.
KRA is prior art, not a KSKBL candidate. No K15 was opened, no K0–K14
disposition changed, and no originality or performance claim is made for
KSKBL. See `KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`.

## K15 circular predictive moments: 2026-12-05

**Rejected.** K15's observation update is Bayesian circular filtering in
Fourier coordinates; Pfaff, Kurz, and Hanebeck (2015) provide direct prior
art for finite Fourier circular filtering. Their square-root-density method
is not asserted identical to K15. The proposed positive kernel weights are
invertible coordinate scalings, and unrestricted posterior moments fail
finite truncation closure. No distinct kernel-dependent core or task-level
advantage is established. See `candidates/K15/DERIVATION.md`.

## Finite-feature Bayesian closure constraint: 2026-12-05

The proof in `FINITE_FEATURE_BAYES_CLOSURE.md` is recorded as a Phase 2 design
constraint only. It applies to exact linear updates of unnormalized moments
for every prior under a fixed positive continuous likelihood with infinite
image on a compact metrizable domain. It relies on multiplication-operator
invariance and linear independence of likelihood powers; these are standard
mathematical arguments, and no theorem novelty is claimed. A finite-image
likelihood admits an exact partition-mass boundary update. A second proof
extends the obstruction to arbitrary deterministic updates of normalized
finite moment vectors, but not to general nonlinear state encoders. The
finite-dimensional-filter literature is close prior-art context. Sawitzki
(1981) gives an earlier discrete-time exponential-family characterization,
Ferrante and Runggaldier (1990) give related necessary conditions, and
Runggaldier and Spizzichino (2001) construct selected finite-dimensional
filter-conjugate families. The first two full texts were unavailable; the
2001 text was inspected through a non-publisher mirror. Theorem-level
equivalence remains unresolved. Neither proof covers nonlinear sufficient
statistics on restricted reachable families, general latent transitions, or
approximate filters. K0–K15 remain rejected and no new candidate was opened.
The source scopes and limitations are recorded in `PRIOR_ART.md` and the
dedicated note.

Barndorff-Nielsen and Pedersen (1968) were added as adjacent IID sufficient-
statistic theory. Their fixed-sample dimension-reduction theorem has
different objects and quantifiers from the all-priors Bayesian moment-update
constraint. Its scanned publisher PDF was not machine-readable in this
environment; the theorem scope was checked against an OCR-indexed
reproduction and publisher metadata. It is not treated as an equivalent
result or as support for an originality claim.

## Orthogonal-polynomial and moment-filter screen: 2026-12-05

This literature screen did not open a KSKBL candidate and changed no
candidate disposition. It found direct prior art for recursive finite-moment
filtering, moment-derived quadrature and Bayes reweighting, recursive
polynomial-chaos coefficient filtering, and orthogonal-polynomial likelihood
expansions. The screen therefore treats the generic polynomial/moment route
as potentially overlapping at the component level. It does not establish
equivalence to a future KSKBL model or rule out the entire research area. Any
future proposal must specify an operative kernel-dependent causal update and
compare that update mathematically with the reviewed filters and existing
kernel sequence models. Automated review is not human certification; human
review remains pending. See `MOMENT_FILTER_PRIOR_ART_SCREEN.md`.

## Canonical predictive-state and pullback-kernel screen: 2026-12-05

Grigoryeva and Ortega (2021) provide direct prior art for continuation-based
canonical states of input-forgetting causal filters, quotient reduction of
reachable recurrent states, and positive-semidefinite kernels induced by a
pre-existing recurrent state functional for empirical-risk readout fitting.
This narrows any claim based on minimal predictive-state quotients or
state-induced kernels. It does not establish equivalence to an unspecified
KSKBL candidate, and the general canonical state need not be finite or cheap
to compute. No candidate disposition changed; human review remains pending.
See `CANONICAL_RECURRENT_REALIZATION_SCREEN.md`.

## Stable kernel sequence prediction: 2026-12-05

Kernel-based finite-lag prediction with recurrent shift-register simulation
and explicit BIBS, ISS, and incremental-stability constraints is established
prior art (Scandella, Bin, and Parisini, 2025 preprint; IEEE TAC online 2026).
Kernel learning of causal input-output operators with nonexpansiveness and
incremental dissipativity guarantees is also established (van Waarde and
Sepulchre, 2023). Therefore, neither “kernelized sequence predictor” nor
“kernel model plus stability constraint” is a distinct contribution by
itself. No complete KSKBL candidate exists for a full-model comparison, so
these findings are mechanism-family overlap, not an equivalence verdict on a
candidate. Human review remains pending. See
STABLE_KERNEL_SEQUENCE_SCREEN.md.

## Direct kernel-history learning prior art: 2026-12-05

Huo, Chaffey, and Sepulchre's kernel model learns the causal memory
functional from the entire past input in a fading-memory Hilbert space. It
uses a positive-definite history kernel, an RKHS representer readout over
training histories, and Lipschitz regularization to impose incremental
small gain. This is direct prior art for kernel-based sequence-history
learning and means that the broad KSKBL mechanism cannot be claimed from
kernelizing a causal history readout alone. The paper does not establish a
fixed-size recurrent state with support-independent streaming cost; this is
a resource difference, not by itself an originality proof. Boyd and Chua
(1985) already establish finite-window polynomial approximations for
discrete-time fading-memory operators, and Bainier et al. (2026) connect
state-space fading memory to delta-ISS under scoped assumptions. No KSKBL
candidate was specified for a full-model comparison, and human originality
review remains pending. See STABLE_KERNEL_SEQUENCE_SCREEN.md.

## Recursive temporal kernels: 2026-12-05

Wang (2026) derives an input-conditioned positive-definite sequence-kernel
recurrence from a fixed quantum-reservoir model in a large-dimension limit.
The scalar update \(\kappa_t=b(u_t,v_t)+a(u_t,v_t)\kappa_{t-1}\) and its
\(O(L)\)-per-pair evaluation are established prior art. The supplement also
defines an exact fixed-size finite-reservoir state update with a learned
linear readout, as well as primal feature solvers. This is direct prior art
for fixed-state, support-independent kernelized sequence prediction. In the
generic reported local-rank case, the explicit recursive-kernel feature
width is \(3^L-1\), while the physical finite-reservoir state has at most
\(D^2-1\) real coordinates. The source does not establish equivalence to an
unspecified trainable classical KSKBL architecture, but a future candidate
must distinguish itself from both the scalar kernel recurrence and the
finite-reservoir state/readout mechanism. Earlier records that said the
paper lacked any support-independent predictor were too broad and have been
corrected. Under the repository's current necessary-property table, the
finite QRC model also satisfies the broad Keyless, Sequence, Kernel-Based,
and Learning description: its inference-time kernel is the state Gram and
its recurrence performs no token-addressed query-key read. The broad project
descriptor therefore cannot itself be treated as an unoccupied novelty
claim. No candidate was registered, and no equivalence to an unspecified
classical KSKBL core is asserted. Human originality review remains pending.
See STABLE_KERNEL_SEQUENCE_SCREEN.md.

## Multiscale kernel filters and recursive RKHS recursions: 2026-12-05

Camps-Valls et al. (2009) combine a causal multi-tap gamma-filter state with
a kernel-SVM readout and define sum, product, and cross-scale composite
kernels. Tuia et al. (2011) give an RKHS-valued gamma-filter recurrence and
recursive per-tap Gram kernels. Van Vaerenbergh et al. (2017) give a
corrected form of that Gram recurrence and adaptively combine the per-tap
kernels in batch and online learning. These are direct, equation-level
prior art for multiscale causal filtering, RKHS recursion, recursive
sequence Gram computation, and adaptive temporal-scale kernel weighting.
Those mechanism families cannot be claimed as KSKBL innovations on their
own. The 2014 journal follow-up's precise differences from its 2011
conference precursor remain unreviewed. Its abstract's claim of dot-product
recursion without a training dataset raises a possible fixed-memory overlap,
but the available abstract does not specify the learned state or readout.
None of these works establishes complete-model equivalence to an unspecified
KSKBL neural core. The RKHS representer readout evaluates queries against
stored examples and does not automatically satisfy the repository's
operational Keyless rule.
No candidate was registered, and no originality certification is made. See
`KERNEL_GAMMA_FILTER_SCREEN.md`.

## Finite-rank prefix-state realization boundary: 2026-12-05

The exact affine-state/linear-readout family has finite Hankel rank for any
token set: finite-dimensional prefix residuals are invariant under each
token's append operator, and an affine state adds at most one coordinate.
The classical weighted-automaton theorem gives the finite-alphabet minimal
dimension; a direct residual-space argument supplies the arbitrary-token
algebraic extension. LPV realization theory separately covers affine static
dependence on continuous scheduling variables under its system assumptions.
Consequently, finite-rank append closure, continuous token indexing, or a
post-hoc state Gram kernel alone cannot support a distinct-mechanism claim.
Kernel-dependent inference and learning need their own substantive
derivation and prior-art comparison. This finding does not change K0–K15:
all remain rejected as KSKBL cores, and no new candidate was opened. This is
not human originality certification.
See FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md.

## Kernel-assisted LPV identification boundary: 2026-12-05

Verdult and Verhaegen (2005) already use sample Gram matrices and
regularized least squares to identify affine-scheduled LPV and bilinear
state-space models. Their kernel computation reduces the cost of identifying
the model from expanded data matrices; the resulting inference computation
uses the identified LPV recurrence. Therefore, kernelized LPV/bilinear
identification or affine input-conditioned state matrices alone are not
KSKBL originality claims. This does not establish complete-model equivalence
to a kernel whose role is part of inference and learning. No new candidate
was opened; no originality certification is made. See
KERNEL_LPV_SUBSPACE_PRIOR_ART_SCREEN.md.

## Online RKHS state-transition prior art — 2026-12-05

Tobar et al. (2015) already use a positive-definite Gaussian kernel expansion
to parameterize a latent causal state transition and update its mixing-weight
posterior and support dictionary online. This is direct mechanism-family
prior art. It does not prove full-model equivalence to a KSKBL neural layer:
the objective is probabilistic latent-state identification and filtering,
and the support dictionary may grow. A KSKBL proposal may not claim the broad
kernelized transition or online kernel dictionary as its own novelty. No new
candidate was opened, no originality certification is made, and human review
remains required. See
`KERNEL_TRANSITION_STATE_SPACE_PRIOR_ART_SCREEN.md`.

### Recurrent kernel adaptive filter equation check: 2026-12-05

An institutional full text for Wang et al. (2018) confirms the LRKOL-MCC
mechanism at the equation level: sample-indexed Gram support, one-step output
feedback, MCC-weighted coefficient updates, and coefficient vectors that
grow with the sample count. This is additional prior art against generic
recurrent kernel-feedback claims. It is an MCC extension, not an exact
replacement for the inaccessible 2014 LRKOL paper, and does not establish
complete-model equivalence to an unspecified KSKBL layer. No candidate was
opened and no originality conclusion for a nonexistent core is made. See
`PRIOR_ART.md`, P34, and `DESIGN_SPACE.md`.

### K2 log-loss corollary: 2026-12-05

Added a fixed-horizon, finite-alphabet corollary converting a per-history
worst-case log-loss excess bound to a predictive-law packing bound using
Pinsker's inequality. This is a direct combination of the KL identity for
log-loss excess, Pinsker, and the existing triangle-inequality packing proof.
It is not a new theorem, algorithm, or originality contribution. The K2
rejection remains unchanged; average-history risk and recursive generation
are outside the corollary. See `candidates/K2/RESOURCE_BOUND.md` and P139.

## Zhu (2013): kernel recurrent system and KRTRL

The 2013 University of Florida dissertation develops a product-RKHS
state-transition model and an online Kernel Real-Time Recurrent Learning rule.
Its transition has a representer expansion over past state-input pairs; current
state-input features are compared with those supports by a product of
positive-definite kernels. This is direct mechanism-family prior art for
kernelized recurrent transitions and online recurrent learning. The support and
sensitivity dimensions grow with sample count, despite a fixed-width numeric
state. Under the repository's strict Keyless criterion, the query-to-support
read is not a clear pass. This screen does not establish full-model equivalence
to a KSKBL candidate because none has passed Phase 3. The source's reported
stability and experiments were not independently verified. No originality status
for a nonexistent candidate is assigned. See
research/KERNEL_RTRL_PRIOR_ART_SCREEN.md, PRIOR_ART.md, and P140.

## KeRNL (2019): temporal eligibility learning

KeRNL is prior art for approximating recurrent gradients with a learned
sensitivity factor and an exponential eligibility trace. Its temporal “kernel”
is part of the training rule, not a pairwise Mercer kernel over histories or a
kernel-dependent forward sequence operator. Marschall et al. (2020) provide an
equation-level interpretation as an implicit RTRL approximation and report O(n²)
memory and computation for fixed hidden width n. This screen constrains claims
about eligibility filtering and online credit assignment, but does not establish
complete-model equivalence to KSKBL. See KERNL_PRIOR_ART_SCREEN.md,
PRIOR_ART.md, and P141.

## Lattice orthogonal state recurrence — 2026-12-05

No KSKBL candidate was opened. Lattice (Karami, Pascanu, and Mirrokni,
arXiv:2504.05646v2) is direct prior art for normalized per-slot orthogonal
residual updates derived from an online reconstruction objective, as well as
fixed-slot sequence-memory compression. Its complete mechanism retains a
learned key code and query/retrieval read and does not define a positive-
definite sequence kernel that is load-bearing at inference. This is not
complete-model equivalence to KSKBL. It does mean that per-slot orthogonal
state updates, by themselves, cannot be claimed as a KSKBL novelty. No global
novelty conclusion is made; human review remains pending. See P142 and
`ORTHOGONAL_STATE_RECURRENCE_PRIOR_ART_SCREEN.md`.

## Dynamical Kernel Attention — 2026-12-05

No KSKBL candidate was opened. DKA (Peter Racioppo, arXiv:2610.24026v2) is
direct prior art for deriving robust content/position attention from a
stationary latent SDE, bounded per-head evidence, null-slot abstention, and
parameter-derived cache-eviction bounds. Its explicit Q/K/V projections and
query-to-token-key read fail the repository's strict Keyless criterion, and
its displayed score is not established as a symmetric PSD kernel on sequence
histories. This is not complete-model equivalence to KSKBL. Any future claim
in these component areas needs a scoped distinction; no global novelty
conclusion is made, and human review remains pending. See P143 and
`DYNAMICAL_KERNEL_ATTENTION_PRIOR_ART_SCREEN.md`.

## Algebraically periodic RNN cells — 2026-12-05

No KSKBL candidate was opened. Yotov's AP-D/AP-Q families are direct prior
art for exact finite-order recurrent matrices under trainable similarity and
orthogonal-conjugacy parameterizations. The source uses “kernel” for the
recurrent matrix operator W, not for a PSD Mercer function on sequence histories.
Its fixed-state recurrence is operationally Keyless, but it does not meet
the project's separate Kernel-Based gate. This is a scoped component-level
comparison, not full-model equivalence or a global novelty conclusion. Any
future finite-order transport or orthogonal-conjugacy claim needs an explicit
distinction. Human review remains pending. See P144 and
`ALGEBRAICALLY_PERIODIC_RNN_PRIOR_ART_SCREEN.md`.

## Constant-memory linear attention — 2026-12-05

No KSKBL candidate was opened. Liu et al.'s feature-map state is fixed in
sequence length, but its read expands to query-key weighted retrieval over
past values and therefore fails the repository's strict Keyless criterion.
The state algebra, learnable feature map, and decayed/gated variant are within
the established linear-attention family already audited for K10. The
paper-specific LayerNorm-after-softplus description also does not support its
claim that all final feature coordinates are positive; P145 gives a scoped
counterexample. This does not assess the complete paper as equivalent to
KSKBL and is not a global novelty conclusion. Human review remains pending.
See `CONSTANT_MEMORY_LINEAR_ATTENTION_SCREEN.md` and P145.

## Hit-and-run random-feature dynamical maps — 2026-12-05

No KSKBL candidate was opened. Mandal and Gottwald's 2025 work is prior art
for data-informed tanh random features, ridge-trained one-step dynamical
maps, tendency skips, separately fitted depth, and spatial localization.
Its repeatedly applied forecast map uses a complete Markov state and does
not supply a learned history-state update for arbitrary input sequences. It
is close prior art for the restricted Markov-state prediction task; this
record does not decide whether that narrow task alone meets all KSKBL
admission conditions. This is not a global novelty conclusion. The source's
results were not reproduced; human review remains pending. See
`HIT_AND_RUN_RANDOM_FEATURE_MAP_PRIOR_ART_SCREEN.md` and P146.

## Recurrent-network NTK training limits — 2026-12-05

No KSKBL candidate was opened. Lam, Sirignano, and Spiliopoulos derive an
NTK bilinear form in an infinite-width training-limit ODE for an RNN trained
on ergodic sequences. The inference-time state update remains a learned RNN
recurrence. This is relevant component prior art for training-kernel theory,
not equation-level equivalence to a KSKBL inference operator. The kernel is
not dismissed: its domain and role are explicitly distinguished from a
sequence-history kernel that determines inference. The screen does not
establish global novelty; assumptions and experiments were not independently
reproduced, and human review remains pending. See
`RNN_NTK_ERGODIC_DATA_PRIOR_ART_SCREEN.md` and P147.

## Tensor-power recurrent transition overlap — 2026-12-05

Qiu et al. (AISTATS 2021) provide component prior art for fixed-width
high-order polynomial recurrence and memory/stability analysis. K3's
pair-state and K13's order-two-signature state updates are restricted
degree-two tensor-power recurrences after constant augmentation, and the
same linear readout is function-class contained in the broader recurrence
family. This does not identify the papers' training algorithms or kernel
interpretations. It does not alter either candidate's existing Rejected
status. The literature search remains
non-exhaustive and human review remains pending. See
`TENSOR_POWER_RNN_PRIOR_ART_SCREEN.md` and P148.

## Fixed-state recall-capacity audit — 2026-12-05

Zhou's arXiv:2605.05066v1 is recorded only as withdrawn prior art for
resource-limited associative recall. The official v2 withdrawal note states
that the v1 main proof omitted the query key in a data-processing step and
used an insufficient positivity condition. A conditional-Fano derivation
supports a finite-state bound for the stated independent-value task, but this
is standard information theory and supplies no KSKBL mechanism or originality
claim. No candidate was opened or admitted. The source's experiments and
architecture taxonomy were not reproduced; human review remains pending. See
`LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md` and P149.

## K16 review — kernel-smoothed renewal-age hazard

K16 is rejected before implementation. The derivation is standard discrete
renewal survival analysis: an elapsed-age state determines the next-event
hazard under iid interarrival times. The proposed age-kernel estimate is a
kernel-weighted conditional event rate, overlapping published kernel
renewal-hazard estimation and the kernel-weighted risk-set hazard estimator
in Chen (2024), Eq. (2.2). The kernel is operative in the prediction
readout, but this is estimator-level/component overlap, not equivalence of
complete architectures or a distinct causal transition. Direct support-based
prediction grows with the number of distinct ages. Human review remains
pending. No originality certification or global novelty conclusion is made.
See `candidates/K16/DERIVATION.md`.

The follow-up screen adds recursive kernel hazard estimation and one-pass
conditional-hazard inference as prior art. It does not equate their
sample-stream estimators with a token-level causal sequence architecture.
Their memory may depend on a growing set of scalar averages, so “one-pass” is
not evidence of a fixed-size recurrent state. No candidate or originality
status changed. See `K16_STREAMING_HAZARD_PRIOR_ART_SCREEN.md`.

## K16 Gaussian age-kernel rank boundary — 2026-12-05

For `k(a,b)=exp(-gamma(a-b)^2)`, gamma > 0, the Gaussian age kernel is
strictly positive definite on every finite set of distinct ages. Thus its
feature-space rank is unbounded when the age domain is all nonnegative
integers; no exact finite-dimensional dot-product feature map represents
this kernel on that domain. If ages are capped at `A_max`, the Gram
matrix has rank `A_max + 1`, and a per-age table of event and exposure
counts gives an exact streaming implementation with 2(A_max+1) scalar
counters. After n observations, this is O(A_max log(n+1)) counter bits and
O(A_max) prediction operations under fixed-cost arithmetic. That table is a
standard sufficient-statistic reorganization and is not a distinct KSKBL
mechanism. The rank result says nothing by itself about whether arbitrary
nonlinear finite-state systems can
reproduce the estimator's predictions. It does not change K16's Rejected
status, which is based on kernel hazard-estimation prior art. This scoped
result is not an originality claim or global novelty finding. See
`K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md` and the Micchelli (1986) primary
source recorded there.

## Associative kernel-state composition boundary — 2026-12-05

No K17 candidate was opened and no originality disposition changed. RKM,
EWS, Volterra signatures, and RFSF occupy closely related recurrent-kernel,
path-kernel, and fixed-state sequence-feature mechanisms, with different
formal objectives and state constructions. A degree-growth proof for one
scalar RKM recurrence is a representation-specific constraint, not an
original KSKBL theorem or a general impossibility result. No Distinct
Candidate status is claimed; global originality remains unassessed and human
review remains pending. See `ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md` and P157.

## Nonlinear parallel-training routes — 2026-12-05

DEER, ParaRNN, and GTF-DEER occupy parallel training/evaluation of nonlinear
recurrent models through iterative whole-sequence solves; Parallel Recursive
LSTM occupies tree-defined nonlinear composition. None of the inspected
sources specifies a Mercer sequence kernel as the inference-time mechanism.
They are not full-model equivalents to an unspecified KSKBL architecture,
but parallelization alone cannot distinguish a candidate. No originality
disposition changed; human review remains pending. See
`NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md` and P158.

## Recurrent signature-RKHS representation — 2026-12-05

Fermanian et al. (NeurIPS 2021) establish a conditional RKHS/signature
representation of RNN outputs with a finite-discretization error bound.
This blocks treating the generic recurrence-to-sequence-kernel connection as
a new KSKBL contribution. It is not a bounded-memory kernel-state algorithm
and is not a complete-model equivalent to a hypothetical KSKBL architecture.
No candidate status changed; human review remains pending. See
`RNN_SIGNATURE_RKHS_PRIOR_ART_SCREEN.md`.

## Kernel-operationality admission constraint — 2026-12-05

The post hoc kernel `k_f(u, v) = f(u) f(v)` is PSD for every scalar sequence
predictor, and a recurrent state induces a PSD inner-product kernel. This
standard feature-map fact makes kernel existence alone non-discriminating.
The focused note clarifies the existing `FOUNDATIONS.md` requirement that a
candidate's defined kernel enter its causal update or inference read before
the output is computed. The criterion is necessary, not sufficient, for
originality. No candidate status changed. See
`KERNEL_OPERATIONALITY_GATE.md` and P160.

## Feature-coordinate conjugacy boundary — 2026-12-05

An injective feature map applied to a recurrent system's reachable state
induces a conjugated transition and readout with exactly the same outputs.
The corresponding state Gram kernel is PSD, but the coordinate change alone
does not define a new sequence function. A non-injective map is an exact
quotient only when readout and successor-feature values agree on each fiber.
This is a standard representation argument and screening rule, not an
original KSKBL theorem or candidate. K0–K16 remain Rejected; no originality
disposition changed. See `STATE_FEATURE_CONJUGACY_BOUNDARY.md` and P162.

## Sparse online Koopman operator learning — 2026-12-05

Hou et al. provide direct prior art for an operative RKHS transition
operator learned online from Markov trajectory pairs, with a sparse
sample-centered operator representation. This closes off generic claims to
online kernel operator regression or error-threshold dictionary pruning as
new mechanisms. Their work is not an exact full-model equivalent to a
specified KSKBL candidate: it assumes a physical Markov state and its
adaptive support has no hard fixed-size cap. No KSKBL candidate status
changed; no originality conclusion is made. Human review remains pending.
See `KOOPMAN_SPARSE_ONLINE_PRIOR_ART_SCREEN.md` and P163.

## History-space shift-append — 2026-12-05

HS-FNO is prior art for finite-window state evolution by exact transport of
known history slices plus prediction of a new slice. Its published
specification does not define a Mercer sequence kernel or a fixed-size
arbitrary-prefix state, so it is not a complete-model equivalent to a
KSKBL candidate. Generic novelty claims to explicit shift-append history
updates are narrowed. No candidate was opened and no originality disposition
changed. Human review remains pending. See
`HISTORY_SPACE_SHIFT_APPEND_PRIOR_ART_SCREEN.md` and P164.

## Replay-free recurrent state migration — 2026-12-05

Qureshi's v2 preprint gives a scoped information characterization for local
order-k approximation of an affine recurrent model after its transition is
replaced. It is adjacent to state-capacity questions but does not define a
KSKBL sequence-learning mechanism, Mercer sequence kernel, or fixed-model
prediction bound. The continuous and finite-query assumptions are not
interchangeable. No candidate was opened and no originality disposition
changed. See `REPLAY_FREE_STATE_MIGRATION_PRIOR_ART_SCREEN.md` and P165.

## Fixed-matrix associative recall — 2026-12-05

Larson's reported recall result is adjacent prior art for query-addressed
fixed-state associative memory. Its DeltaNet write/read equations use keys,
values, and a query, and the paper does not define an operative Mercer
sequence kernel. The experiment is limited to a synthetic restricted-choice
task; its recurrent-state memory figure excludes other inference memory.
This source constrains broad fixed-state recall claims but is not a KSKBL
candidate or complete-model equivalent. No candidate was opened and no
originality disposition changed. Human review remains pending. See
FIXED_MATRIX_ASSOCIATIVE_RECALL_PRIOR_ART_SCREEN.md and P166.

## Weighted-automata source access update — 2026-12-05

An author thesis from 2018 was located as additional lineage evidence for
weighted-automata sequence kernels and the GASWA construction. Its indexed
contents indicate the same string-pair kernel framework described in the
2017 conference and 2021 journal abstracts. The direct thesis file was not
accessible in the available reader, and a public copy has corrupted text
extraction. No exact-equation or proof-level comparison is added from those
excerpts. This strengthens the prior-art source trail without changing any
KSKBL candidate status or establishing full-model equivalence. Human review
remains pending. See WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md and P167.

## Process-composition semantics boundary — 2026-12-05

The Proc-to-Spec article's comparison of recurrent updates with endpoint-only
process maps was reviewed as adjacent theory. The standard composition of
per-observation transition maps shows that recurrent sequence models are
functorial over observation words; endpoint path independence is a separate
modeling constraint imposed by that category. This is a scoped audit of the
source's comparison, not a KSKBL algorithm contribution or an originality
finding. No candidate status changed. See
FUNCTORIAL_PROCESS_SEQUENCE_AUDIT.md and P168.

## Mamba-3 prior-art boundary — 2026-12-05

The primary-paper screen identifies prior art for the exponential-
trapezoidal two-endpoint input write, complex-state rotations, MIMO
recurrence, and chunked SSD evaluation. These findings disqualify broad
novelty claims based only on those components. The paper does not define a
Mercer sequence kernel or kernel-dependent learning rule, so full-model
equivalence to KSKBL is not established. No new candidate was opened, no
candidate status changed, and no originality certification follows. Human
review remains pending. See `MAMBA3_PRIOR_ART_SCREEN.md`.
## KMED-PrO adjacent prior-art boundary — 2026-12-05

Wang and Nüsken's 2024 KME-dynamics and the related Maurais–Marzouk 2024
KFR flow establish RKHS kernel-gradient transport for particle distributions
along Bayesian target paths. Wang, Nüsken, and Oates' 2026 PrO filtering
paper adapts this family to a predictively oriented filtering homotopy. The
source family limits broad novelty claims about kernel-driven streaming
updates. Its latent-state filtering objective and particle ensemble are not
shown equivalent to a token-history sequence-learning architecture. No
K0–K16 status changed, no new candidate was opened, and no originality
certification follows. Human review remains pending. See
PRO_FILTERING_KMED_PRIOR_ART_SCREEN.md.

## Finite-state prediction formulation — 2026-12-05

The finite-encoded kernel-predictor inclusion in `FINITE_STATE_KERNEL_PREDICTION_PROBLEM_SCREEN.md`
is a direct simulation argument, not a KSKBL algorithm or original theorem.
The related Cifuentes et al. (2026) preprint is recorded only within its
individual-sequence, binary 0–1 prediction-game scope. This screen opens no
K17, changes no K0–K16 disposition, and makes no originality claim. Human
review remains pending. See P172.

## Computable universal prediction boundary — 2026-12-05

Leshem's primitive-recursive superpredictor is adjacent theory for universal
prediction, not a KSKBL algorithm or an equivalent kernel mechanism. The
screen restricts its claims to individual-sequence zero-one loss and notes
the master's unbounded resource profile. It rules out no task-specific
kernel contribution and establishes no originality result. No K17 was
opened; K0–K16 remain rejected; human review remains pending. See P173.

## K17 review — RKHS projection transition — 2026-12-05

K17 follows an independent derivation of a rank-one RKHS projection update,
then an equation-level search. In finite features its transition is the
generalized Householder family used by DeltaProduct and matches SRM's
separate tracking-channel form under matched feature and gate maps. This is
component-level overlap, not full-model equivalence. The exact infinite-RKHS
state can require growing kernel-section support; no fixed-size realization,
distinct sequence task, or learning contribution was established. K17 is
rejected before implementation. No code, tests, or experiments were made.
Human review remains pending. See `candidates/K17/DERIVATION.md` and
`DELTAPRODUCT_PRIOR_ART_SCREEN.md`.

## Adjacent streaming-memory prior art — 2026-12-05

The SRM screen distinguishes its query-addressed associative content memory
from its separate Householder tracking channel. The Dynamic Compression
screen records that re-reading the raw prefix trades additional computation
for lower active-state capacity while retaining sequence-length memory.
Neither source establishes a KSKBL core or a global novelty result. See
`STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md` and
`DYNAMIC_COMPRESSION_PRIOR_ART_SCREEN.md`.

## Adaptive kernel dictionary centers — 2026-12-05

Saide et al. (2015) adapt support centers in online kernel filters by
gradient descent on instantaneous prediction error, with a coherence
constraint, and integrate the update with KRLS, KAPA, and KNLMS. This is
direct component-level prior art for online adaptation of kernel dictionary
centers. It does not define a recurrent causal history state or establish
complete-model equivalence to KSKBL. K8 and K17 remain rejected for their
previously recorded reasons; this screen changes no candidate disposition
and makes no originality claim. See
`KERNEL_DICTIONARY_ADAPTATION_PRIOR_ART_SCREEN.md` and P181.

## Functional Wiener Filter: 2026-12-05

Colburn et al.'s FWF is direct prior art for causal finite-lag nonlinear
kernel filtering. Under strict stationarity, its data-dependent PSD
feature-time second-moment operator determines an MMSE readout by a
pseudoinverse. The method avoids query-addressed retrieval and uses a bounded
raw tap history for fixed window sizes. It does not define a compressed
learned recurrent state or a single pairwise kernel over arbitrary complete
prefixes. This substantially narrows the broad KSKBL positioning, but it
does not establish full-model equivalence to K0–K17 or an unspecified neural
KSKBL architecture. No candidate was opened and no originality disposition
changed. K0–K17 remain rejected; human review remains pending. See
`FUNCTIONAL_WIENER_FILTER_PRIOR_ART_SCREEN.md` and P182.

## K18 review — discounted finite-history kernel regression — 2026-12-05

K18 was derived from the concrete question of adapting a finite-history
kernel predictor to drift. Its objective is exponentially weighted squared
loss with ridge regularization. The sufficient-statistic equations follow
from the normal equations; with discounted ridge, the inverse recursion is
the standard exponentially weighted RLS update. With fixed ridge, the Gram
statistic has an extra isotropic correction, so the simple rank-one inverse
formula does not apply as written. In either form, the fitted rule is a
standard discounted least-squares estimator in explicit features.

KRLS-T supplies direct prior art for kernel recursive least squares with
forgetting and a finite dictionary budget; DynaPOLK and recursive regularized
RKHS learning establish adjacent nonstationary kernel-learning mechanisms.
Their support reads and model classes differ, so no complete-model
equivalence to K18 is asserted. K18 is rejected because no independent
sequence operator, learning property, or resource-constrained guarantee was
established. No implementation, tests, or experiments were made. Human
review remains pending. See `candidates/K18/DERIVATION.md`,
`NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md`, and P183.

## Finite-dimensional LTI lag-response direction — 2026-12-05

Screened whether a fixed finite lag filter or exponential mode bank becomes
a new KSKBL mechanism when expressed with an operative sequence-kernel
feature map. The exact LTI state-space realization is governed by classical
Hankel-rank and rational-transfer results; the finite-mode recurrence is
established. A post-hoc Gram kernel does not alter the operator. This
screening result is limited to linear time-invariant filters and does not
classify nonlinear or input-dependent recurrences. No K19 was opened and no
candidate disposition changed. This is not a global originality
determination. Human review remains pending. See
`RATIONAL_LAG_FILTER_PRIOR_ART_SCREEN.md` and P184.

## Nonlinear realization boundary — 2026-12-05

A one-coordinate exact-real recurrence with a nonlinear readout can have
infinite ordinary word-Hankel rank. This shows that P184's LTI rank/minimal-
dimension criterion cannot be used as a universal nonlinear state-width
bound. Generalized Hankel and nonlinear realization theory are established
and class-dependent. No K19 was opened, no candidate was evaluated, and no
originality disposition changed. This elementary counterexample is not a
KSKBL contribution. Human review remains pending. See
`NONLINEAR_REALIZATION_HANKEL_BOUNDARY.md` and P185.

## Recurrent-state quantization: 2026-12-05

DAMP (Zhang et al., arXiv:2608.27513v2) is prior art for offline,
decay-aware mixed-precision allocation in GDN/KDA recurrent states. Its
per-channel score is an empirical finite-horizon estimate, not a bound for
the exact matrix error propagation. The model uses query-to-key reads and
does not pass the project's Keyless criterion; the work is an inference
compression technique rather than a Mercer sequence-kernel learner. No
KSKBL candidate was opened and no equivalence to an unspecified core is
asserted. Human review remains pending. See
`RECURRENT_STATE_QUANTIZATION_PRIOR_ART_SCREEN.md` and P190.

## Contracting observer prior-art boundary

Andrieu et al. (2026, arXiv:2611.09217v1) prove injectivity of an
observation-driven contracting latent state for an observable deterministic
physical system under explicit observability and filter-rank conditions.
This is prior art for stable recurrent state estimation. It does not define
an operative sequence kernel or a generic sequence predictor. Its injective
state map does not contradict the same-input contraction–recall bound,
because distinct physical states can generate distinct observation paths.
No complete-model equivalence to K0–K18 is claimed; no candidate was opened.
Human review remains pending. See
`CONTRACTING_RNN_OBSERVER_PRIOR_ART_SCREEN.md` and P194.

## Causal recurrent embedding of an infinite past — P199

Manjunath et al. establish conditional topological embedding of a
left-infinite deterministic input history by a pair of consecutive driven
states. This blocks novelty claims for causal recurrent history
representations, universal state-pair observables, and deterministic
forecasting from those pairs as broad ideas. The paper defines no operative
sequence kernel or generic stochastic sequence-learning rule. No complete
equivalence to K0–K18 is established, and no new candidate is admitted. See
`CAUSAL_EMBEDDING_PRIOR_ART_SCREEN.md` and P199. Human review remains
pending.
