# Phase 0–8 status

## Current Phase 0–8 snapshot — 2026-12-06

| Phase | Status | Evidence and open limits |
| --- | --- | --- |
| 0. Research governance | In place for the current scope | Anti-plagiarism, provenance, prior-art, failure-log, coding, and documentation records exist. The lead's updated scope allows attributed adaptations. |
| 1. Mathematical foundations and prior art | Active, scoped coverage | K13 signature features provide an attributed baseline; targeted screens cover adjacent sequence methods. The literature search is not exhaustive. |
| 2. Candidate review | Reviewed for the current candidate set | K0–K18 are not retained as distinct original cores. E1–E4 are treated as attributed adaptations or diagnostic variants. |
| 3. Candidate selection | No distinct novel core admitted | This is not a gate against attributed work. E4 remains an experimental adaptation with Potential Overlap and no novelty claim. |
| 4. Implementation | Prototype implemented | Native PyTorch signature models and an isolated recursive TensorSketch E4 prototype are available. E4 is not part of the formal core. |
| 5. Correctness | CPU, scoped CUDA, and one XPU core path verified | Current full suites report 148 passed/31 skipped on CPU, 181 passed/1 skipped on CUDA, and 149 passed/30 skipped on XPU. CUDA tests include parity, gradients, chunks, edge inputs, bounded length-512 paths, and finite FP16/BF16 execution. XPU verification is limited to the truncated-signature core. See `TEST_COVERAGE.md`, `CUDA_VALIDATION.md`, and `XPU_VALIDATION.md`. |
| 6. Learning and efficiency evidence | Limited synthetic evidence | E4 passes dense-state projection and gradient checks. Task results are weak and mixed; a small CPU pilot is against the repository reference only. No broad quality or speed advantage is established. |
| 7. Performance engineering | CPU and scoped CUDA measurements completed; optimization remains open | CUDA core forward/backward latency, throughput, state bytes, and allocator peak memory were measured for four cores. Eager CUDA feature classifiers were slower than the compact GRU on the tested task. No tuned kernels, FLOPs, energy, or external sequence-model baselines were measured. |
| 8. Comparative evaluation | CPU and CUDA synthetic comparisons completed; broader evaluation remains open | Six compact models use the same three variable-length order splits and 201 updates. CUDA confirms near-perfect accuracy for signature, log-signature, E2, and GRU; the small Transformer remains near chance. The task is narrow, parameter counts are approximate, and KSKBL variants were slower than GRU. |

Phase 0–8 have now been executed at prototype scope with documented limits.
The open work includes broader prior-art coverage, stronger learning tasks,
equal-compute comparisons, larger and better-tuned baselines, additional
hardware, peak-memory measurement, and independent review of whether E4's
level allocation adds value beyond its established TensorSketch recurrence.

## Current test completion update — 2026-12-06

The suite was rerun in the available CPU-only, CUDA, and Intel XPU environments.
The CUDA run reported 181 passed and one XPU-only skip. The CPU and XPU full
suites reported 148 passed/31 skipped and 149 passed/30 skipped respectively.
An XPU-specific check passed for truncated-signature forward/state/gradient
parity and chunking. E2/E4 and log-signature XPU probes did not complete within
bounded waits and remain unverified.

CUDA work now includes a 24-condition core benchmark and a three-seed,
six-model repeat of the variable-length order task. The raw records are
`results/sequence_core_device_performance.json` and
`results/phase8_cuda_evaluation.json`. The CUDA classifier experiment found no
speed advantage over the small GRU on this task. Full scope, measured values,
and remaining non-runnable tests are summarized in `TEST_COVERAGE.md`.

## CUDA correctness follow-up — 2026-12-06

The initial Phase 0–8 snapshot used a CPU-only PyTorch build. A later check
found an RTX 5080 and installed the official PyTorch 2.15.0 CUDA 13.2 wheel
in an isolated environment, leaving the CPU environment unchanged. The
CUDA-specific suite checks all four feature cores, three classifier variants,
CPU/CUDA parity, gradients, chunk equivalence, and finite FP16/BF16 execution.
The complete CUDA run reported 167 passed. The separate CPU-only run reported
145 passed and 22 expected CUDA-only skips. This verifies the tested CUDA
correctness paths but adds no CUDA performance evidence. See
`CUDA_VALIDATION.md` and `tests/test_cuda_execution.py`.

The research lead clarified that an algorithm need not be wholly original to
be considered for KSKBL. Work may build on established methods when sources
are attributed and the project-specific change is stated and tested. This
does not change originality claims for K0–K18 or the attributed status of
E1/E2.

A fixed-one-hot associative-recall follow-up now provides a narrow Phase 6
result for attributed signature features. A proposed depth-three analytic
witness was falsified by a label-changing counterexample before training and
removed from the protocol (P224). The counterexample shows that tensor
signature coordinates aggregate time-ordered interactions rather than
adjacency. The corrected experiment reached 0.872 mean
held-out accuracy for depth-three signature features across three
mapping-split runs; depth two, log-signature, and E2 remained near or below
the train-fitted count-only baseline (mean 0.056). The test-label count-only
oracle ranged from 0.417 to 0.500, and depth-three signature exceeded it on
each split. Feature widths and parameter counts were not matched, only 24
mapping assignments exist, and the result is limited to this small synthetic
task. The original trainable-embedding task used a different data
construction, so its near-chance result cannot be attributed to embedding
optimization from this comparison. See
ASSOCIATIVE_RECALL_CAPACITY_DIAGNOSTIC.md, P224–P226, and
results/associative_recall_one_hot.json.

E3 is an isolated attributed readout-compression experiment, not a formal
core change. It keeps signature levels zero through two exact and CountSketches
only level three. Across four widths, mean held-out accuracy increased from 0.376
at R=64 to 0.802 at R=512, versus 0.872 for the exact feature readout.
R=512 used 2,496 readout parameters versus 4,448 for the dense readout. The
full depth-three state is still computed, so this establishes no core-state,
activation-memory, FLOP, or runtime reduction. CountSketch and projected
signature features are prior art; E3 remains Potential Overlap. See P227,
E3_LEVEL3_COUNTSKETCH_READOUT.md, and
results/signature_level3_countsketch.json.

E4 tests the next step of that allocation: a fixed TensorSketch of level
three is maintained recursively so the dense \(d^3\) state is not
materialized. KSig already presents recursive TensorSketch signature
features, so the recurrence is established prior art and E4 is explicitly an
attributed adaptation. Tests matched every projected prefix and input
gradient against the dense reference. In the same three-split task, R=512
reduced state coordinates by 43.9% with mean accuracy 0.788 versus 0.872.
A small CPU pilot over d=10,16,24,32 found 1.3–48.5% lower median
core-forward time across tested shapes compared with this repository's dense
reference, not an optimized external baseline. E4 remains experimental and
is not admitted to the formal core. CUDA was unavailable, and training-memory
savings were not measured. After the experiment-helper refactor, both E4
follow-up runs were repeated with unchanged reported means. All 8 trainable
experiment source hashes and all 10 fixed-feature source hashes match the
current files. At that checkpoint, the full suite reported 140 passed and 1
skipped. The paired follow-up checkpoint reported 141 passed and 1 skipped;
after adding Phase 8 tests, the then-current full suite reported 145 passed
and 1 skipped. The skip was the CUDA-only test because CUDA was unavailable
at that checkpoint.
See E4's derivation, prior-art screen, tests, and raw JSON.

A separate end-to-end follow-up used three fresh seeds and trainable token
embeddings. Dense depth-three signature reached 0.336 mean test accuracy;
E4 reached 0.275, 0.295, and 0.318 at R=8, 16, and 32, below the dense model
on every paired seed. At R=32, parameter count fell by 29.6% with a
1.79-point mean accuracy decrease. Training accuracy stayed low, so this is
weak task-fit evidence rather than successful associative recall. The task
differs from the fixed-one-hot diagnostic. See
E4_TRAINABLE_ASSOCIATIVE_RECALL.md and its raw JSON.

A frozen one-hot follow-up on the same compositional task generator used
three further seeds to isolate feature/readout behavior. Dense depth three
reached 0.473 mean test accuracy after fitting the training set exactly.
E4 reached 0.289, 0.318, 0.372, and 0.423 at R=128,256,512,1024. At R=1024
the feature width fell by 84.7% with a 5.08-point accuracy decrease.
Training and test seeds differ from the trainable-embedding follow-up, so
the two experiments do not establish a causal embedding effect. See
E4_FIXED_ONEHOT_COMPOSITIONAL_RECALL.md and its result record.

A paired trainability ablation now reuses each fresh data split and model
initialization for trainable and frozen embedding conditions. For exact depth
three, mean trainable-minus-frozen test accuracy was -0.23 percentage points;
for E4 R=32, it was +0.88 points. Both comparisons had mixed signs across
three seeds and all conditions remained near chance. The study closes the
seed confound for a random-initialization trainability intervention, but not
for comparing random embeddings with the earlier orthogonal one-hot lift.
It adds scoped Phase 6 evidence, not a general learning or originality claim.
See P230, E4_PAIRED_EMBEDDING_TRAINABILITY.md, and its raw result.

A three-seed variable-length order experiment now tests E2 on held-out
reversal pairs beyond the earlier 20-sequence universe; its narrow result is
recorded in `research/VARIABLE_LENGTH_ORDER_EXPERIMENT.md`.

E1 adds an attributed step-two log-signature feature-kernel variant. Its
log-signature state is a known BCH construction, and direct sequence-model
prior art was screened; E1 is not a Distinct Candidate. The PyTorch
implementation verifies the BCH coordinates against K13 and reduces the
depth-two state width from 21 to 10 coordinates at path dimension four.
A paired five-seed task check reached 1.0 test accuracy for both variants
on the same four held-out examples per seed. This narrow result does not
establish novelty, broader learning ability, or hardware speed. See E1's
derivation, prior-art screen, tests, and results/logsignature_ablation.json.

E2 is a scoped TensorSketch allocation adaptation built on the depth-two
signature/log-signature decomposition. It keeps antisymmetric area exact and
sketches the symmetric endpoint term. A three-seed budget sweep across path
dimensions 2, 4, and 8 found dimension-dependent, non-monotonic crossovers:
E2 was consistently lower at some intermediate widths for dimensions 4 and
8, while the whole-level sketch was lower at the largest tested width for
dimension 2. The two E2 widths tied K13 and E1 at 1.0 test accuracy in a
five-seed event-order experiment, with four held-out examples per seed from
a fixed 20-sequence universe. This is limited capability evidence, not a
generalization or runtime result. TensorSketch over signature features and
its degree-two variance bound are prior art; E2 remains an attributed
adaptation, with potential overlap and no originality claim. An exhaustive
tiny-map test caught that the exact generic CountSketch variance formula
does not transfer to structured TensorSketch maps. Phase 4 implementation
and Phase 5 correctness checks are complete for E2. Phase 6 has a finite
task validation; longer-range learning remains open. See the E2 candidate,
prior-art screen, P219, tests, and four result files.

The subsequent three-seed variable-length order task gives additional
scoped Phase 6 evidence: E2 R=4 matched the exact signature baseline at 1.0
test accuracy on all seeds using fewer feature coordinates, while exact
log-signature was still smaller and equally accurate. This does not establish
an E2 advantage over established log-signature features. The ICLR 2022
Randomized Signature Layers manuscript was added to the targeted E2 prior-art
screen; it strengthens projected-signature family overlap but does not state
the exact E2 TensorSketch block operator.

P215 adds MaRK as adjacent prior art for context-conditioned SSM operator
modulation and as a terminology boundary: the paper's “kernel” adapters,
Markov response sequence, and CART training weight are not an operative PSD
prefix kernel, and its evaluated Hydra BERT backbone is bidirectional.
P214 adds MinMax Recurrent Neural Cascades as adjacent prior art for
address-free recurrent computation, associative scan, and formal sequence
expressivity. The max/min recurrence does not specify an operative Mercer
sequence kernel, so it is not a KSKBL core; it remains a relevant eventual
baseline. P213 adds a capacity lower bound for normalized nonnegative
kernel-attention and KATA's symmetric-cone features. Those use query-to-key
retrieval and token-domain features, so they do not satisfy the strict
Keyless complete-prefix kernel requirement. Neither screen admits a KSKBL
candidate or reproduces source experiments. K0–K18 remain rejected as
distinct cores; Phase 3 has no admitted novel mechanism. Under the updated
scope, K13 is implemented as an attributed truncated-signature baseline.
This allows Phases 4–6 to advance for that baseline without changing its
originality status. See P213–P215, the three source screens, and
docs/SIGNATURE_BASELINE.md.

The research lead has clarified that the project need not require a wholly
original algorithm. An attributed adaptation or extension can be pursued
when its inherited mechanism and its separately testable contribution are
explicit. This does not change the status of K0–K18 and does not authorize
renaming or presenting inherited work as an Isvik-Team contribution.

P212 screens Generalized Residual Closure (arXiv:2612.04596v1) as adjacent
continual-learning theory. Its callable-relation use of “kernel” does not
establish a Mercer kernel on complete prefixes; its PSD stable–plastic matrix
is a response-space update operator, and its finite Hankel–Schur rank test
connects to predictive-state and realization methods. The screen is not a
whole-paper originality assessment and opens no KSKBL candidate. K0–K18
remain rejected, Phase 3 has no admitted candidate, and Phases 4–6 remain
gated. See P212 and
`GENERALIZED_RESIDUAL_CLOSURE_PRIOR_ART_SCREEN.md`.

P211 records Streaming Recurrent Memory (arXiv:2610.34833v1) as adjacent
prior art for fixed content-time key-value writes, learned query-addressed
reads, and a separate Householder tracking state under one-step streaming
learning. Its unrolled read explicitly retrieves past values through
query-to-decayed-key similarity; the separate tracking channel does not make
the architecture Keyless. It defines no operative Mercer kernel over
complete prefixes. P209's source-identity check is now complete: the
misassociated streaming-memory description matches SRM, while the linked
2605.00662 record is Joy Bose's *Spiking Sequence Machines and Transformers*.
No candidate or implementation was opened. K0–K18 remain rejected; Phase 3
has no admitted candidate, and Phases 4–6 remain gated. See P209, P211, and
`STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md`.

P210 records Q-Delta (ICML 2026) as direct prior art for query-conditioned
feedback inside key-directed delta writes. Its prior-state read unrolls to
query-to-evolved-key retrieval, so it fails the strict Keyless gate and does
not define the required complete-prefix sequence kernel. P209 corrects a
third-party search-index misassociation: the official arXiv record for
2605.00662 is *Spiking Sequence Machines and Transformers* by Joy Bose. The
streaming-memory description was matched to SRM (2610.34833v1) and screened
from its official full text under P211; no mechanism claim is attributed to
2605.00662.

P206–P208 extend the audit to factorized Hadamard attention, polynomial
attention, and version chronology. The newly inspected HLA v1 source
(2026-02-12) already defines the shared-query F-factor score and additive
lifted state; its F=2 operator covers the tied-query subfamily of TLA's
two-query score under matched features and normalization. HOLA v2 defines a
factor-untied form but postdates TLA v1. Based and TaylorShift predate both
and contain the tied quadratic component, while their full degree-two
Taylor score also has constant and linear terms. PolySketchFormer is prior
art for sketched polynomial-kernel attention. These query–key retrieval
mechanisms fail the strict Keyless gate and do not establish a Mercer kernel
on ordered prefixes. No KSKBL candidate is admitted; Phase 3 remains open,
and Phases 4–6 remain gated. See P206–P208 and
`HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`. A separate NumPy
diagnostic verifies the direct, lifted, and tensor score identities at a
small fixed shape; it does not verify a model or learning behavior. See
`diagnostics/test_factorized_attention_identity.py`.

P205 adds Triadic Linear Attention to the prior-art boundary. Its order-three
additive state/read is exactly equivalent to RunningTensor's under a
tensor-mode permutation; the scalar-decay delta variants also intersect
under matched features and gates. The full layer designs differ, but both
retrieve historical values using current key queries, failing the strict
Keyless gate. TLA also cites tensor-product binding and a 2018 recurrent
third-order tensor-product reasoning model as antecedents; the latter is
component/family prior art, with a different graph-traversal task. The
discovery corrects the previous screen's incomplete coverage; no KSKBL
candidate is opened. K0–K18 remain rejected, Phase 3 has no admitted
candidate, and Phases 4–6 remain gated. See P205 and
`TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md`.

P203 records RunningTensor as prior art for third-order recurrent memory,
multi-axis query/address reads, and tensor Delta updates. Its read retrieves
historical values through key/address scores; it does not pass the strict
Keyless gate or establish a Mercer kernel on complete prefixes. P204 records
an author-list discrepancy between the source's PDF/HTML and abstract
metadata; the PDF title page and HTML list all three authors. This screen
opens no candidate. K0–K18 remain rejected, Phase 3 has no admitted
candidate, and Phases 4–6 remain gated. See
`RUNNINGTENSOR_PRIOR_ART_SCREEN.md`.

P202 records KOSLM and KOSS as prior art for innovation-driven, Kalman-gain-
modulated recurrent state updates. These mechanisms do not define an
operative positive-definite sequence kernel. A scalar counterexample also
shows that one innovation value alone cannot identify the exact Kalman gain
across different prior-covariance regimes. No candidate was opened; Phase 3
has no admitted candidate and Phases 4–6 remain gated. See
`KALMAN_GAIN_SELECTIVITY_PRIOR_ART_SCREEN.md`.

P199 records conditional prior art for causal recurrent representations of
infinite deterministic histories by pairs of successive states. Manjunath
et al.'s theorem concerns a driven dynamical system and deterministic
forecasting; it defines no operative positive-definite sequence kernel and
does not establish equivalence to K0–K18. P200 records why its topological
embedding result does not contradict K2's finite-bit lower-bound assumptions.
No candidate was opened. Phase 3 has no admitted candidate; Phases 4–6 remain
gated. See `CAUSAL_EMBEDDING_PRIOR_ART_SCREEN.md`.

P198 records direct prior art for causal kernel belief-state updates. The
Kernel Bayes Filter represents latent posteriors as RKHS mean embeddings,
uses conditional kernel operators to update and propagate them, and stores
coefficients over training supports. This addresses recursive closure under
latent-Markov assumptions but does not establish a generic sequence
predictor or support-independent fixed-width state. No KSKBL candidate was
compared at complete-model level; Phases 3–6 remain gated. See P198 and
`KERNEL_BAYES_FILTER_PRIOR_ART_SCREEN.md`.

P197 rechecked K2's metric-packing proof, point-mass minimax formula,
Pinsker corollary, recursive continuation implication, fixed-bit
assumption, and diagnostic-code scope. No substantive proof or code
mismatch was found. The result remains a standard necessary capacity bound;
it neither constructs a state update nor supplies a KSKBL mechanism. The
existing targeted tests cover arithmetic and finite assignment enumeration,
not the analytic proof, and were not rerun in this review. K2 remains
rejected as a novel contribution.

P196 records direct 2023 prior art for a causal KKL state followed by online
kernel-PCA coordinates, with a dictionary grown from the active observer
stream. The dictionary is queried by the current state, although the output
is a KPCA coordinate rather than a stored past observation; project-specific
Keyless compliance is Potential Overlap pending human review. The source is
a state observer rather than a generic sequence predictor, and the broader
kernel state-space sequence-model family is prior art. This narrows the
candidate space but does not establish equivalence to K0–K18 or originality
of any remaining mechanism. K0–K18 remain rejected; Phase 3 has no admitted
candidate; Phases 4–6 remain incomplete. See P196 and
`KERNEL_KKL_KPCA_ONLINE_PRIOR_ART_SCREEN.md`.

P195 records direct broad-category prior art for a fixed-size causal KKL
observer state with an inference-time kernel ridge readout. Its pullback
kernel is PSD on observed prefixes, and the current-stream state is not read
from a token-addressed value cache. This narrows any KSKBL novelty claim to a
more specific mechanism beyond observer-state KRR; it is not a generic
sequence predictor, and this screen does not decide equivalence to any
individual K0–K18 candidate. K0–K18 remain
rejected; Phase 3 has no admitted candidate; Phases 4–6 remain incomplete.
See `KERNEL_KKL_OBSERVER_PRIOR_ART_SCREEN.md` and P195.

P194 screens a 2026 contracting recurrent observer. Differential
observability and a filter-rank condition let the observer's recurrent state
encode a physical state injectively while forgetting arbitrary initialization
under a shared observation path. This does not contradict the same-input
contraction–recall bound, and the source defines no operative sequence kernel.
It is adjacent stability prior art, not a KSKBL candidate. K0–K18 remain
rejected; Phase 3 has no admitted candidate, and Phases 4–6 remain incomplete.
See `CONTRACTING_RNN_OBSERVER_PRIOR_ART_SCREEN.md` and P194.

P193 independently verifies that the variable-order Caputo derivative and
the variable-order fractional integral equation in NvoFDE (AAAI-25, Eqs. 6
and 7) are not generic inverses. The paper itself notes the general
time-dependent-order cases differ. This narrows P192's NvoFDE comparison to
family-level overlap; it does not invalidate the separately defined
integral model or establish KSKBL novelty. No candidate was opened. See
`NVOFDE_VARIABLE_ORDER_OPERATOR_AUDIT.md` and
`diagnostics/nvofde_variable_order_inverse_witness.py`.

P192 records LOFT-RNN as temporally ambiguous adjacent prior art for
state/input-conditioned variable-order fractional history. Earlier NvoFDE
(AAAI-25, 2025) and Huang et al. (2020) establish the broader variable-order
fractional neural mechanism family. The available LOFT-RNN abstract reports
quadratic direct full-history cost and does not establish an operative PSD
sequence kernel. Full-text access failed; no complete-model equivalence,
Keyless certification, or KSKBL novelty conclusion is made. No candidate or
implementation was opened. See `LOFT_RNN_PRIOR_ART_AUDIT.md`.

P191 screens Echo (Sridhar and Johansen, CAIS 2026) as adjacent prior art for
constant-state kernel-ridge key-value retrieval. Its explicit query/key read
fails the strict Keyless gate. An equation-level witness also shows that the
paper's full-sequence maximum normalization can alter earlier causal outputs
under fixed ridge regularization. This is a source audit, not a KSKBL
candidate or full-model reproduction; K0–K18 remain rejected, Phase 3 has no
admitted candidate, and Phases 4–6 remain incomplete.

P190 is a Phase 1 resource screen for decay-aware mixed-precision recurrent-
state quantization. Its exact quantization-error recursion and a conditional
nonexpansive norm bound are recorded, while DAMP's scalar per-channel score
is classified as an empirical heuristic rather than a general theorem. The
source uses query-to-key retrieval and opens no KSKBL candidate.

The latest prior-art correction is P189: Wang's (2026) recursive quantum
reservoir-kernel paper includes an exact finite-dimensional physical state
and a support-independent linear readout, in addition to its scalar dual
kernel recurrence. Its finite-device state Gram is used for the learned
inference readout, and the update has no token-addressed query-key retrieval;
it therefore meets the repository's broad necessary criteria for Keyless,
Sequence, Kernel-Based, and Learning. Its generic explicit Haar feature
width grows as \(3^L-1\). Earlier statements that it lacks any
support-independent predictor were too broad and have been corrected. The
broad category is established prior art, but no complete-model equivalence
to an unspecified KSKBL core is asserted and no KSKBL candidate is admitted.
P188 derives a PSD Gram kernel from the terminal state's
initial-condition Jacobian. In an additive LTI recurrence this feature is
independent of token values, so the kernel collapses all same-length
sequences; outside this class no learner or inference operator was derived.
It was rejected before candidate registration and does not claim equivalence
to RNTK. P187 derives generic online RKHS gradient descent for
causal prefix examples and checks its support-expansion, truncation, and
finite-feature forms. These are established online kernel-learning and
online linear-learning mechanisms; the reduction alone adds no sequence
operator. P187 refines the bounded-support boundary in P106 and opens no
candidate. P186 rejected a rolling polynomial fingerprint plus collision-
kernel direction before K19 registration. See
INITIAL_STATE_SENSITIVITY_KERNEL_SCREEN.md,
ONLINE_RKHS_PREFIX_LEARNING_BOUNDARY.md, and
ROLLING_FINGERPRINT_SEQUENCE_KERNEL_SCREEN.md.

An earlier Phase 1 screen found direct problem-level prior art in
Schmidhuber, Mozer, and Prelinger's 1993 future-law noise criterion and
reverse-chunker proposal for controlling memory updates. Schmidhuber's 1993
Habilitation chapter additionally records surprise-weighted RAAM history
updates. Conditional-kernel discrepancies are also established. This
materially narrows the direction;
the exact RKHS/MMD diagnostic is not claimed to be equivalent to their full
system, but no distinct KSKBL mechanism has been established. A definition
audit now requires a sequence-level kernel or an explicit causal history
feature/operator; a token kernel alone does not pass the KSKBL core gate. A
follow-up audit records OHSVGP as broad prior art for kernel-dependent causal
history functionals. The paper lacks a scalar kernel over observed complete
histories; this does not remove the broad overlap or establish equivalence
to a neural KSKBL architecture. A separate source screen records 2015
supervised adaptation of kernel dictionary centers as component prior art,
without treating it as a recurrent sequence-state mechanism. K0–K17 remain
rejected. A further screen records Colburn et al.'s
Functional Wiener Filter as direct prior art for keyless finite-lag
nonlinear RKHS sequence filtering and data-dependent feature-time covariance
readout, while distinguishing its raw tap buffer from a compressed recurrent
state. K18 then derived a discounted finite-history kernel regression
extension and was rejected before implementation because its estimator is
standard exponentially weighted least squares; no complete-model equivalence
to one prior source is asserted. K0–K18 remain rejected as KSKBL cores.
A separate direction screen records the classical Hankel-rank and minimal-
realization boundary for finite-dimensional LTI lag filters. It opens no K19
and does not classify nonlinear or input-dependent mechanisms.
The follow-up P185 constructs a one-coordinate nonlinear-readout sequence
function with infinite ordinary word-Hankel rank, so the P184 rank argument
must remain scoped to its linear realization class. This is a boundary check,
not a candidate or originality result. K0–K18 remain rejected; no K19 is
open.
Phase 1 remains in progress, Phase 3 remains open, and Phases 4–8 remain
incomplete. See
`PREDICTIVE_RELEVANCE_COMPRESSION_SCREEN.md`, `FOUNDATIONS.md`,
`KERNEL_OPERATIONALITY_GATE.md`, `candidates/K18/DERIVATION.md`,
`NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md`,
`RATIONAL_LAG_FILTER_PRIOR_ART_SCREEN.md`,
`NONLINEAR_REALIZATION_HANKEL_BOUNDARY.md`, and P176–P185.
## Summary

The research lead permits attributed adaptations and extensions. K0–K18
remain rejected as distinct KSKBL cores, and no human originality review has
occurred. Phases 4–6 are complete only for the attributed truncated-signature
reference baseline: the PyTorch implementation passes the repository suite,
and one small synthetic order task has been run. These results do not admit
K13 as an original core or establish a new contribution. Phase 3 remains open;
Phases 7–8 and broader learning, robustness, and hardware evaluations remain
unfinished.

Phase 1 screens include Tobar et al. (2015), which parameterize a causal
latent-state transition with Gaussian RKHS sections and adapt its mixing
weights and support dictionary online. This update adds equation-level
evidence from Wang et al. (2018) on growing-support recurrent kernel adaptive
filters. These sources narrow the novelty space but do not establish
equivalence to an unspecified KSKBL neural layer. See
`KERNEL_TRANSITION_STATE_SPACE_PRIOR_ART_SCREEN.md` and `PRIOR_ART.md`.

The latest capacity audit screened Zhou's 2026 withdrawn arXiv v1. The
withdrawal note identifies errors in the main proof. A separate conditional-
Fano derivation records the valid finite-state bound for the specific
independent-value recall task; this is a design constraint, not a KSKBL
candidate or an original theorem claim. See
`LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md`.

The latest Phase 2 note adds a standard Pinsker conversion from per-history,
fixed-block log-loss excess to a TV predictive-law packing threshold for K2.
This is a mathematical constraint only; it does not change K2's rejected
status or open a KSKBL candidate.

A further Phase 1 screen reviewed VORT's official arXiv v1 equations. Its
positive exponential mode recurrence is additional component prior art for
K9, while its query-key retrieval is not Keyless. The displayed Laplace
representation, SOE lower-tail estimate, and transformed quadrature weights
have scoped equation inconsistencies; the paper's approximation guarantee
is not used as verified evidence. See `VORT_PRIOR_ART_AUDIT.md` and P151.

The latest Phase 1 screen inspected Hou et al.'s arXiv v4 on sparse online
Koopman operator learning. Its kernelized operator regression and
sample-dictionary sparsification are direct mechanism-family prior art, but
the method learns dynamics on a supplied Markov state and has no fixed
dictionary cap. It is not a fixed-width state learner for arbitrary token
histories. No KSKBL candidate was opened; Phases 4–6 remain incomplete. See
`KOOPMAN_SPARSE_ONLINE_PRIOR_ART_SCREEN.md` and P163.

K17 was independently derived from an RKHS projection constraint and then
rejected after equation-level comparison with DeltaProduct and the separate
Householder tracking channel in Streaming Recurrent Memory. Its finite-feature
transition is established Householder recurrence; an exact infinite-RKHS
expansion can grow with sequence length. A separate screen records raw-prefix
re-scanning as a compute–memory tradeoff that does not satisfy fixed total
history memory. No code or tests were made. See `candidates/K17/DERIVATION.md`,
`DELTAPRODUCT_PRIOR_ART_SCREEN.md`, and P174–P175.

The Mamba-3 screen inspects its exponential-trapezoidal prior/current-input
write, complex-state rotation, MIMO recurrence, and SSD/chunk equations. These
are component-level SSM prior art, not a Mercer sequence-kernel learning
mechanism or an established full-model equivalent to KSKBL. The screen adds
no candidate; K0–K16 remain rejected and Phases 4–6 remain incomplete. See
`MAMBA3_PRIOR_ART_SCREEN.md`.

An adjacent Phase 1 screen reviewed Shikhman's HS-FNO arXiv v2. Its explicit
finite history window, learned future slice, and exact shift-append transport
are prior art for finite-window history evolution. It specifies neither a
Mercer sequence kernel nor a fixed-size state for arbitrary token prefixes.
No candidate was opened; Phases 4–6 remain incomplete. See
`HISTORY_SPACE_SHIFT_APPEND_PRIOR_ART_SCREEN.md` and P164.

An adjacent theory screen reviewed Qureshi’s state-migration bounds. They
concern later affine-model replacement and distinguish continuous real
coordinates from finite-query bit bounds; they do not automatically apply
to fixed-model token prediction. The source defines no Mercer sequence
kernel or KSKBL learning rule. No candidate was opened. See
`REPLAY_FREE_STATE_MIGRATION_PRIOR_ART_SCREEN.md` and P165.

## Phase status

| Phase | Status | Evidence and remaining condition |
| --- | --- | --- |
| 0. Research integrity and environment inspection | Completed | Repository policy, provenance and audit records, dependency and hardware inventory, style configuration, and reproducibility notes are present. |
| 1. Prior art investigation | In progress | Targeted screens cover K0–K18 and related sequence, kernel, predictive-state, automata, trace-metric, signature-kernel, recurrent decayed signature-feature GP (RFDSF), kernel epsilon-machine, quantized-filter, recurrent kernel-state, finite-budget kernel, continuation-sufficient memory, exact kernel-attention closure, stable kernel state-space, Volterra reservoir-kernel, kVNN polynomial-kernel Volterra layers, EWS, Volterra signature, K-prop temporal-filter gradient propagation, kernelized NG-RC, temporal reservoir-kernel, recurrent GP-kernel, online recurrent kernel learning, adaptive RKHS subspace filtering, conditional mean embeddings, kernel Kalman filtering, latent RKHS transfer operators, Kernel Analog Forecasting and streaming KAF, SPARE recurrent-state compression, adaptive forgetting, fractional-memory mode banks, fractional HiPPO/SSM projections, multi-scale exponential retention, sparse selective updates, prefix-scannable models, query-free itemwise attention pooling, online softmax, finite-group sequence composition, group kernels, infinite-memory logistic minimax prediction, approximate online Bayesian posterior methods, sparse variational GP, path-valued proper scoring rules, prequential scoring-rule training, signature-kernel path scores, Bai–Xue temporal-kernel forecasting, Spectral Mean Flows, Kernel Occupation Readout, kernel dynamical models, kernel state-space models, discrete history operators, weighted shared-prefix tree kernels including the Solomonoff prefix kernel, weighted-automata sequence kernels, finite-Fourier circular filtering, finite-dimensional LTI lag filters and Hankel-rank realization, nonlinear/generalized Hankel realization boundaries, Dynamical Kernel Attention, fixed-state finite-order recurrent operators, discrete renewal hazards, kernel survival estimators, generalized Householder recurrences, streaming recurrent memory, dynamic compression by raw-history re-scanning, and nonstationary kernel adaptive filtering including KRLS-T, DynaPOLK, and recursive RKHS gradient methods. The E2 follow-up inspected Ghanem and Finkbeiner's official arXiv HTML sections on depth-two signature/log-signature structure and Appendix A.2; this establishes additional prior art for the component split but not full E2 equivalence. Access limits for the KAPS journal equations, MSRKGMC equations, and weighted-automata thesis are recorded in their individual screens. The ICML 2026 finite-group composition source was reviewed through the official proceedings record and the authors' arXiv v2 full text; it is not an access-limited source in the same sense. FRACTAL's official arXiv v1 full HTML was inspected; its displayed matrix derivation has scoped equation-level issues in `FRACTAL_PRIOR_ART_AUDIT.md`, while its intended regularized construction and reported experiments were not reproduced. The search remains non-exhaustive and human review is required. |
| 2. Independent mathematical research | In progress | K0–K18 remain screened or rejected as distinct cores. E2 uses the standard depth-two symmetric/antisymmetric signature decomposition and an explicit PSD feature. Fixed-input expectation and a degree-two variance upper bound are inherited from TensorSketch prior art and specialized for the one-half feature scaling; exhaustive tiny-map checks verify the bound and preserve a counterexample to naive transfer of the exact CountSketch variance identity. A 30-seed-per-dimension fixed-feature probe found E2 above the equal-width whole-level CountSketch on a teacher task deliberately aligned with endpoint-quadratic and area features; exact full signatures remained strongest, and two dimension-2 intervals included zero. This supports a narrow allocation hypothesis only. Post-training guarantees remain open. See E2, its prior-art screen, and P219–P221. |
| 3. Attribution and originality review | In progress | K0–K18 remain rejected as distinct cores; E1 and E2 are attributed adaptations. Under the research lead's clarified scope, Phase 3 does not require a wholly original algorithm or global novelty proof. It still requires accurate attribution, overlap analysis, and evidence for any claimed project-specific contribution. E2 has direct TensorSketch-on-signature prior art and direct prior art for the second-level signature decomposition; the inspected sources do not state its exact hybrid map, so full formula-level equivalence is not established. E2 remains Potential Overlap, and broader utility and human review remain unresolved; no global originality claim is made. |
| 4. Reference implementation | Complete for three attributed variants | Native PyTorch implementations include K13 truncated signatures, E1 step-two log-signatures, and E2 selective TensorSketch features. E1 and E2 are depth-two variants; none is admitted as a novel core. |
| 5. Correctness verification | Complete for implemented variants and scoped probes | The latest full-suite runs report 181 passed/1 skipped on CUDA, 148 passed/31 skipped on CPU, and 149 passed/30 skipped on Intel XPU. XPU verification remains limited to the truncated-signature core. See `TEST_COVERAGE.md`, `CUDA_VALIDATION.md`, and `XPU_VALIDATION.md`. |
| 6. Learning verification | Complete for scoped synthetic checks | The five-seed finite event-order probe and the 30-seed-per-dimension fixed-feature allocation probe remain narrow checks. A preregistered variable-length order task used three seeds, 2,048 training and 1,024 held-out examples per seed, and disjoint reversal pairs. Exact signature averaged 0.9987 test accuracy; log-signature and both E2 widths reached 1.0 on every seed. E2 R=4 used 11 features versus 13 for the exact signature, but the established log-signature used only 7 and also reached 1.0. This demonstrates learning on one synthetic order rule, not broad generalization, long-range recall, runtime efficiency, or originality. See `research/VARIABLE_LENGTH_ORDER_EXPERIMENT.md` and `results/variable_length_order.json`. |

The E2 Phase 1 screen inspected KSig's TensorSketch treatment of signature
features, Pham and Pagh's polynomial-kernel TensorSketch and variance bound,
the CountSketch construction, Random Fourier Signature Features, Weighted
Signature Kernels, Convolutional Signature, and pathsig. This is a targeted
source review, not an exhaustive search. The screen records direct overlap
in the central sketch method and leaves the exact feature allocation at
Potential Overlap; human review remains pending. A follow-up inspected
Ghanem and Finkbeiner's 2026 paper on path signatures for trace-to-program
induction, including its depth-two decomposition and signature/log-signature
ablation. This is prior art for the component split and relevant counter-
evidence to a general feature-budget benefit, but not a TensorSketch hybrid
equivalence result. See P220. The subsequent fixed-feature probe suggests
task-specific E2 value against an equal-width whole-level CountSketch for a
deliberately aligned teacher; it remains an engineering result, not an
originality conclusion. See P221 and `research/E2_AREA_ENDPOINT_ALLOCATION.md`.
An additional source review covered randomized signature projections and
rewrote E2 as a structured block-linear projection of the standard depth-two
signature coordinates. This is projected-signature family overlap, not a
finding of complete equation-level equivalence; see P222 and the updated E2
prior-art screen.
The official OpenReview PDF for the anonymized ICLR 2022 submission
`Randomized Signature Layers for Signal Extraction in Time Series Data` was
then inspected. Its random-vector-field recurrence compresses signature
features into a low-dimensional random reservoir and includes time-series
classification. It is direct feature-family prior art, while its displayed
state equation differs from E2's TensorSketch block map. The OpenReview
forum page required a browser verification step, but the hosted PDF was
accessible; authorship/version identity with arXiv:2201.00384 was not
assumed. The reported results were not reproduced.

## Recorded test evidence

The post-probe full repository run reported 113 passed in 1.30 seconds.
Targeted checks on the changed probe, comparator, and test files passed:
Pyink left 3 files unchanged, Pylint rated them 10.00/10, and Mypy reported
no issues in 10 checked source files. The new allocation-probe JSON contains
per-seed data, environment metadata, and source hashes that were checked
against the final experiment sources. Only CPU execution was tested; no
latency benchmark was run.

An earlier full repository suite checkpoint reported 115 passed in 1.79
seconds on 2026-12-06. The focused variable-length order tests also passed after their
final assertions were added. Pyink left both experiment and test files
unchanged, Pylint rated them 10.00/10, Mypy reported no issues in the two
checked files, and all six result-record source hashes matched the current
files. `git diff --check` passed; Git emitted only existing LF/CRLF
normalization notices. No latency benchmark was run.

The earlier 94-test record below predates E2 and is retained as historical
evidence.

On the pre-E2 2026-12-06 rerun, the full repository command
.venv\Scripts\python.exe -m pytest -q reported 94 passed in 1.28 seconds.
The environment was Python 3.14.7 with PyTorch 2.15.0+cpu on Windows 11.
These tests include the attributed signature baseline and existing audit
diagnostics; passing tests verify implementation behavior, not originality or
comparative performance.

Final quality checks on 2026-12-06 passed: Pyink --check left 21 checked files
unchanged; Pylint rated the implementation, tests, and experiments 10.00/10;
Mypy reported no issues in 8 source files.

The E1-focused command reported 11 passed in 1.02 seconds. It checks BCH
agreement with the depth-two tensor logarithm, reconstruction of K13's
signature levels, chunk associativity, masking, causality-compatible
streaming, PSD, gradients, and the classifier's reduced feature width.

On 2026-12-05, a follow-up run of `.venv\Scripts\python.exe -m pytest -q`
reported 67 passed in 1.56 seconds with Python 3.14.7 and PyTorch 2.15.0+cpu.
The run followed the K6 documentation update but exercised no K6 code. The
subsequent K7 review added documentation only and also added no code. The
suite is limited to diagnostic implementations and regression checks; it
does not pass the Phase 5 or Phase 6 gate for KSKBL. No new test run was made
for the K7 documentation change.

During the 2026-12-05 recurrent-kernel source recheck, the same command
reported 67 passed in 1.66 seconds with Python 3.14.7, PyTorch 2.15.0+cpu,
Windows 11, and CPU execution (24 PyTorch CPU threads; CUDA and XPU were
unavailable). This rerun exercises existing diagnostic code and audit
regressions only. It does not test an admitted KSKBL core and does not close
the Phase 5 gate.

On 2026-12-05, the documented command
`.venv\Scripts\python.exe -m pytest -q` reported 67 passed in 1.58 seconds
on Python 3.14.7 with PyTorch 2.15.0+cpu. The standalone
`pytest.exe -q` entry point first failed collection because the repository
root was not on the import path for the `research` namespace; the documented
module invocation passed without source changes. The K8 NumPy witness was
run separately and is not part of these 67 tests.

The K10 follow-up reran the full suite on 2026-12-05; 67 tests passed in
1.63 seconds with Python 3.14.7 and PyTorch 2.15.0+cpu. Its separate NumPy
2.5.5 witness reported maximum absolute errors of 0, 2.22e-16, 0, and
2.22e-16 for streaming, chunked, associativity, and permutation checks.
Pyink left the script unchanged and Pylint rated it 10.00/10. These results
validate only the rejected pooling arithmetic and existing diagnostic suite;
they do not satisfy Phases 5 or 6 for KSKBL.

The K2 consistency audit ran the following command on 2026-12-05 with Python
3.14.7; 15 tests passed in 0.04 seconds:

```shell
.venv\Scripts\python.exe -m pytest -q tests/test_k2_state_capacity.py
```

This targeted run checks only the existing point-mass diagnostic arithmetic
and small-partition enumeration. It does not prove the general TV packing or
minimax results and does not validate a KSKBL core.

## Gate to continue

A rejected candidate may be implemented only as an explicitly attributed
baseline or diagnostic, not as an original KSKBL core. An attributed
adaptation may proceed through Phases 4–6 when its inherited mechanism,
specific change, tests, and experiment claim are stated separately. A claim
that a mechanism is an original KSKBL contribution still requires a defined
sequence-learning problem, a derived update and kernel, a falsifiable
capability, a scoped distinction from prior art, and human review. Phase
completion for a reference implementation does not change its originality
status or establish project-wide performance.

## Phase 1 follow-up — 2026-12-05

A targeted screen now includes recursive Volterra reservoir kernels and
kernelized next-generation reservoir computing. It narrows claims around
ordered high-order history interaction and recursive sequence-kernel
evaluation. The search remains non-exhaustive. No Phase 3 candidate is
admitted; Phases 4–6 remain incomplete for the reasons above.

## Phase 2 follow-up — 2026-12-05

The Phase 2 follow-up derived a finite-rank universality constraint from
standard functional analysis and the Volterra kernel's prior theorem. It is
a scoped design constraint, not a new KSKBL theorem or candidate. It rules
out exact finite-feature/linear-RKHS equivalence on the full infinite
history domain; it does not rule out task-specific approximation or
nonlinear readouts.

The finite-rank scope was adversarially checked against the JMLR 2018
reservoir-family universality result. That result varies state dimension
across the approximating family and includes nonlinear readouts, so it does
not contradict the scoped kernel claim.

## Phase 1–2 follow-up — 2026-12-05

The exact affine prefix-state direction was compared with Hankel-rank
realization theory. A residual-function proof extends the finite-rank
linear-realization equivalence to arbitrary token sets; it does not ensure
regularity or efficient parameterization of token-conditioned matrices.
Petreczky, Tóth, and Mercère (2017) provide direct prior art for affine
continuous-scheduling state-space realizations under their system assumptions.
These results do not supply kernel-dependent learning or cover nonlinear
updates and readouts. Phase 3 remains open; Phases 4–6 remain incomplete.
No candidate, code, or tests were added. See
FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md.


## Phase 1 follow-up — 2026-12-05

The prior-art screen now includes recurrent-state temporal kernels, learned
recurrent Gaussian-process sequence kernels, and recurrent kernel online
learning with output/state feedback and adaptive updates. This prevents using
generic state-induced kernels, learned recurrent sequence kernels, or
recurrent kernel feedback alone as novelty claims. Fan et al.'s exact update
equations remain unavailable in the inspected sources. The screen remains
targeted; no candidate passed the Phase 3 gate.

## Phase 1 follow-up — 2026-12-05

A publisher-indexed screen of Zhao et al. (2024) exposed the RFF feature map
and normalized LMS update for nonlinear recurrent kernel filtering with
multiple delayed outputs. This rules out that generic combination as a
novelty claim, while not establishing equivalence to a general KSKBL neural
architecture. The publisher page and full experimental record were not
reviewed. No candidate passed the Phase 3 gate.

## Phase 1 follow-up — 2026-12-05

The ScienceDirect record for Zhao, Chen, and Li's MSRKGMC describes
multi-state kernel-hidden-state feedback, generalized maximum correntropy,
joint recurrent/kernel weight adaptation, and a Lyapunov convergence
analysis. This blocks novelty claims based only on those components or their
generic combination. The publisher record is indexed as of this search, while
its issue is dated February 2027; the explicit online date and full equations
remain unverified. We record mechanism-level prior art, not exact equivalence
with a complete KSKBL architecture. Added the source to `PRIOR_ART.md`, the
scope analysis to `SIMILARITY_AUDIT.md`, and P40 to `PITFALLS.md`. No candidate
or code was created. Phases 4–6 remain incomplete because no candidate passed
the Phase 3 gate.

## Phase 1 follow-up — 2026-12-05

Added Li and Príncipe's KAPS paper (Signal Processing 245, article 110552,
2026) to the prior-art screen. The publisher-indexed abstract/introduction
describe dominant RKHS eigenfunction features, incremental rank-one kernel
eigenspace updates with filter-coefficient transport, novelty-selected
dictionaries, and LMS/RLS filtering. This closes off the generic adaptive
kernel-subspace direction as a novelty claim while leaving the model-class
relation to a full KSKBL neural sequence layer unresolved. The exact update
equations were not inspected, so this is not an equation-level equivalence result. No
candidate or code was created; Phases 4–6 remain incomplete.

## Phase 2–3 follow-up — 2026-12-05

Derived K8 from the requirement that a history statistic retain its meaning
when a finite RKHS basis changes. The transported empirical kernel mean is
the standard recursive KME projected into a supplied changing subspace. Its
rollout error obeys an exact recurrence and a residual-weighted cumulative
bound; the one-step discarded-residual formula applies only when reset to
oracle coordinates. A moment-derived basis and mean make the state
permutation invariant, with the explicit collision
`(a, b)` versus `(b, a)`. K8 specifies no path-dependent basis
update, and it defines no construction or learning rule for U_t. KAPS and
recursive KME prior art also occupy the component mechanisms. No unmet
task-level gap was shown; the motivating issue was coordinate bookkeeping.
K8 is rejected before core implementation. Added its derivation, the isolated
NumPy witness, and its reproducibility record. No K8 pytest suite or learning
experiment was added. Added the disposition to
`candidates/K8/DERIVATION.md`, `ORIGINALITY.md`,
`SIMILARITY_AUDIT.md`, and `PROVENANCE.md`; added P42–P44 to
`PITFALLS.md`. The NumPy witness is diagnostic evidence only. Phases
4–6 remain incomplete.

## Phase 2 follow-up — fixed-state characteristicness boundary

Derived a scoped no-go constraint from two established results: a
characteristic history kernel separates Dirac measures, while invariance of
domain forbids a continuous injection from an open \(\mathbb{R}^{nd}\) token
history domain into \(\mathbb{R}^H\) when \(nd>H\). Thus a fixed-size
continuous neural state cannot induce a characteristic kernel over all laws
on arbitrary real-valued histories at all lengths. This is not a general
impossibility result for prediction, a novel theorem, or a candidate. It is
distinct from P36's finite-rank linear-readout density argument and P19's
finite-bit risk bounds. The proof, assumptions, escape conditions, and primary
sources are documented in `FIXED_STATE_CHARACTERISTICNESS.md`; P45 records
the scope pitfall. It gives no admissible KSKBL algorithm, so the Phase 3
gate remains open and Phases 4–6 remain incomplete.

An additional prior-art check found that Alvarez (2026), Lemma 11 and
Appendix A.1, already use the same invariance-of-domain dimension obstruction
for continuous encoders of open, continuation-distinguishable history
families. The characteristic-kernel argument is therefore recorded as a
narrow application of established theory, not as a new dimension result.

## Phase 1–3 follow-up — K10 query-free weighted pooling, 2026-12-05

The search compared the project-specific operational meaning of Keyless with
three published uses: Long et al. (2018) pool bidirectional-LSTM annotations,
Liu et al. (2024) pool EHR code and modality embeddings with itemwise MLP
scores, and Gao and Xu (2026) route queries against cached values. These works
share terminology or components but are not asserted equivalent as complete
models. The stable online recurrence for itemwise weighted pooling was derived
from its sufficient statistics and screened against Milakov and Gimelshein's
online softmax and FlashAttention. Its terminal itemwise pool is
permutation-invariant, and the feature inner product is a generic kernel
construction rather than a kernel learning mechanism. K10 is rejected before
core implementation. A seeded NumPy witness checks the direct, streamed, and
chunked identities, associativity, and permutation invariance; this does not
validate learning or originality. See K10's derivation, the prior-art and
similarity records, and P51–P52 in PITFALLS.md.

## Phase 7–8 status — updated 2026-12-06

| Phase | Status | Evidence and remaining condition |
| --- | --- | --- |
| 7. Performance engineering | Scoped CPU performance measurement complete; formal optimization incomplete | The recursive TensorSketch signature benchmark measures 25 eager CPU forwards after five warm-ups across small batches, sequence lengths, and path dimensions. Tested core timings were 1.3–48.5% below the repository's dense reference on the measured shapes. CUDA correctness is tested separately, but CUDA performance, peak memory, backward, energy, and tuned external comparisons remain absent. |
| 8. Comparative evaluation | Scoped same-task comparison complete; full evaluation incomplete | Six attributed feature and neural models used the same three data splits, 201 full-batch Adam updates, and similar parameter counts. Signature variants and GRU reached near-perfect order accuracy; the 44-parameter Transformer remained near chance. Signature variants were slower than GRU at both tested CPU batch sizes. The task is simple, the controls are tiny, and FLOPs were not matched. |

The current scope allows attributed methods to be evaluated without a
Distinct Candidate novelty status. Phase 7–8 evidence therefore applies only
to the documented signature and TensorSketch adaptations; it does not change
their originality status or establish a general KSKBL advantage. The raw
records are `results/recursive_signature3_tensorsketch.json` and
`results/phase8_comparative_evaluation.json`.

## Phase 1 follow-up — adaptive forgetting and nonstationarity, 2026-12-05

Inspected the primary arXiv full text for NonSTOP and both the arXiv and
publisher full texts for Kazi et al.'s *Online Spectral Density Estimation*.
Also recorded Guo et al.'s IEEE publication metadata and primary arXiv
abstract; its method equations were not reviewed. These sources close off
generic expert switching, adaptive forgetting, and adaptive online kernel
structure as standalone novelty claims. A direct derivation from the stated
spectral taper found that its squared-weight normalizer must use `λ²`; the
published adaptive Eq. (9) prints `λ`. This is recorded as a source consistency
issue, not a KSKBL result. No candidate, code, correctness suite, or learning
experiment was created. Phase 3 remains open; Phases 4–6 remain incomplete.

## Phase 7–8 gate review — 2026-12-05

Historical status at the time of this review: the later scoped CPU benchmark
and comparative run had not yet been executed. The gate rationale below was
superseded on 2026-12-06 after the research lead permitted attributed
adaptations to proceed to controlled evaluation.

The roadmap defines Phase 7 as performance engineering and Phase 8 as fair
comparative evaluation. Both depend on an admitted and validated KSKBL core.
K0–K9 remain rejected and no candidate passed Phase 3, so these phases were
attempted only at the prerequisite/gate-review level and cannot be validly
executed. No latency, throughput, memory, hardware comparison, or ablation
claim was produced. Their status remains not started; a future candidate must
pass originality, correctness, and learning gates first.

## Phase 1–3 follow-up — K9 positive exponential-mixture history kernel, 2026-12-05

Defined a task-specific causal long-tail filtering hypothesis, derived the
positive Laplace mixture of the power-law response, and expressed its finite
mode approximation as a recurrent diagonal state-space bank. For fixed
parameters, the proposed prefix kernel is positive definite by the ordinary
feature inner-product argument. The derivation does not establish a finite-M
approximation bound.

Inspected the primary FRAC arXiv full text and found its finite-state
sum-of-exponentials construction for fractional power-law memory. K9's
unselective fixed-mode bank is a restricted component overlap; this is not
equivalence to FRAC's full selective architecture. FRACTAL's official PMLR
record establishes an adjacent fractional-memory direction, but its equations
were not inspected. The recurrent state-kernel construction and generic
prefix-scan duality are also prior art. K9 is rejected before implementation.
No code, test, profiling run, or learning result was added.

The request to attempt through Phase 8 was checked against the roadmap.
Phase 7 needs a valid KSKBL implementation to optimize; Phase 8 needs a
correct, learning-validated candidate and a controlled baseline protocol.
Neither can yield evidence for KSKBL while the Phase 3 gate is open. The phase
review is recorded, but Phases 4–8 remain incomplete.

## Phase 1 follow-up — kernel causal and predictive-state prior art, 2026-12-05

Inspected the primary 2022 and 2025 kernel ε-machine papers for the RKHS
embedding of conditional future laws, empirical query-to-history estimator,
state-evolution scope, and diffusion coordinates. Also inspected the AAAI
2018 RFF-PSR paper and ICML 2018 RPSP paper and supplement. The latter sources
establish close prior art for finite RFF predictive states, recursive kernel
conditioning, and differentiable prediction-trained filters in controlled
partially observed settings.

This screening rules out generic claims based on kernelized predictive
states, fixed-size kernel features, recursive updates, or prediction loss.
The sources are not asserted equivalent to a complete generic next-token
network; task and objective differences remain to be examined against any
concrete candidate. Experiments were not reproduced. No candidate, code,
tests, or learning result were added. Phase 3 remains open; Phases 4–6 remain
incomplete.

## Phase 1 follow-up — recurrent kernel sequence models, 2026-12-05

Inspected the primary NeurIPS 2019 paper by Liang et al. for its recurrent
kernel memory equation, Mercer-kernel construction, feedback, gated variants,
and language-modeling scope. This establishes direct prior art for the broad
keyless recurrent kernel sequence-learning category. It is not full-model
equivalence to an unspecified KSKBL architecture. At this earlier screening
point, K0–K11 remained rejected; no K12 candidate or new implementation had
been created. Phase 3 remained open and
Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — prefix-scan semantics, 2026-12-05

Inspected the full ICLR 2026 Prefix-Scannable Models paper, including the
non-associative Blelloch-tree definition and its binary-counter online
algorithm. This narrows parallelization claims: tree-prefix semantics can
differ from a left-fold recurrence, and the general non-associative online
state grows logarithmically with chunk count. The PSM framework does not
itself require a positive-definite kernel or KSKBL-Keyless reads. A simple
non-associativity witness and the full scope are recorded in
`research/PREFIX_SCAN_SCREEN.md`. No candidate or KSKBL implementation was
created, and no model experiment was run. A standalone symbolic audit script
and its operation counts are recorded below. Phase 3 remains open; Phases 4–6
remain incomplete.

A subsequent operation-count audit found that Algorithm 2's displayed
per-prefix fold costs `popcount(m)` aggregation calls for a prefix of `m`
chunks, which sums to `Θ(R log R)` over `R` chunks if recomputed for every
output. A cached prefix fold can preserve the same tree with `O(log R)` memory
and at most one additional aggregation per insertion. A gap-count argument
bounds the linear root-slot lookup scan by `O(R)` over `R` prefixes. The
standalone diagnostic matched exact parenthesized outputs against a static
Blelloch scan through 512 chunks and recorded its counts. This apparent
pseudocode/accounting gap is recorded without claiming the paper's PSM
complexity claim is false. No KSKBL code or model test was added. See P62 and P63 in
`research/PITFALLS.md`.

## Phase 1–3 follow-up — K12 group-product screen, 2026-12-05

The group-valued state hypothesis was derived from closure and order
preservation: update by finite-group multiplication and use a PSD kernel on
the product state. The PSD history kernel is a standard pullback, and the
state factors histories through their cumulative product. In addition to the
official ICML 2026 record, the review inspected the authors' arXiv v2 full
HTML: Eqs. 19–21 construct a quadratic RNN with decoded prefix-product
outputs and fixed width in sequence length; Eqs. 22–26 construct a balanced
parallel composition. These establish direct task/computed-map overlap, not
identity of K12's direct group state with the paper's hidden representation,
and not optimizer convergence. Fukumizu et al.'s NeurIPS 2008 full paper
establishes the group-kernel background. K12 remains rejected before
implementation because no separate learning rule or task-level capability
was established. No code, test, training, or experiment was produced. K0–K13
remain rejected. Phase 3 is still open, and Phases 4–6 remain incomplete.

## Phase 1 follow-up — infinite-memory logistic prediction, 2026-12-05

Inspected Aggarwal's arXiv v3 full text and abstract for the source class,
minimax excess log-loss theorem, active-lag threshold, online Newton update,
and computation/storage accounting. The lag-dependent regret scale
$\Gamma_T(r)=\sum_{j\leq T}\log(1+n_{T,j}r_j^2)$ is specific to independent
sign inputs and bounded logistic lag coefficients. The paper's known-horizon
ONS predictor uses an active set whose size grows with horizon for an
infinite-support envelope; its curvature matrix and input buffer are not a
time-independent recurrent state. This result supplies a task-level
benchmark, not a kernel mechanism or an accepted KSKBL candidate.

Updated PRIOR_ART.md, SIMILARITY_AUDIT.md, DESIGN_SPACE.md, and PITFALLS.md.
No K13 candidate or implementation was created, and no tests, training, or
experiments were run. Phase 1 remains in progress; Phase 3 is open; Phases
4–6 remain incomplete. Human review remains pending.

## Phase 1 follow-up — online approximate Bayes and sparse GP, 2026-12-05

Inspected Ohn's official arXiv v1 full text, including the approximate-
posterior regret comparison, the i.i.d.-context exponential-family model,
its truncated-posterior algorithm and minimax-rate result, and the
population-spectral sparse GP recurrence. The former uses sublinear but
horizon-growing coordinate storage; the latter is kernel-based but is
pointwise random-design regression with a horizon-growing inducing rank.
Both terminal states are sufficient statistics over sample pairs, not
order-sensitive causal history states. No full-model KSKBL equivalence is
claimed.

Updated PRIOR_ART.md, SIMILARITY_AUDIT.md, DESIGN_SPACE.md, and PITFALLS.md.
No K13 candidate, code, test, training, or experiment was added. Phase 1
remains in progress; Phase 3 is open; Phases 4–6 remain incomplete.

## Phase 2 follow-up — predictive sufficiency boundary, 2026-12-05

Derived the conditional log-loss identity for a deterministic history
compression and a specified finite future block. Exact zero excess risk is
equivalent to equality of the full-history and state-conditioned laws for
that block, almost surely. A two-symbol deterministic continuation example
shows that a one-step partition at one prefix need not preserve a longer
target. The review also established the converse condition: exact one-step
laws at every reachable prefix plus an exact closed state update imply all
finite-horizon laws by induction. These are established consequences of
proper scoring rules and predictive-state theory, not new theorems or a
candidate. Kernel causal-state and PSR literature directly occupies the
all-continuation representation idea.

Added `PREDICTIVE_SUFFICIENCY_BOUNDARY.md`, prior-art/design-space entries,
and P67–P68. During adversarial review, corrected an earlier overbroad
sentence by distinguishing a one-step partition at one prefix from a
recursively closed state that is one-step sufficient at all reachable
prefixes. No K13 was created; K0–K12 dispositions are unchanged. No code,
test, benchmark, or experiment was added or run. Phases 1–3 remain in
progress, and Phases 4–6 remain incomplete pending a candidate that passes
Phase 3. Human originality review remains pending.

## Phase 1 follow-up — path-kernel scoring and prequential objectives, 2026-12-05

Inspected primary sources for proper scores on path spaces, prequential
scoring-rule training of generative neural forecasters, and a signature-kernel
score over future paths used to train a multi-step sliding-window U-Net. The
review found direct objective/component overlap for kernel scores on
sequential outcomes and prequential sequence learning. The U-Net forecaster
does not define the fixed-size kernel-updated recurrent state sought by
KSKBL; this is not full-model equivalence. No candidate was created. No code,
tests, training, or experiments were added or run. Phase 1 remains in
progress, Phase 3 remains open, and Phases 4–6 remain incomplete.

## Phase 2 follow-up — score-independent exact predictive classes, 2026-12-05

Derived the consequence of strict propriety for history compression: for a
fixed process and future target, every strictly proper score yields the same
zero-risk equivalence classes, namely equality of conditional target laws
almost surely on the process support. A characteristic kernel score changes
the divergence geometry but not this exact quotient; a non-characteristic
kernel may merge distinct laws. This is a standard decision-theoretic
consequence, not a new theorem or KSKBL state mechanism. Approximate
finite-capacity compression can depend on the selected divergence.

Also decomposed the signature-kernel score's source-reported evaluation
count: direct ensemble scoring has `O(P M^2)` kernel terms per window, with
per-kernel solver cost conditional on the discretization/parallelism regime.
This excludes generator, backward, optimizer, and hardware costs, and is not
an end-to-end benchmark. Added P71. No candidate, code, tests, or experiments
were added. Phase 3 remains open; Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — predictive-state and compression screen, 2026-12-05

Primary-source equations for HSE-PSR confirm direct prior art for an RKHS
future-test state updated by action conditioning and kernel Bayes' rule.
Its empirical infinite-RKHS state uses weights over training histories;
finite low-dimensional realizations are also discussed. NPRD's recurrent
encoder/decoder optimizes the predictive rate-distortion objective already
identified for K1-B. The findings are mechanism-level and objective-level
overlap, respectively, not complete-model equivalence to KSKBL. Added a
standalone source screen and P72. No candidate, code, tests, or experiment
was added. K0–K12 remain rejected as cores; no candidate passed Phase 3.
Phases 4–6 remain incomplete, human review pending.

## Phase 1–3 follow-up — restricted K1-A/HSE-PSR mapping, 2026-12-05

Derived an exact state-representation mapping in a restricted setting:
singleton action with constant feature one, matching finite future-test
feature map, and population conditional operators reduce the HSE-PSR state
evaluation to K1-A's conditional kernel mean embedding. This is not
complete-algorithm equivalence; HSE-PSR additionally specifies test
extension and kernel-Bayes state filtering, while K1-A lacks general
recursive closure. Added P73 to enforce object-level precision. No candidate
or code was admitted; K0–K12 remain rejected and Phases 4–6 remain incomplete.

The same Phase 2 audit wrote K1-B's Markov-chain identity explicitly and
confirmed exact objective equivalence to NPRD up to the process constant
`I(H;F)` for a matched finite-block target. This does not establish
equivalence of full encoders, decoders, or recurrent state updates.

## Phase 0–3 follow-up — kernel-core admission clarification, 2026-12-05

Aligned the KSKBL core admission definition with the explicit requirement
that the inference-time causal sequence operator itself be kernel-dependent.
The previous checklist could be read to admit a conventional sequence model
with a kernel appearing only in the training loss. `FOUNDATIONS.md` now
requires the specified positive-definite kernel to materially determine
history-state formation, transition, or prediction readout; loss-only use is
auxiliary. Updated the predictive-sufficiency and prequential-score screens
and P69. This changes no candidate decisions; Phases 1–3 remain in progress,
and Phases 4–6 remain incomplete.

## Phase 1–3 follow-up — kernelized predictive-distortion screen, 2026-12-05

Screened the idea of changing approximate finite-state predictive compression
with a characteristic-kernel discrepancy. The mathematical distinction is
limited: for a fixed target law, strict properness preserves the exact
zero-risk conditional-law equivalence classes, while a different divergence
can change the geometry and ranking of approximate finite-capacity solutions.
Neither fact defines a kernel-dependent inference-time state update. The
broad predictive-information-bottleneck direction is covered by Still (2014)
and Hahn–Futrell (2019); recursive positive-definite-kernel filtering is
covered by Li–Principe's Functional Bayesian Filter (2019 preprint). We do
not claim those works are complete-model equivalents to KSKBL. The proposed
direction, as currently stated, fails the kernel-core admission gate and is
not opened as a candidate. Searches were scoped and non-exhaustive; absence
of an identical formula is not evidence of originality. Added P74 and a
prior-art entry. K0–K12 remain rejected; no new candidate, code, tests,
training, or experiments were added or run. Phase 1 remains in progress,
Phase 3 remains open, and Phases 4–6 remain incomplete.

## Phase 1–3 follow-up — K13 truncated path-signature screen, 2026-12-05

Derived a bounded-order path-signature state from the requirements of
order-sensitive interactions, causal streaming, fixed-size state for fixed
input dimension and truncation order, and exact chunk composition. The
truncated tensor product gives an associative update; the explicit inner
product gives a positive-semidefinite sequence kernel. The candidate is
already the standard truncated signature feature map. Király–Oberhauser's
sequence-kernel framework and Tóth et al.'s recurrent decayed signature
features are direct prior art. K13 therefore extends K3's truncation order
without a new core operator, learning rule, or task capability, and is
rejected before implementation. Its dense state size is
\(H_m=\sum_{j=0}^m d^j\), with \(O(mH_m)\) update work per token; it is not
a minimal-computation result. Added a derivation, equation-level audit, prior
art row, and P25 clarification. No code, tests, training, or experiments were
added or run. K0–K13 remain rejected; Phase 1 remains in progress, Phase 3
remains open, and Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — SSM “kernel” terminology, 2026-12-05

Screened an anonymous manuscript marked under review at ICLR 2026 that calls
the unrolled SSM input-output coefficients an “SSM kernel.” Its matrix is a
causal lower-triangular operator over time indices, not generally a symmetric
positive-definite Gram matrix on sequences. A two-step scalar counterexample
produces \(M=\begin{bmatrix}0&0\\1&0\end{bmatrix}\), so it fails symmetry.
Clarified the project kernel definition and added the source, proof, and P75.
This is a terminology and mathematical-property check, not a candidate or an
originality finding. No code, tests, or experiments were added or run. K0–K13
remain rejected; Phase 1 is still in progress, Phase 3 remains open, and
Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — infinite-memory predictive states, 2026-12-05

Reviewed Wieck-Sosa and Shalizi's arXiv v4, revised 2026-11-17. The paper
models infinite-memory stationary processes with recursively updated
predictive states, proves that one-step sufficiency plus recursive closure
implies all-horizon sufficiency, and identifies a state space with intrinsic
Hausdorff dimension \(p\) using at least \(2p+1\) random Fourier witness
functions of a finite future block under compact-semialgebraic, injectivity,
and analytic-extension assumptions. An RNN estimates conditional witness
expectations and an MDN
estimates the next-observation density. The authors distinguish their random
features from kernel approximation and state that the work analyzes existing
predictive-state ideas rather than introducing an architecture or training
procedure. Independently, the finite feature map induces a positive-
definite kernel on future blocks and histories; its injectivity gives an
abstract conjugate state transition. The estimator does not compute that
transition. This is substantial prior art under KSKBL's broad feature-map
criterion, without establishing complete-model equivalence.

Updated the predictive-state screen, prior-art table, similarity audit,
design-space constraints, originality summary, and P83–P84. Traced the witness-
count argument to Amir et al.'s 2023 general finite-witness theorem, then
recorded the finite-rank induced kernel and abstract conjugate transition as
independent mathematical inferences in P84. No candidate was
opened, K0–K13 remain rejected, and no code or experiment was added or
reproduced. Phase 1 remains in progress; Phase 2 remains in progress; Phase 3
remains open; Phases 4–6 remain incomplete.

## Phase 1–3 correction — induced kernel in predictive-state witnesses

Corrected the initial characterization after deriving the finite-rank
positive-definite kernel induced by the random witness map and the abstract
state transition obtained by conjugating the latent update through the
injective embedding. This is substantial prior art under KSKBL's broad
kernel-feature and keyless definitions. The conjugate map is a coordinate
reparameterization, not a new algorithm, and is not the estimator implemented
in the paper. Added P84 and retained the distinction between the authors'
stated role for random features and the equivalent kernel interpretation.
No candidate passed Phase 3. Phases 4–8 remain incomplete or not started.

## Phase 1–2 follow-up — RFSF-TRP streaming recurrence audit, 2026-12-05

Reviewed Tóth, Oberhauser, and Szabó's 2025 Random Fourier Signature Features
paper using its full arXiv v2 HTML and publisher metadata. Equations 31 and 38
define the RFSF-DP and RFSF-TRP features as lifted increments summed over
increasing index tuples. Independent partition-by-last-index derivations give
exact causal recurrences for both. DP has a tensor state exponential in
truncation order; TRP projects levels to fixed width with quadratic
per-token projection cost in that width. Both realized feature kernels are
positive semidefinite and both feature-construction costs are linear in
sequence length for fixed parameters.

This is direct prior art for randomized, keyless ordered sequence-kernel
features and their fixed-state causal evaluation. The paper's reported SVM
learner is not a complete-model equivalent to a neural autoregressive
architecture. An independently written NumPy diagnostic matched explicit
enumeration on 8 prefixes per variant. Maximum absolute errors were
1.776e-15 (TRP) and 8.882e-16 (DP); minimum Gram eigenvalues were 0.6419 and
0.09017. A first DP comparison exposed a sample-major versus degree-major
coordinate ordering mismatch in the diagnostic, recorded as P81; after
aligning the direct-sum layout, the identity held. Pyink then left the
diagnostic unchanged, and Pylint rated it 10.00/10 after style issues were
fixed and recorded as P82. These results do not verify concentration
guarantees, learning quality, or performance.

No candidate was opened or admitted; K0–K13 dispositions are unchanged.
Updated the prior-art, similarity, design-space, and pitfall records and added
RFSF_STREAMING_AUDIT.md plus its diagnostic script. The diagnostic was run;
the repository test suite was not run because no core implementation changed.
Phase 1 remains in progress, Phase 2 remains in progress, Phase 3 remains
open, and Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — Spectral Mean Flows, 2026-12-05

Reviewed the NeurIPS 2025 full paper and arXiv appendix for its product-kernel
embedding of fixed-length sequence distributions, HMM transition-operator
spectral factorization, tensor-network contraction, and MMD flow-matching
objective. This is substantial adjacent prior art for global kernel-based
sequence generation. The equations do not specify causal next-token
prediction or a fixed-size online prefix state; full-sequence ODE flow time is
not token time. No complete-model equivalence to an unspecified causal KSKBL
operator is claimed. Added `SPECTRAL_MEAN_FLOW_SCREEN.md`, prior-art and
similarity entries, design-space constraints, and P85. A binary copy-process
example applies K2's existing packing argument to show why a joint law alone
does not imply a fixed-capacity predictive state; it is not a new result. No
candidate was opened; K0–K13 dispositions are unchanged. No code, tests, or
experiments were added or run. Phase 1 remains in progress, Phase 2 remains
in progress, Phase 3 remains open, Phases 4–6 remain incomplete, and Phases
7–8 remain not started.

## Phase 1 follow-up — Bai–Xue temporal-kernel forecasting, 2026-12-05

Added the 2025 publisher record for Bai and Xue's attention-derived temporal
kernel, spectral/arc-cos mixed mapping, and Bayesian time-series forecasting
method. The accessible publisher preview did not include complete equations
or implementation, so keylessness, Mercer-kernel conditions, fixed-state
streaming, and exact equivalence remain unresolved. Classified it as
Potential Overlap at the broad component level only; no candidate was opened
and no originality conclusion was assigned. Added a scoped similarity note
and P76. No code, tests, or experiments were added or run. Phase 1 remains in
progress, Phase 3 remains open, and Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — KAPS-related eigenfunction-filter audit, 2026-12-05

Inspected the full authors' 2025 arXiv v1 paper *Spectral Eigenfunction
Decomposition for Kernel Adaptive Filtering* and the publisher-indexed
abstract/introduction for their 2026 KAPS journal article. Their exact version
relationship was not verified, so the 2025 equations are not attributed to
the journal version. The related paper specifies a finite Gram-eigenvector
kernel feature map, rank-one Gram eigensystem updates, scalar LMS/RLS
filtering, and a growing sample dictionary with optional novelty control.
These components constrain novelty claims around adaptive RKHS subspaces and
kernel filtering, but do not define a fixed-size causal state over arbitrary
sequence histories.

An exact linear-kernel counterexample shows that the 2025 paper's zero-padding
and nearest-neighbor weight-transfer choices do not preserve a predictor even
when the old and new feature maps coincide. This is a scoped mathematical
audit of the transfer equations, not an experiment and not a finding about the
2026 article. The full Hallgren–Northrop 2018 arXiv HTML was checked and added
as direct component prior art for incremental kernel-PCA eigensystem and
Nyström updates; the cited Bunch–Nielsen–Sorensen rank-one update paper was
metadata-checked but its full text was not reviewed. Added KAPS_TRANSFER_AUDIT.md,
P78, and P79. P79 records and prevents recurrence of a LaTeX escaping defect
found during document inspection. Updated prior-art, similarity, K8,
originality, design-space, log, and provenance records. No candidate or code
was added; tests and experiments were not run. Phase 3 remains open;
Phases 4–6 remain incomplete.

## Phase 1 follow-up — memory-bounded online kernel selection, 2026-12-05

Reviewed Li and Liao's full arXiv text for the supervised online kernel-
selection setup, example buffers, adaptive sampling/removal, and main
data-dependent regret theorem statements. This is direct prior art for
budgeted kernel learning over stored examples, but not a causal sequence-state
update. Its abstract memory budget does not establish byte or recurrent-state
costs. Added `ONLINE_KERNEL_SELECTION_MEMORY_SCREEN.md`, prior-art and
similarity entries, a design-space constraint, and P86. No KSKBL candidate
was opened; K0–K13 dispositions are unchanged. No code, tests, or experiments
were added or run. Phase 1 remains in progress, Phase 3 remains open, and
Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — selective SSM rough-path theory, 2026-12-05

Inspected the NeurIPS 2024 Linear CDE framework, Theorems 4.1–4.3,
Corollary 4.4, Proposition 4.5, signature expansion, and experiment setup.
The source establishes gated-path signature interactions, target-wise random
reservoir approximation with a linear readout, a narrower diagonal closure,
and recovery by chaining under its stated compact path/gate assumptions.
Independently derived the finite-rank PSD kernel induced by the fixed CDE
state feature, while distinguishing this interpretation from the paper's
stated algorithm. This is strong mechanism-family prior art for keyless causal
sequence features and rules out generic CDE/signature/reservoir claims; it is
not full-model equivalence to a KSKBL candidate. Added
`SELECTIVE_SSM_ROUGH_PATH_SCREEN.md`, prior-art/similarity/design-space
cross-references, and P87. No candidate was opened; K0–K13 are unchanged. No
code, tests, or experiments were added or run. Phase 1–2 remain in progress,
Phase 3 remains open, and Phases 4–6 remain incomplete.

## Phase 2 follow-up — finite-state feature-kernel scope, 2026-12-05

Formalized the finite-state Gram identity: any prefix-to-state map induces a
finite-rank PSD kernel, regardless of whether its recurrence uses kernel
operations. This prevents the post-hoc kernelization of an arbitrary RNN from
passing the KSKBL kernel-core gate by itself. Added the project-specific
derivation in `FOUNDATIONS.md` and P88. This is a definition and audit
constraint, not an algorithm or originality result. K0–K13 remain rejected;
no candidate or code was added, and tests and experiments were not run. Phase
3 remains open; Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — kernel occupation readout, 2026-12-05

Reviewed the full official four-page J-STAGE paper on Kernel Occupation
Readout. Its empirical occupation KME and fixed Gaussian RFF features are
direct prior art for kernelized recurrent-trajectory readouts and
sequence-classification pooling. The exact embedding is invariant to
permutations of the hidden-state list; this does not imply that the upstream
RNN is input-order invariant. The paper does not define a causal next-token
state transition, and the standard prefix-wise running mean is not a new
update rule. K0–K13 remain rejected; no candidate, code, test, or experiment
was added. Phase 1–2 remain in progress, Phase 3 remains open, and Phases 4–6
remain incomplete.

## Phase 1–2 follow-up — K-prop temporal-filter terminology, 2026-12-05

Inspected the full arXiv text and official NeurIPS 2026 listing for K-prop.
The paper's “temporal kernels” are causal exponential impulse responses
used to decompose gradient filters in leaky networks. Interpreting the
displayed impulse response as `k(t, s) = g(t - s)` fails symmetry, so this
object is not itself a Mercer/RKHS kernel. K-prop is adjacent prior art for
online gradient propagation, not a kernel-based causal sequence-state
operator. Updated the kernel-definition scope note and P75. K0–K13 remain
rejected; no candidate, code, test, or experiment was added. Phase 1–2 remain
in progress, Phase 3 remains open, and Phases 4–6 remain incomplete.

## Phase 1 follow-up — SPARE recurrent-state compression, 2026-12-05

Inspected the complete arXiv v3 manuscript for Wan, Zheng, and Chen's SPARE.
It constructs fixed low-rank recurrent-state subspaces from offline
calibration statistics, allocates rank across recurrent layers/heads, and
updates compact states directly. The Mamba-2 instantiation satisfies the
project's no-token-address-lookup criterion, while Gated DeltaNet retains
query/key retrieval. SPARE is prior art for compact recurrent state
representation, not a sequence-kernel learning mechanism. Its exactness claim
is conditional on invariant write subspaces; lossy compression and reported
NVIDIA A100 results are not independently reproduced. Added the screen and
cross-references. No candidate was opened; K0–K13 remain rejected. No code,
tests, or experiments were added or run. Phase 1 remains in progress, Phase 3
remains open, and Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — kVNN Volterra kernel atoms, 2026-12-05

Inspected the full arXiv paper by Yun, Krim, and Bao and confirmed its title
in the official NeurIPS 2026 downloads. kVNN uses standard homogeneous
polynomial kernels, learned centers, and order-separated finite expansions
to represent truncated Volterra filters. This directly occupies the local
higher-order atom mechanism; substituting a recurrent state does not by
itself distinguish the computation. The paper does not specify a causal
prefix-state update, so the finding is component-level prior art rather
than complete-model equivalence. Updated P90 and the originality boundary.
K0–K13 remain rejected; no candidate, code, test, or experiment was added.
Phase 1–2 remain in progress, Phase 3 remains open, and Phases 4–6 remain
incomplete.

## Phase 1–2 follow-up — memory-weighted signatures, 2026-12-05

Inspected the complete primary arXiv HTML for Bloch et al.'s EWS v3 and
Hager et al.'s Volterra signature v2. The EWS equations establish
learnable, causal, memory-weighted path signatures, finite-truncation tensor
states, an associative scan, and depth-one conversions for SSMs and
selective-SSM components. The Volterra signature establishes kernel-weighted
ordered path interactions, a path-kernel integral equation, and finite-mode
tensor-algebra dynamics. Their level-one exponential case coincides, while
their higher levels differ in terminal-time versus next-vertex weighting.
Added equation-level screens and cross-references. K0–K13 remain rejected;
no candidate or code was created. No tests or experiments were run. Phase 3
remains open; Phases 4–6 remain incomplete, so Phases 7–8 remain gated.

## Phase 1 follow-up — kernel state-space models, 2026-12-05

Inspected the complete author-hosted ICME 2014 and IEEE TCSVT 2017 KSS
papers. They establish direct family-level prior art for finite latent linear
state, Mercer/RKHS observation models, online kernel-subspace/state updates,
kernel parity-space detection, and Binet–Cauchy comparison of sequence
models. The 2017 weighted output-kernel series has a Sylvester-equation form
under its stated stability assumption. This rules out a generic
“keyless + kernel + causal state” novelty claim but does not establish
complete-model equivalence to an unspecified KSKBL model. Added the equation-
level screen and P94. K0–K13 remain rejected; no candidate or code was added,
and tests/experiments were not run. Phase 1–2 remain in progress; Phase 3
remains open; Phases 4–6 are incomplete and Phases 7–8 remain gated.

## Phase 1–2 follow-up — discrete history operators, 2026-12-05

Inspected Zhou, Gao, and Li's primary arXiv paper on exact realization of
discrete history operators. Independently checked the kernel-inclusion
criterion: exact closure requires every current-history direction erased by
the prescribed linear state to remain erased after transport. The paper also
gives finite-horizon minimum linear augmentations and a fixed-order Meixner
update with \(O(N)\) arithmetic per input; its order-one case is K0's scalar
exponential smoother after invertible scaling. The source does not define a
Mercer kernel or a learning objective. Added the source screen, P95, and K0
equivalence record. No K14, core implementation, or experiment was created.
Added and ran one isolated regression test for the algebraic K0 identity; it
is not a Phase 5 test for an admitted KSKBL core. Phase 1–2 remain in
progress, Phase 3 remains open, and Phases 4–8 remain incomplete or gated.

The focused command `.venv\Scripts\python.exe -m pytest -q
tests/test_prior_art_equivalence.py` reported 3 passed in 2.26 seconds with
Python 3.14.7, PyTorch 2.15.0+cpu, and 24 PyTorch CPU threads. The added test
uses a fixed generator seed and checks the K0/Meixner state rescaling in the
rejected diagnostic. Pyink reports the file unchanged and Pylint rates it
10.00/10. This does not validate an admitted KSKBL algorithm or its learning
ability.

The full documented command `.venv\Scripts\python.exe -m pytest -q` reported
68 passed in 2.25 seconds on Python 3.14.7 and PyTorch 2.15.0+cpu. The suite
contains diagnostic-candidate and audit regression tests only; it still does
not satisfy Phase 5 for an accepted KSKBL core.

## Phase 1 follow-up — weighted-automata sequence kernels, 2026-12-05

Inspected the ACM 2017 and Elsevier 2021 publisher records and abstracts for
Bellaouar et al. The journal article formalizes and generalizes their
weighted-automaton/intersection-automaton sequence-kernel framework. Full
text was unavailable; a public pre-proof preview contained corrupted
placeholder text, so no equation-level PSD, memory, streaming, or complexity
claim was assessed. These sources do not establish a complete-model match to
a causal recurrent KSKBL learner. Added an access-limited source screen and
P96. K0–K13 remain rejected; no candidate, implementation, test, or
experiment was created. Phase 1 remains in progress, Phase 3 remains open,
and Phases 4–8 remain incomplete or gated.

## Phase 1–2 follow-up — finite-rank prefix-kernel closure, 2026-12-05

Derived an exact criterion for affine append updates of finite-dimensional
positive-definite prefix features: every linear dependency among lifted
features must remain a dependency after each appended symbol. The proof is a
well-definedness argument on the reachable span, not a new realization
theorem. The criterion was compared with standard weighted-automaton linear
representations and the existing K5/Hankel and DHO records. A rank-two count
kernel provides a counterexample to the inference that exact closure implies
order-sensitive prediction: it maps `AB` and `BA` to the same state. Added
`KERNEL_FEATURE_CLOSURE_CONSTRAINT.md`, the PMLR source entry, and P97.
No K14 was opened; K0–K13 remain rejected. No implementation, test, training
run, or performance experiment was created. Phase 1–2 remain in progress,
Phase 3 remains open, and Phases 4–6 remain incomplete.

## Phase 1 follow-up — kernel dynamical modeling, 2026-12-05

Inspected the complete official NIPS 2003 paper by Ralaivola and d'Alché-Buc.
Its KDM embeds observations with a Mercer feature map, learns affine dynamics
in the RKHS by maximum likelihood, projects a finite training trajectory to
feature-span coordinates, and learns an SVR preimage readout. This is direct
family-level prior art for keyless kernel-driven causal prediction, although
its fixed-delay/vector domain and sample-dependent feature basis do not prove
equivalence to a general fixed-width token-sequence architecture. Added the
source screen, P98, and cross-references in the foundations, design space,
prior-art, similarity, originality, README, and white paper. No K14 was
opened; K0–K13 remain rejected. No code, tests, or experiments were added or
run. Phase 1 remains in progress, Phase 3 remains open, and Phases 4–6 remain
incomplete.

## Phase 1 follow-up — kernel Kalman filtering, 2026-12-05

Inspected the official GRETSI 2003 paper by Ralaivola and d'Alché-Buc. It
maps hidden states and observations into a Mercer feature space and applies
Kalman prediction, covariance propagation, and observation-innovation
correction there. Its finite-span equations use kernel evaluations and
Woodbury identities. This is earlier direct mechanism-level prior art for
K11 than the 2019 Kernel Kalman Rule, but the task is latent-state filtering,
smoothing, and parameter identification rather than a general neural token
predictor. Recorded the scoped comparison and corrected the K11 source
chronology. No candidate was opened; K0–K13 remain rejected. No code, test,
benchmark, or experiment was added or run. Phase 1 remains in progress,
Phase 3 remains open, and Phases 4–6 remain incomplete.

## Phase 1 follow-up — kernel analog forecasting, 2026-12-05

Inspected the full arXiv preprint and journal metadata for Gilani, Giannakis,
and Harlim's 2021 kernel-based prediction of non-Markovian time series. The
paper formulates conditional-expectation forecasting from delay-embedded
covariates and compares Nyström projection with Markov-kernel smoothing. It
establishes prior art for kernel-based forecasting of partially observed
non-Markovian dynamics, while using fixed delay windows and sample-based
representations rather than a learned recurrent prefix state. No full-model
equivalence or unconditional Keyless classification is claimed. Added the
screen, P100, and cross-references in prior-art, similarity, foundations,
design-space, white paper, and README records. No candidate was opened;
K0–K13 remain rejected. No code, tests, or experiments were added or run.
Phase 1 remains in progress, Phase 3 remains open, and Phases 4–6 remain
incomplete.

## Phase 1 follow-up — streaming kernel analog forecasting, 2026-12-05

Inspected the SIAM record, arXiv preprint, and complete author-hosted draft
for Giannakis et al. (2023). The streaming KAF estimator approximates a
translation-invariant kernel with random Fourier features, accumulates
feature and covariate-response covariance statistics, and uses randomized
Nyström/streaming PCA for a finite predictor. For fixed approximation
dimensions, forecast cost and model size are independent of training-sample
count. The paper reports one-pass equations but notes its prototype uses two
passes; the experiments were not reproduced. Its inference path has no
training-sample address lookup, satisfying that operational no-key constraint
in this forecasting setting. This narrows broad claims for finite-feature
streaming kernel forecasting, while its kernel acts on current covariates and
it does not define a separate latent state that summarizes arbitrary token
prefixes. Added
the screen and cross-references. No candidate was opened; K0–K13 remain
rejected. No code, tests, or experiments were added or run. Phase 1 remains
in progress, Phase 3 remains open, and Phases 4–6 remain incomplete.

## Phase 1 follow-up — recurrent-state rank and compression, 2026-12-05

Inspected the full primary manuscripts or official records for eight
additional works: Nazari and Rusch's On State Reduction in Linear
Attention (ICML 2026); Sun et al.'s State Rank Dynamics in Linear Attention
LLMs (arXiv:2602.02195); Menezes and Kyrillidis's GHOST (ICML 2026); Shang,
Cao, and Han's BASS/SPAR paper (arXiv:2610.36617v2); and Jiang et al.'s
SinkState (arXiv:2611.14246v1); Ezoe and Sato's S4/DSS balanced truncation
(IEEE Access, 2024); and Schwerdtner et al.'s Hankel singular-value
regularization (NeurIPS 2025). The screen classifies these as prior art for
rank analysis, coordinate pruning, joint balanced subspaces,
\(\mathcal{H}_\infty\)-based state-pruning scores, layer-wise rank budgets,
adaptive low-rank serving, balanced model reduction, and training-time
spectral shaping. Some Mamba-2 paths meet the
repository's operational no-token-address criterion; none defines a
positive-definite kernel over sequence histories or a kernel-based learning
objective. This is component-level overlap, not complete-model equivalence.

The paper-reported evaluations were not reproduced. No new candidate,
implementation, test, benchmark, or experiment was added. K0–K13 remain
rejected; Phase 1 remains in progress, Phase 3 remains open, and Phases 4–6
remain incomplete. Human review remains pending. See
RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md and P103.

## Phase 1 follow-up — deep-SSM output-error bound screen, 2026-12-05

Screened Sakamoto and Sato's arXiv:2510.14542v3 on output-error-bounded compression of deep state-space models. The source covers stable complex LQO layers with residual connections and LayerNorm and derives a finite-horizon sum of layerwise h^2 errors weighted by propagated gains. The displayed recurrence unrolling was checked for coefficient consistency; the full proof was not audited. The result is deterministic model-compression analysis, not a minimax prediction-risk theorem and not a sequence kernel. Reported evaluations were not reproduced. Added the source screen and P104. No candidate, implementation, test, benchmark, or experiment was added. Phase 1 remains in progress; Phases 4–6 remain incomplete; human review remains pending.

The same source chase confirmed Sakamoto and Sato's 2025 IEEE Control Systems Letters paper on finite-time H2 reduction for deep diagonal SSM compression (DOI 10.1109/LCSYS.2025.3591023; arXiv:2507.10078v2). It is direct prior art for reducing SSM blocks inside neural sequence models, while its per-block objective is distinct from the later layer-coupled output-error bound. Neither is a sequence-kernel learner. Reported compression evaluations were not reproduced.

## Phase 2–3 follow-up — K14 predictive-law quotient kernel, 2026-12-05

Started from the distinction between histories that induce different future
laws, rather than requiring a state to reconstruct complete history. For
finite-alphabet future paths, the weighted direct sum of all finite
cylinder-probability vectors is a well-defined Hilbert feature map and
separates future laws. Its induced Gaussian Hilbert-space kernel is positive
definite by Schoenberg's theorem. Conditioning on an observed symbol gives
an exact shift-and-normalize update, but it requires the full infinite
cylinder family. The even/odd parity witness shows that truncating to horizon
m does not yield an exact closed update for unrestricted processes.

The mechanism was compared with Brodu and Crutchfield's RKHS kernel
epsilon-machines and Boots, Gordon, and Gretton's HSE-PSR conditional
embedding/update rules. This is scoped mechanism-family overlap, not a claim
that the complete estimators are algebraically identical. The Gaussian
transform is a standard kernel construction, and K14 defines no distinct
learning rule. The squared distance between embeddings is the standard MMD
under the cylinder kernel; the outer Gaussian is an RBF transform of that
distance. K14 is rejected as a KSKBL core before implementation. Added
`candidates/K14/DERIVATION.md` and cross-references in originality,
similarity, prior-art, README, and pitfall records. No code, tests, benchmarks,
training, or experiments were added or run. Phase 1 remains in progress,
Phase 3 remains open, Phases 4–6 remain incomplete, and human review is
pending. Primary sources: [KEM preprint](https://arxiv.org/abs/2011.14821),
[HSE-PSR proceedings](https://proceedings.mlr.press/r11/boots13a.html),
[Hamzi and Hutter (2026)](https://www.mdpi.com/1099-4300/28/9/1005),
[Gretton et al. (2012)](https://jmlr.org/papers/v13/gretton12a.html), and
[Schoenberg (1938)](https://doi.org/10.1090/S0002-9947-1938-1501980-0).

## Phase 1 follow-up — exact shared-prefix kernel screen, 2026-12-05

A targeted search for the K14 base kernel found Hamzi and Hutter's 2026
shared-prefix indicator kernel in Equation 16. The weights \(2^{-|u|}\) and
prefix feature sum match K14's cylinder-path kernel formula, apart from the
empty-prefix constant and extension from finite strings to infinite paths.
This upgrades the base-kernel relation to exact component-level prior art.
It does not establish equivalence between the paper's broader
Solomonoff–Gromov framework and K14. Combined with the kernel causal-state
and HSE-PSR update overlap, the candidate remains rejected. No code, test, or
experiment was added or run. Phase 1 remains in progress; Phase 3 remains
open; Phases 4–6 remain incomplete; human review remains pending. Source:
[publisher article](https://www.mdpi.com/1099-4300/28/9/1005).

## Phase 1 follow-up — bounded-memory online kernel classifiers, 2026-12-05

Inspected the Projectron/Projectron++ primary paper and the AAAI 2024
Ahpatron paper. They establish prior art for bounded-support RKHS hypothesis
learning, projection of new or removed support sections, and online mistake
bounds. Their stored state represents a classifier function over supervised
examples. Substituting token prefixes for those examples leaves kernel
retrieval against stored histories, so it does not produce KSKBL's required
keyless recurrent state. This is adjacent prior art, not complete-model
equivalence to a KSKBL sequence learner. Added a source screen and P106; no
candidate, implementation, test, benchmark, or experiment was created. Phase
1 remains in progress, Phase 3 remains open, Phases 4–6 remain incomplete,
and human review remains pending. Sources: [Projectron (ICML 2008)](https://doi.org/10.1145/1390156.1390247),
[Projectron expanded JMLR version](https://jmlr.org/papers/v10/orabona09a.html),
and [Ahpatron (AAAI 2024)](https://doi.org/10.1609/AAAI.V38I12.29284).

## Phase 1 follow-up — TKRNN temporal-filter terminology, 2026-12-05

Inspected Sutskever and Hinton's full TKRNN manuscript. Its all-past
exponential hidden/input connections reduce to recursive leaky traces, so it
is prior art for fixed-state exponential temporal aggregation. The causal lag
weight is asymmetric as a two-time function and is not a Mercer kernel on
histories. This is component-level recurrence overlap, not complete-model
equivalence to K0 or a KSKBL core. The source-reported serial-recall result
was not reproduced. Added a source screen and P107 and clarified the K0
diagnostic's lag-response terminology. No candidate, implementation, test,
benchmark, or experiment was created. Phase 1 remains in progress, Phase 3
remains open, Phases 4–6 remain incomplete, and human review remains pending.
Source: [Sutskever and Hinton (2010)](https://doi.org/10.1016/j.neunet.2009.10.009).

## Phase 1 follow-up — HiPPO Functional Memory, 2026-12-05

Inspected Guo and Feng's arXiv:2611.28465 equations for kernel-smoothed
HiPPO-Legendre features, Gram-corrected fixed-rank memory, and coordinate
reads. This is strong component-level prior art for kernelized finite-rank
function-space history storage. In isolation, the functional-memory layer
does not retrieve by token address and is a close kernel-dependent Keyless
operator; the full encoder also uses query-key self-attention. The method
operates on a supplied support and its normalized coordinates depend on that
support; no exact append recurrence for changing coordinates was found in
the inspected paper. OHSVGP already derives recurrent HiPPO interdomain
kernel cross-covariance and covariance updates. In its time-series setting,
equation-level review indicates that it meets the broad operational
Keyless, Sequence, Kernel-Based, and Learning predicates; its GP model class
does not erase this category overlap. Its GP kernel acts on process inputs,
while explicit causal HiPPO functionals of latent history and their kernel
covariances drive recurrent posterior updates and prediction. The paper does
not define a pairwise kernel over observed complete histories; that limits
the formalization claim without erasing broad prior-art overlap. The source's
cross-covariance equation has a row/column notation ambiguity, recorded
separately from the dimensionally consistent interpretation. Its reported
numerical-stability finding was not reproduced. The online variational objective confirms that
learning is part of the method; dense full-covariance storage is
quadratic in inducing dimension. A Gaussian-conditioning derivation also
found inverse factors missing from the printed Appendix E Algorithm 2
transport equations. This is an apparent source inconsistency, not evidence
that the released implementation is defective. Generic recurrence is not an
open novelty gap, but complete-model equivalence to a neural KSKBL
architecture is not established. No K15, code, test, or experiment was created.
Phase 1 remains in progress, Phase 3 remains open, and Phases 4–6 remain
incomplete. Human review remains pending.

## Phase 2 follow-up — finite-horizon predictive-law dimension bound, 2026-12-05

Checked whether K14's finite-horizon cylinder-coordinate count is minimal
and whether truncation controls its full kernel value.
For the unrestricted family of laws on q-symbol words of length m, the law
space is \(\Delta_{q^m-1}\). A continuous exact encoder is injective; an
invariance-of-domain argument therefore requires \(H\geq q^m-1\) real
coordinates. The direct-sum cylinder feature stores \(\sum_{n=1}^m q^n\)
coordinates, but shorter-prefix blocks are marginals of the final length-m
law and are linearly dependent. This lower bound applies only to universal
exact law encoding. It is not an approximate-prediction bound, a recurrence
closure result, or a new theorem: it uses the same established topological
argument already recorded in `FIXED_STATE_CHARACTERISTICNESS.md` and
Alvarez (2026, Lemma 11). The omitted cylinder tail also gives the uniform
scalar-kernel bound \(0\leq K_{\gamma,m}-K_\gamma\leq\gamma2^{1-m}\); it
does not bound prediction risk or recursive-update error. Added these
derivations and cross-references to K14, the similarity audit, foundations,
originality register, PITFALLS P113–P114, provenance, and AI-use records. No
candidate, implementation, test, or experiment was added. K0–K14 remain
rejected; Phase 3 remains open and Phases 4–6 remain incomplete. Human review
remains pending.

## Phase 1–2 follow-up — KRA and associative-filter prior art, 2026-12-05

Inspected KRA's primary arXiv full text through its recurrence, kernel
identity, block computations, and reported experiment protocol. The update
separates its fixed-size primal storage from its exact dual query-to-key
regression function: it stores no explicit per-token key table, but fails
the repository's full function-level Keyless condition. Särkkä and
García-Fernández's 2019 preprint and 2021 journal paper establish the
associative Bayesian filtering and scan framework cited by KRA for Riccati
map composition. This is component-level prior art, not complete-model
equivalence.

No KSKBL candidate, code, test, benchmark, or experiment was added. KRA's
reported one-seed language-model and throughput results were not reproduced.
Phase 1 remains in progress; Phase 2 has no candidate admitted to the core;
Phase 3 remains open; Phases 4–6 remain incomplete. Human review remains
pending. See `KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`, `PRIOR_ART.md`,
and P115–P116 in `PITFALLS.md`.

The follow-up `FINITE_BIT_COPY_RISK.md` specifies a finite-state uniform-word
copy protocol and derives a tight total log-loss baseline when the state
count is a power of two. It is an elementary resource constraint and does
not define a kernel operator or an admitted candidate. The KRA dual-read
derivation was also corrected to state Gaussian noise, independence,
fixed-design, and initialization assumptions; see P117. No experiment or
implementation was added, and the phase statuses above are unchanged.

## Phase 2–3 follow-up — circular moments and exact copy baseline, 2026-12-05

K15 derives a circular latent-phase prediction task and its exact Fourier
moment update. A positive-definite phase kernel weights the moments, but
its positive weights are invertible coordinate scalings and do not supply a
load-bearing kernel transition. A pair of allowed priors shows that any
finite moment truncation is not exactly closed under the stated observation
update. Fourier circular filtering is established prior art. K15 is
rejected before core implementation; no experiment or originality claim
follows. See `candidates/K15/DERIVATION.md`.

The isolated script `research/diagnostics/circular_moment_witness.py` used
NumPy periodic quadrature to check the K15 counterexample for retained orders
2–8, including the next-bit probability distinction at order 2. It reported
a maximum absolute error of 1.24e-16. This verifies the finite numerical
identity only; it does not establish reachable-history nonclosure for a
single fixed initial law and does not test a KSKBL core. The full repository
suite was rerun after the script refactor: 68 passed in 2.43 seconds. The
separate copy witness checked 87,380 cases with maximum log-loss error
4.44e-16. Phases 4–6 remain incomplete.

The K15 derivation now states the exact finite-dimensional coordinate
conjugacy between its weighted kernel mean and raw Fourier-moment vector.
This proves the kernel weights do not change a specified update/readout map;
the unrestricted truncated update still does not exist by the prior-pair
counterexample. It does not address kernel-dependent metric objectives, which
K15 never defined. No candidate or core implementation was admitted.

A separate restricted-process derivation fixes a uniform prior over the
initial phase and
\(\omega=0\). It gives an exact count-statistic Bayesian predictor and
records that its integer state takes growing \(O(\log t)\) bits. This control
case narrows the scope of the arbitrary-prior nonclosure result; it provides
no kernel-based learning mechanism and changes no phase gate.
The expanded quadrature witness checked the count likelihood and predictive
ratio on 511 histories of lengths 0–8, with maximum discrepancy 3.55e-15.
This is numerical support for the algebraic control, not a KSKBL experiment.
The repository suite was rerun after this diagnostic extension: 68 passed in
3.38 seconds. It does not exercise either standalone diagnostic or an
accepted KSKBL core.

The copy resource baseline now gives an exact average log-loss optimum for
all integer state counts, with a modulo-state construction and a finite
exhaustive diagnostic. It excludes the public clock and exact arithmetic
workspace from the retained-state count. This is a standard information
theory application, not an accepted kernel or neural algorithm. Phases 4–6
remain incomplete; human review remains pending.

## Phase 2 follow-up — finite-feature Bayesian closure, 2026-12-05

Derived a scoped obstruction for exact updates of a finite vector of linear
expectations over every prior on a compact metrizable latent domain under a
positive continuous likelihood with infinite image. It covers linear updates
of unnormalized moments and arbitrary deterministic updates of normalized
moments. In either case, exact closure would require a finite feature span
invariant under likelihood multiplication, which is impossible because its
powers are linearly independent. The argument is elementary and is not
claimed as a new theorem. A proof audit replaced connectedness by the weaker
infinite-image condition; connectedness with nonconstant likelihood is only a
sufficient case. It does not cover general nonlinear state encoders,
restricted reachable families, latent transitions, or approximation.
The finite-image case is an exact partition-mass update control, not a KSKBL
candidate.
Classical finite-dimensional filtering sources were screened adversarially.
Sawitzki (1981) gives an earlier discrete-time exponential-family
characterization; Ferrante and Runggaldier (1990) give related necessary
conditions. Runggaldier and Spizzichino (2001) construct finite-dimensional
filter-conjugate families under selected model assumptions. The first two
full texts were unavailable; the 2001 text was inspected through a
non-publisher mirror. Exact theorem overlap remains unresolved.
No candidate or implementation was created. K0–K15 remain rejected; Phase 3
is still open, Phases 4–6 remain incomplete, and human review remains
pending. See `FINITE_FEATURE_BAYES_CLOSURE.md`, P120, and the source entries
in `PRIOR_ART.md`.

The existing pytest suite was rerun on 2026-12-05 and reported 68 passed in
4.96 seconds. It does not exercise K15, the standalone copy witness, or an
accepted KSKBL core; it does not close Phase 5.

## Phase 1 follow-up — Barndorff-Nielsen–Pedersen sufficiency theory, 2026-12-05

Added the 1968 Fisher–Darmois–Koopman–Pitman-type sufficient-data-reduction
results to the finite-filter literature audit. The paper concerns continuous
low-dimensional sufficient statistics of fixed-size IID samples and
exponential-family restrictions. It is adjacent to the all-priors Bayesian
moment-closure constraint, with different state objects and quantifiers.
The publisher PDF is scanned; theorem scope was checked in an OCR-indexed
reproduction and bibliographic metadata against the publisher. This improves
the scoped prior-art record but does not resolve the wider literature search
or admit a candidate. Phases 4–6 remain incomplete.

## Phase 2 follow-up — finite observation-likelihood family, 2026-12-05

Extended the fixed-likelihood multiplication-invariance constraint to a
finite alphabet of observations. For exact normalized moment updates over
all priors, every observation likelihood must leave the feature space
invariant, except for the vacuous constant-only state. An infinite-image
likelihood makes this impossible in finite dimension. If the joint likelihood
profile has finite image, profile-cell masses provide a minimal exact state
for the observation-likelihood quotient, but do not recover arbitrary latent
targets. This is an elementary corollary, not a new filtering result or a
KSKBL candidate. The related finite-dimensional-filter literature remains
close prior art. No code or experiment was added; Phases 4–6 remain
incomplete.

## Phase 1 follow-up — orthogonal-polynomial and moment filters, 2026-12-05

Screened recursive moment filtering, polynomial-chaos coefficient filtering,
polynomial-chaos Bayesian updates, and spectral likelihood expansions. These
sources occupy the generic finite-moment/PCE filtering components, but no
complete KSKBL candidate exists for full-model equivalence analysis. A
finite-degree polynomial kernel is a finite polynomial-moment representation;
adding an orthogonal basis or kernel Gram matrix alone does not establish a
distinct causal learner. `research/MOMENT_FILTER_PRIOR_ART_SCREEN.md` records
the equations, sources, comparison limits, and full-text access constraints.
No K16 was opened and no candidate status changed. Phases 2–3 remain open;
Phases 4–6 remain incomplete.

## Phase 1 follow-up — canonical recurrent realization, 2026-12-05

Reviewed Grigoryeva and Ortega's canonical realization and RKHS readout
construction. Under input forgetting, continuation-equivalent histories form
a canonical causal state; a supplied state-space model can be reduced by
reachable-state restriction and a Nerode quotient. The inner-product kernel
of an existing state map is established prior art for readout estimation, not
by itself a new causal transition. Canonical state dimension may be infinite,
and the representer expansion depends on training examples. No candidate was
opened; Phases 2–3 remain open and Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — stable kernel prediction, 2026-12-05

Screened Scandella, Bin, and Parisini's finite-lag kernel predictor with
stability constraints and van Waarde and Sepulchre's causal
operator-valued-kernel learning with nonexpansiveness and incremental
dissipativity conditions. These sources close off generic kernelized causal
prediction plus stability constraints as a novelty claim, without proving
complete-model equivalence to a KSKBL core that has not been specified.
Derived a scoped contraction-versus-recall estimate from the recurrence
Lipschitz inequality; it is a design constraint, not a new theorem or
candidate. No K16 was opened. No code, tests, or experiments were added.
Phase 1 remains targeted and non-exhaustive, Phase 3 remains open, and
Phases 4–6 remain incomplete. Human originality review remains pending.

## Phase 1 follow-up — direct kernel learning on histories, 2026-12-05

The source audit found closer prior art than generic stable kernel
identification: Huo, Chaffey, and Sepulchre learn the causal
past-to-present memory functional directly with a positive-definite kernel
on a fading-memory Hilbert space of histories, regularized RKHS readout, and
incremental small-gain constraints. This directly occupies the broad
kernel-based keyless sequence-readout mechanism family. Its representer
expansion depends on training histories and it has no fixed-size recurrent
state or support-independent streaming cost. Boyd–Chua finite-window
approximations and Bainier et al.'s state-space fading-memory results further
constrain any fading-memory candidate. No K16 was opened. No code, tests, or
experiments were added. Phase 1 remains targeted and non-exhaustive; Phase 3
has no admitted candidate and Phases 4–6 remain incomplete. Human review is
pending.

## Phase 1–2 follow-up — decay-aware recurrent-state quantization, 2026-12-05

Inspected the primary arXiv v2 for DAMP's GDN/KDA state recurrence, local
quantization residual, unrolled error identity, finite-horizon channel score,
and mixed-precision implementation. Independently derived
\(\Delta_t=A_t\Delta_{t-1}+R_t\) and the resulting sum of propagated
residuals. Under normalized keys, \(0<\beta_t<1\), and diagonal decays with
operator norm at most one, derived the standard bound
\(\|\Delta_t\|_F\leq\sum_i\|R_i\|_F\). DAMP's score ignores the full
rank-one channel coupling and is an empirical heuristic, not this bound.
GDN/KDA use query-to-key reads and do not pass the project's Keyless gate.
Added `RECURRENT_STATE_QUANTIZATION_PRIOR_ART_SCREEN.md` and P190, with
cross-references in the prior-art, similarity, originality, and design-space
records. No candidate, implementation, test, or experiment was added; no
reported result was reproduced. K0–K18 remain rejected, no K19 is open, and
Phases 4–6 remain incomplete. Human review is pending.

## Phase 1 follow-up — input-conditioned recursive sequence kernel, 2026-12-05

Screened Wang's 2026 arXiv preprint, which derives a positive-definite
paired-history kernel with scalar update
\(\kappa_t=b(u_t,v_t)+a(u_t,v_t)\kappa_{t-1}\) under a fixed-writer,
independent-Haar-reservoir limit. The paper gives \(O(L)\) evaluation per
history pair and an \(O(D^{-1})\) fixed-length RMS finite-dimension error
with length-dependent constants. This closes off the generic
input-conditioned scalar kernel recurrence and retention/injection
decomposition as novelty claims. It does not provide full-model equivalence
to a KSKBL neural layer. No candidate, code, tests, or experiments were
added. Phase 1 remains non-exhaustive; Phases 3–6 remain incomplete.

## Phase 1 follow-up — kernel gamma filters and RKHS recursions, 2026-12-05

Screened Camps-Valls et al.'s primary 2009 kernel gamma-filter paper at the
equation level. It defines a fixed multi-tap IIR memory state, kernel-SVM
readout over filtered histories, and composite sum, product, and cross-scale
kernels. This is direct prior art for multiscale causal state plus kernel
learning. Inspected the author-posted full text for Tuia et al.'s 2011 RKHS
gamma-filter and per-tap Gram recurrence, and the full 2017 EUSIPCO paper
that corrects a missing summation in Tuia et al.'s 2014 journal equation
and adaptively combines those temporal kernels in batch and online settings.
I independently unrolled the state under zero prehistory and derived the
corrected Gram identity. I also reconciled the compact 2011 Eq. (9) with the
2017 split-sum form using Gram symmetry, `m >= n`, and zero prehistory. Each
tap Gram is positive semidefinite by the feature-map norm. Unconstrained
stacking weights do not guarantee one
composite Mercer kernel. These findings rule out those generic mechanism
families as novelty claims. They do not establish full-model equivalence to
an unspecified KSKBL neural core. The 2014 journal follow-up remains
abstract-level only; its claim of
dot-product recursion without a training dataset is a possible fixed-memory
overlap, but its learned state and readout remain unspecified. Also
distinguished recursive RKHS interpolation kernels from temporal sequence
recurrences and recorded the finite-tap versus numeric-state distinction.
No K16 was opened. No code, tests, or experiments were added. Phase 1 remains
non-exhaustive, Phase 3 has no admitted candidate, and Phases 4–6 remain
incomplete. See `KERNEL_GAMMA_FILTER_SCREEN.md`.

## Regression check after finite-rank screen — 2026-12-05

The command `.venv\Scripts\python.exe -m pytest -q` reported 68 passed in
3.07 seconds on Python 3.14.7 and PyTorch 2.15.0+cpu under Windows 11. This
run checked existing diagnostic code and research regressions after
documentation updates. It does not verify the Hankel-rank derivation, an
admitted KSKBL core, or learning capability. Phases 5 and 6 remain
incomplete.

## Phase 1 follow-up — kernelized LPV identification, 2026-12-05

The prior-art screen now covers kernelized LPV/bilinear subspace
identification. The screened method uses sample-indexed Gram matrices to
recover a finite-dimensional affine-scheduled state-space model, then uses
that model for inference. This closes generic novelty claims around
kernel-assisted LPV identification, but does not establish equivalence to a
KSKBL kernel that materially participates in inference. No candidate or code
was added. Phase 3 remains open and Phases 4–6 remain incomplete. See
KERNEL_LPV_SUBSPACE_PRIOR_ART_SCREEN.md.

## Phase 1 follow-up — prefix-scan terminology, 2026-12-05

Re-read Yau et al.'s primary ICLR 2026 full text at Definition 2.1. Their
term “state kernel” names the state-transition map, not a positive-definite
Mercer kernel. Recorded the distinction in the prior-art table, design
space, PSM screen, and P137. This refines terminology and screening scope;
it does not create a KSKBL candidate or show that PSMs supply the required
sequence kernel. No code or tests were added. Phase 3 remains open and
Phases 4–6 remain incomplete. See `PREFIX_SCAN_SCREEN.md`.

## Phase 1 follow-up — kernel recurrent systems and KRTRL, 2026-12-05

Screened Zhu's 2013 KRS/KRTRL dissertation appendix at equation level. The
product-RKHS transition makes a positive-definite kernel operative in the causal
recurrent update, while the representer expansion and KRTRL sensitivities grow
with the support count. This is direct mechanism-family prior art and rules out
generic kernelized recurrent transitions and online recurrent-gradient learning
as stand-alone novelty claims. The current query-to-support read is not a clear
pass under the project's strict Keyless criterion; no Transformer equivalence is
asserted. There is no complete-model comparison to an admitted KSKBL core. No
candidate or code was added. Phase 3 remains open; Phases 4–6 remain incomplete.
See research/KERNEL_RTRL_PRIOR_ART_SCREEN.md and P140.

## Phase 1 follow-up — KeRNL temporal eligibility learning, 2026-12-05

Screened KeRNL (Roth et al., ICLR 2019) and its equation-level treatment by
Marschall et al. (JMLR 2020). KeRNL uses an exponential lag filter in an
eligibility trace to approximate recurrent gradients. The lag filter is not
specified as a symmetric positive-definite sequence kernel and does not affect
the inference-time RNN. The work is adjacent prior art for online RNN learning
and fixed-in-stream gradient state, not complete-model equivalence to a KSKBL
core. No candidate or code was added; no experiments were reproduced. Phase 3
remains open and Phases 4–6 remain incomplete. See KERNL_PRIOR_ART_SCREEN.md and
P141.

## Phase 1 follow-up — orthogonal fixed-slot memory updates, 2026-12-05

Screened Karami, Pascanu, and Mirrokni's Lattice arXiv v2 at equation level.
Its normalized-column reconstruction loss produces a per-slot tangent
projection update; its state compresses key-value memory and is read with a
query/retrieval vector. This is prior art against novelty claims for
orthogonal residual writes and fixed-slot online reconstruction updates. The
projector is orthogonal to one slot vector, not generally to the span of all
slots. Lattice is not a strict Keyless, kernel-based inference mechanism under
the project's definition, and no complete-model equivalence to a KSKBL core
is asserted. No candidate, code, test, or experiment was added. Phase 3
remains open; Phases 4–6 remain incomplete. See
`ORTHOGONAL_STATE_RECURRENCE_PRIOR_ART_SCREEN.md` and P142.

## Phase 1 follow-up — Dynamical Kernel Attention, 2026-12-05

Screened Racioppo's arXiv v2 full text at equation level. DKA derives
query/key attention and value updates from a stationary linear SDE and proves
a parameterized per-head cache-eviction bound under stated stability,
bounded-value, and lag-occupancy conditions. Its implementation retains
Q/K/V, query-to-token-key reads, and pairwise sequence interactions; the
theorem bounds a truncated attention cache and does not establish a Keyless
recurrent summary. The displayed score is not specified as a PSD Mercer
kernel on histories. No KSKBL candidate, code, test, or experiment was added.
Phase 3 remains open and Phases 4–6 remain incomplete. See
`DYNAMICAL_KERNEL_ATTENTION_PRIOR_ART_SCREEN.md` and P143.

## Phase 1 follow-up — Algebraically Periodic RNN Cells, 2026-12-05

Screened Yotov's publisher full text. AP-D/AP-Q are fixed-width RNN
recurrences whose recurrent matrix obeys W^k = I; AP-Q uses orthogonal
conjugation and preserves orthogonality and unit spectral norm for an
orthogonal base. This is prior art for finite-order recurrent operators and
invariant-preserving parameterizations. The source's “kernel” is a matrix
operator, not a PSD Mercer kernel on sequences. The recurrence is operationally
Keyless but does not pass KSKBL's independent Kernel-Based gate. No KSKBL
candidate, code, test, or experiment was added. Phase 3 remains open and
Phases 4–6 remain incomplete. See
`ALGEBRAICALLY_PERIODIC_RNN_PRIOR_ART_SCREEN.md` and P144.

## Phase 1/2 follow-up — Constant-memory linear attention, 2026-12-05

Screened Liu, Du, and Eriksson's 2026 article at equation level. Its
fixed-size feature state unrolls to a decayed query-to-historical-key read,
so it is established linear attention and does not pass the project's strict
Keyless criterion. The paper's stated LayerNorm(softplus(Wx)) map does not
guarantee nonnegative final features under standard centered LayerNorm; a
two-coordinate reversal yields a negative feature inner product while
preserving Gram PSD. Epsilon clamping does not restore positive normalized
attention weights in that case. A small NumPy calculation verified the
two-coordinate sign example and positive-semidefinite Gram spectrum; the
source's experiments were not reproduced. No KSKBL candidate, core code,
test suite, or learning experiment was added. Phase 3 remains open and
Phases 4–6 remain incomplete. See
`CONSTANT_MEMORY_LINEAR_ATTENTION_SCREEN.md` and P145.

## Phase 1 follow-up — Hit-and-run random-feature dynamical maps, 2026-12-05

Screened Mandal and Gottwald (2025) at equation level. The method fits a
one-step Markov state-to-next-state or tendency map with data-informed fixed
tanh features and ridge regression, with separately fitted depth and spatial
localization. Repeatedly applying the map does not introduce a separate
learned history state for arbitrary inputs. The finite feature map induces a
PSD kernel on physical states, not a demonstrated sequence-history kernel.
The source's experiments were not reproduced. No KSKBL candidate, code, test,
or experiment was added. Phase 1 remains in progress; Phase 3 remains open;
Phases 4–6 remain incomplete. See
`HIT_AND_RUN_RANDOM_FEATURE_MAP_PRIOR_ART_SCREEN.md` and P146.

## Phase 1/2 follow-up — RNN NTK limits on ergodic data, 2026-12-05

Reviewed the official arXiv v4 model, online-training setup, Theorem 3.3,
and limiting kernel equation. The paper's NTK bilinear form governs an
infinite-width training limit; the forward sequence state remains an RNN
recurrence. Recorded it as partial mathematical component prior art and
added P147 to prevent conflating training kernels with inference-time
sequence-kernel operators. No candidate, core code, test, benchmark, or
experiment was added. Phase 1 remains in progress, Phase 3 remains open,
and Phases 4–6 remain incomplete. See
`RNN_NTK_ERGODIC_DATA_PRIOR_ART_SCREEN.md`.

## Phase 1/2 follow-up — Tensor-power recurrent models, 2026-12-05

Screened Qiu et al.'s AISTATS 2021 paper at equation level. Its degree-two
tensor-power recurrence contains K3's and K13's displayed transitions as
coefficient-restricted quadratic maps after constant augmentation; it does
not provide their Mercer feature kernels or learning systems. Recorded this
as recurrence-component prior art and added P148 to scope the source's
global-Jacobian theorem. No candidate status changed; no code, tests, or
experiments were added. Phase 1 remains non-exhaustive, Phase 3 remains open,
and Phases 4–6 remain incomplete. See
`TENSOR_POWER_RNN_PRIOR_ART_SCREEN.md`.

## Phase 1–3 follow-up — K9 power-law forecast-risk prior art, 2026-12-05

The official arXiv v2 theorem by Song (arXiv:2610.08816v2) was checked
against K9's lag indexing. After shifting the zero-based K9 lag to the
one-based one-step forecast convention, the fixed power-law filter matches
the theorem's `j^(-alpha)` target for `alpha > 1`. The theorem gives a
state-count/forecast-risk rate only for its stable regular-spectrum stationary
prediction setting and finite-context linear-state class. It does not validate
K9's learned kernel or token cross-entropy objective, and the theorem and
experiments were not independently reproduced. K9 remains rejected before
core implementation; no code, test, or experiment was added. See
`candidates/K9/DERIVATION.md`, `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, and P150.

## Phase 1 follow-up — VORT mode-bank prior art and equation audit, 2026-12-05

Inspected the official arXiv v1 full text for Mlaiki's VORT. Its fixed-order
Grünwald–Letnikov SOE modes use the same one-step exponential recurrence as a
K9 mode when decay and write coefficients are matched. The GL lag coefficients
are not identical to K9's shifted algebraic weights, and VORT's full retrieval
uses query-key projections, so the finding is component overlap rather than
full-model equivalence or a Keyless candidate. Independently checked the
displayed beta/Laplace identity, lower-tail truncation estimate, log-change
quadrature coefficient, and Proposition 4.2 normalization. Each has a scoped
inconsistency as printed; no theorem or experiment result was reproduced.
Updated K9's prior-art records and added P151. No candidate, code,
test, or experiment was added. K9 remains rejected; Phases 4–6 remain
incomplete. See `VORT_PRIOR_ART_AUDIT.md`.

## Phase 1/2 follow-up — FRACTAL fractional-measure SSM audit, 2026-12-05

Reviewed Li et al.'s official arXiv v1 full text beyond the PMLR abstract.
FRACTAL is prior art for fractional-measure Jacobi/HiPPO state projections
and diagonal LTI SSM memory. Its unaugmented scalar filter intersects K9's
general fixed-readout exponential-mode family under matching rates and
coefficients, without implying full-model equivalence. The recurrent read is
operationally Keyless. The paper does not formulate a Mercer sequence-history
kernel as its learning mechanism; its finite projection coordinates admit a
feature-map interpretation, but this screen does not assign a formal
Kernel-Based eligibility verdict. The v1 matrix
derivation contains a main-text/appendix operator mismatch, a divergent
ordinary weighted Galerkin integral for alpha > 0, and an unsupported
polynomial-degree argument for triangularity. These issues are version-scoped
and do not show that a corrected regularized formulation is impossible. The
main-text ZOH input coefficient also has the opposite sign from Appendix H
Eq. (59) and direct integration; the implementation was not inspected. No
candidate or core code was added; K9 remains rejected, Phase 3 remains open,
and Phases 4–6 remain incomplete. Added `FRACTAL_PRIOR_ART_AUDIT.md` and P152.
An isolated standard-library diagnostic was executed: the n = k = 0 singular
term grows as the endpoint cutoff shrinks, and the scalar ZOH input
coefficients have opposite signs. The script does not inspect the authors'
code or reproduce their reported results.

## Phase 1–3 follow-up — K16 renewal-age kernel hazard, 2026-12-05

Started from next-event prediction for an intermittent binary sequence under
an explicit iid-interarrival renewal assumption. Derived the discrete
hazard, scalar age transition, and Bernoulli likelihood factorization; then
screened a Mercer-kernel weighted conditional event-rate estimator against
Türkmen et al.'s discrete renewal and self-modulating renewal framework,
Gámiz and Lindqvist's kernel-smoothed trend-renewal estimation, and Chen's
kernel-weighted survival-hazard estimator. The exact age-feature
specialization is not asserted to appear verbatim in any source, but its
defining state and estimator components are established. The kernel is
operative in the hazard prediction readout, but it yields no distinct
estimator or age transition; the task is limited to renewal events, and
direct support reads grow with the number of distinct ages. K16 is rejected
before implementation. An isolated standard-library diagnostic checked the hazard
likelihood identity to maximum absolute error 5.551115123125783e-17 and
matched the age trace for intervals (2, 4, 1); this is not a model test or
learning experiment. Added `candidates/K16/DERIVATION.md` and updated the
prior-art records. No model implementation, test suite, data, or learning
experiment was made. Phase 3 remains open, K0–K16 are rejected, and Phases
4–6 remain incomplete. Literature review is non-exhaustive; human review is
pending.

## Phase 1 follow-up — recursive and streaming hazard estimation, 2026-12-05

Added prior-art coverage for recursive kernel hazard estimation and
one-pass conditional-hazard inference. These methods constrain generic
recursive/streaming versions of K16 but are not asserted equivalent to a
token-level causal neural architecture. One-pass estimators may retain a
growing number of scalar summaries, so one-pass processing does not imply a
fixed-size recurrent state. K16 remains rejected; no candidate was opened,
and Phases 4–6 remain incomplete. See
`K16_STREAMING_HAZARD_PRIOR_ART_SCREEN.md` and P154.

## Phase 2 follow-up — Gaussian age-kernel feature rank, 2026-12-05

For the Gaussian kernel on distinct nonnegative integer ages, the new note
proves strict positive definiteness on every finite subset and therefore
unbounded feature-space rank over the unbounded age domain. On a capped age
domain, an exact per-age count table computes the kernel-smoothed ratio with
2(A_max+1) counter slots and O(A_max log(n+1)) bits after n observations;
prediction uses O(A_max) arithmetic operations under fixed-cost scalar
arithmetic. P156 records the counter-width caveat. This is a feature-map
boundary and an exact diagnostic representation, not a no-go theorem for arbitrary
nonlinear finite states and not a new KSKBL mechanism. K16 remains Rejected;
no candidate was opened, no code or model experiment was added, and Phases
4–6 remain incomplete. See
`K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md`, P155–P156, and the K16 records.

## Phase 2 follow-up — associative kernel-state composition boundary, 2026-12-05

No K17 was opened. A scoped exact-algebra audit derived the summary-monoid
conditions needed for a fixed-size associative scan of a specified recurrent
transition and proved degree doubling for one scalar quadratic RKM update.
The result excludes only a fixed-maximum-degree polynomial representation of
its composed maps; it is not a lower bound for all finite-dimensional or
finite-bit encodings. The prior-art review also records EWS, Volterra
signatures, RFSF, and RKM as direct mechanism-family constraints on broad
kernel/state/scan claims. No residual KSKBL capability or candidate was
established. A diagnostic script was added, but no KSKBL model code was added.
K0–K16 remain Rejected; Phase 2 and Phase 3 remain in progress, and Phases
4–6 remain incomplete. See
`ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md` and P157.

## Phase 1 follow-up — nonlinear parallel-training routes, 2026-12-05

Screened DEER and its stabilized variants, ParaRNN, GTF-DEER, and Parallel
Recursive LSTM. Lim et al. introduced DEER; Gonzalez et al. later analyzed
its scaling and stability. DEER and ParaRNN formulate nonlinear recurrence
evaluation as a whole-sequence nonlinear system and parallelize Newton
corrections through structured linear solves; this is not a fixed-size
summary of the original transition. GTF-DEER applies the method to
dynamical-system reconstruction.
Parallel Recursive LSTM uses a balanced tree and therefore defines different
composition semantics. These works do not provide the required KSKBL Mercer
kernel core, but block generic claims that nonlinear RNN training must be
sequential. Only the PR-LSTM abstract was inspected; no results were
reproduced. No candidate or core code was added. See
`NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md` and P158.

## Phase 1 follow-up — recurrent signature-RKHS representation, 2026-12-05

Inspected Fermanian et al.'s official NeurIPS 2021 paper. Under its stated
assumptions, a broad class of RNN outputs has a signature-RKHS representation
with an `O(1/T)` discretization bound. This blocks generic novelty claims
based on describing Keyless recurrence as a sequence-kernel method alone; it
does not supply an online fixed-size kernel state. No candidate, code, or
originality disposition changed. See
`RNN_SIGNATURE_RKHS_PRIOR_ART_SCREEN.md` and P159.

## Phase 2 follow-up — kernel operationality boundary, 2026-12-05

Proved the elementary but important degeneracy: every scalar prefix predictor
induces a rank-at-most-one PSD kernel, and every finite-dimensional state
induces an inner-product PSD kernel. This makes kernel existence alone
non-discriminating. Added an output-kernel edge case and a focused audit note
to the existing `FOUNDATIONS.md` admission contract, which requires an
explicit PSD sequence kernel to enter the causal state update or inference
read and checks for hidden query-to-past-item addressing. This is a project
constraint, not a novel theorem or candidate. No originality status changed;
K0–K16 remain Rejected, and Phases 4–6 remain incomplete. See
`KERNEL_OPERATIONALITY_GATE.md` and P160.

The full diagnostic suite was rerun on 2026-12-05 using
`.venv\Scripts\python.exe -m pytest -q`: 68 passed in 1.55 seconds on
Python 3.14.7, PyTorch 2.15.0+cpu, Windows 11, CPU execution (24 PyTorch CPU
threads; CUDA and XPU unavailable). The exact-integer polynomial diagnostic
reported degrees 1, 2, 4, 8, 16, 32, 64, 128, and 256 for 0–8 updates, each
with leading coefficient 1. These results validate existing regression and
diagnostic code only; they do not validate or train an accepted KSKBL core.
After the output-induced-kernel documentation update, the same suite was
rerun on the same environment: 68 passed in 1.62 seconds. This was a
documentation-only checkpoint; no core code changed.

## Phase 2 follow-up — affine prefix-feature closure recheck, 2026-12-05

A proposed finite-dimensional affine append law with a linear readout was
not opened as K17: constant-coordinate augmentation places this exact family
inside finite weighted-automaton realizations, with minimum linear state
dimension governed by Hankel rank under the recorded assumptions. The proof
and scope are already present in
`KERNEL_FEATURE_CLOSURE_CONSTRAINT.md` and
`FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md`. This does not classify nonlinear
or approximate mechanisms. No candidate, code, test, or experiment was
added; Phases 2–3 remain open and Phases 4–6 remain incomplete.

## Phase 2 follow-up — feature-coordinate conjugacy, 2026-12-05

Added an induction-based screening proposition: an injective feature map on
reachable states induces a conjugate recurrence with identical outputs, and
a non-injective map is an exact quotient only when readout and successor
features are constant on its fibers. This is a standard representation
argument, not a KSKBL contribution. It strengthens the kernel operationality
check but admits no candidate. See
`STATE_FEATURE_CONJUGACY_BOUNDARY.md` and P162. No implementation, tests, or
experiment were added; Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — sparse online Koopman operator learning, 2026-12-05

Inspected the latest accessible official arXiv v4 of Hou et al.'s
“Nonparametric Sparse Online Learning of the Koopman Operator.” The paper
learns a CME/Koopman operator from a single Markov trajectory by stochastic
operator gradient descent, representing iterates with a double RKHS support
expansion and projecting against a retained dictionary under an error
threshold. The kernel is operational, but the observation is a Markov
physical state and the adaptive support has no fixed capacity bound. This is
family-level prior art, not exact equivalence to an arbitrary KSKBL sequence
layer. No candidate or code was created; no tests, training runs, or
experiments were run. K0–K16 remain Rejected; Phase 1 remains in progress,
Phase 3 remains open, and Phases 4–6 remain incomplete. See
`KOOPMAN_SPARSE_ONLINE_PRIOR_ART_SCREEN.md` and P163.

## Phase 1 follow-up — history-space shift-append, 2026-12-05

Reviewed HS-FNO’s official arXiv v2 full text and documented its explicit
history segment, exact deterministic transport of known slices, learned
prediction of newly exposed slices, and scoped output-dimension saving.
This is direct prior art for finite-window shift-append, not an operative
Mercer sequence kernel or a fixed-size arbitrary-prefix learner. No
candidate, code, test, or experiment was added. K0–K16 remain Rejected;
Phase 1 is in progress, Phase 3 remains open, and Phases 4–6 remain
incomplete. Human review remains pending. See
`HISTORY_SPACE_SHIFT_APPEND_PRIOR_ART_SCREEN.md` and P164.

## Phase 1–2 follow-up — recurrent state migration bounds, 2026-12-05

Reviewed Qureshi’s arXiv v2 result on preserving information for later
affine recurrent-model replacement. The local-order theorem counts
continuous auxiliary real coordinates; its fixed-query finite-bit result
has separate assumptions. Neither automatically bounds fixed-model
finite-alphabet sequence prediction, and the source defines no Mercer
sequence kernel. No candidate or code was added; Phase 3 remains open and
Phases 4–6 remain incomplete. Human review remains pending. See
`REPLAY_FREE_STATE_MIGRATION_PRIOR_ART_SCREEN.md` and P165.

## Phase 1 follow-up — fixed-matrix associative recall — 2026-12-05

Inspected Larson's official arXiv v1 fixed-matrix associative-recall
preprint. Its DeltaNet variant uses key/value writes and query-conditioned
reads, so it is adjacent prior art rather than a Keyless sequence kernel.
The task is narrow and its 32 KiB figure excludes other inference memory. It
neither establishes a KSKBL capability nor contradicts K2's worst-case
packing result. No candidate was opened and no experiment was reproduced.
See FIXED_MATRIX_ASSOCIATIVE_RECALL_PRIOR_ART_SCREEN.md and P166.

Phase 1 remains in progress; Phase 3 remains open; Phases 4–6 remain
incomplete. K0–K16 remain rejected as KSKBL cores.

## Phase 1 access audit — weighted-automata sequence-kernel thesis — 2026-12-05

Located Bellaouar's 2018 doctoral thesis (HAL tel-01832502), which indexes a
chapter on GASWA and weighted-automaton intersection for sequence kernels.
The direct HAL document endpoint returned access denial, and the public
author-uploaded copy has corrupted text extraction. Indexed excerpts help
identify the source lineage but do not verify equations or proofs. The
weighted-automata screen therefore remains mechanism-family-level, with
full-text and human review still open. No candidate or code was added; Phase
3 remains open and Phases 4–6 remain incomplete. See
WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md and P167.

## Phase 1 access follow-up — KAPS journal record — 2026-12-05

A publisher-indexed PDF record for Li and Príncipe's 2026 KAPS journal paper
exposes additional method prose: iSPEED uses rank-one Gram-eigensystem
updates while transferring filter coefficients across basis changes;
siSPEED applies a novelty criterion to a compact dictionary; the paper also
describes an exact eigensystem update and a finite-data LMS well-posedness
result. The PDF itself could not be opened in the available reader, so no
equations, proof, experiments, or implementation were verified. This
strengthens the mechanism-level prior-art boundary for adaptive RKHS
subspaces and online kernel filtering but does not establish equivalence to
a general KSKBL sequence layer. The authors' 2025 arXiv paper remains the
only KAPS-related source in this audit inspected equation by equation. No
candidate or code was added; K0–K16 remain rejected, Phase 3 remains open,
and Phases 4–6 remain incomplete. See PRIOR_ART.md,
KAPS_TRANSFER_AUDIT.md, and P41.

## Phase 1–2 follow-up — recurrent process composition semantics — 2026-12-05

Inspected the final TMLR/OpenReview text of Hu's Proc-to-Spec paper,
including its temporal graph update, definition of process morphisms, and
Theorems 1–2 on recurrent-model non-functoriality. Derived the standard
free-observation-word representation of any deterministic recurrence:
per-observation transition maps compose associatively, the empty word maps
to identity, and concatenation maps to function composition. The paper's
countercomparison uses an endpoint-only direct update versus a multi-step
observed path; it therefore establishes failure to factor through the
source's state-pair category, which identifies the direct endpoint arrow
with the composite path. It does not establish
generic non-functoriality of recurrent sequence learners. This is a
mathematical boundary, not a KSKBL candidate. No code or tests were added;
K0–K16 remain rejected and Phases 4–6 remain incomplete. See
FUNCTORIAL_PROCESS_SEQUENCE_AUDIT.md and P168.
## Phase 1 prior-art screen — KMED-PrO — 2026-12-05

Inspected Wang, Nüsken, and Oates' full arXiv v1 for PrO filtering via
kernel mean embedding dynamics and traced its update to Wang and Nüsken's
2024 KME-dynamics and Maurais and Marzouk's 2024 KFR flow. The 2024 works
already use RKHS kernel-gradient particle transport; the 2026 paper adapts
it to a PrO filtering homotopy. This narrows broad claims to kernel-driven
streaming state updates. These latent-state filtering mechanisms do not
establish a token-history sequence kernel or a neural next-token learner.
No candidate was opened; K0–K16 remain rejected, Phase 3 remains open, and
Phases 4–6 remain incomplete. See
PRO_FILTERING_KMED_PRIOR_ART_SCREEN.md and P171.

## Phase 1–2 follow-up — finite-state prediction boundary — 2026-12-05

Reviewed Cifuentes et al.'s arXiv v1 predictor definitions and finite-prefix
result. Its prediction-game results use individual binary sequences and
0–1 miss rate; they do not establish a stationary-ergodic prequential
log-loss result for exact-real neural state. Independently scoped a
state-cardinality-only comparison and proved the elementary inclusion of
finite-encoded kernel predictors in the unrestricted finite-state class.
This is not a candidate or KSKBL theorem and does not address compute,
description length, or sample efficiency. No code, tests, or experiments
were added or run. K0–K16 remain rejected; Phases 1–2 remain in progress,
Phase 3 remains open, and Phases 4–6 remain incomplete. See
`FINITE_STATE_KERNEL_PREDICTION_PROBLEM_SCREEN.md` and P172.

## Phase 1–2 follow-up — computable universal prediction boundary — 2026-12-05

Inspected Leshem's arXiv v1 definitions and Theorem IV.3 for an uncovered
universal-prediction boundary. The source proves a computable
primitive-recursive-expert mixture with explicit sublinear regret under
individual-sequence zero-one loss, but uses an increasing active expert set
and supplies no fixed-state or bounded-compute guarantee. Its stationary-
ergodic result is scoped to computable binary laws and Martin-Löf random
realizations; no log-loss extension was derived. This constrains universal
claims and candidate task scope, but defines no kernel mechanism. No K17,
code, tests, or experiments were added. K0–K16 remain rejected; Phases 1–2
remain in progress, Phase 3 remains open, and Phases 4–6 remain incomplete.
See `PRIMITIVE_RECURSIVE_SUPERPREDICTOR_PRIOR_ART_SCREEN.md` and P173.

## Phase 1–3 follow-up — K17 RKHS projection transition — 2026-12-05

Derived a causal RKHS rank-one projection update from bounded-state and
order-sensitivity requirements, then compared it with primary sources. Its
finite-feature recurrence is a generalized Householder update: DeltaProduct
contains this one-factor transition, and SRM uses the same equation on a
separate tracking vector. The exact RKHS expansion may require growing
support. No distinct task capability, fixed-size exact realization, or
kernel-specific learning rule was established. K17 is Rejected before
implementation; no code, tests, or experiments were made. Added three
targeted prior-art screens and P174–P175. K0–K17 remain rejected; Phase 3
remains open, and Phases 4–6 remain incomplete. See
`candidates/K17/DERIVATION.md`.

## Phase 1 follow-up — adaptive kernel dictionary centers — 2026-12-05

Inspected Saide et al.'s publisher record and author-hosted full paper,
including the center-gradient and coherence-constrained update in Eqs. 5–9.
This is direct component prior art for moving kernel support centers in
online supervised filters. It does not define a KSKBL-style recurrent
history state, and no full-model equivalence to K8, K17, or an unspecified
KSKBL learner is claimed. The source's filtering results were not
reproduced. No candidate, code, tests, or experiments were added; K0–K17
remain rejected, Phase 3 remains open, and Phases 4–6 remain incomplete.
See `KERNEL_DICTIONARY_ADAPTATION_PRIOR_ART_SCREEN.md` and P181.

## Phase 1 follow-up — finite-state and primal QRC feature realizations, 2026-12-05

Reopened the supplementary equations of Wang's arXiv:2610.34430v1 after
noticing that the first screen characterized only the dual scalar-kernel
readout. Eq. S2.1 gives the exact finite-device update
\(M_t=V[J_{u_t}+\Psi_{u_t}(M_{t-1})]V^\dagger\), whose centered Hermitian
state has at most \(D^2-1\) real coordinates; Eqs. S4.3–S4.4 give its linear
readout, and Sec. S5 reports finite-feature primal solvers. Therefore the
paper does provide a fixed-size, support-independent finite-reservoir
predictor after fitting. Its state Gram is the inference-time kernel and its
update has no token-addressed query-key retrieval, so it meets the broad
repository criteria for Keyless Sequence Kernel-Based Learning. Separately,
Eq. S4.2 yields feature width
\(p_t=r_b+r_ap_{t-1}\); with the reported generic ranks \((2,3)\),
\(p_t=3^t-1\) (6,560 at length eight), which is finite at fixed length but
not bounded as length grows. Corrected `STABLE_KERNEL_SEQUENCE_SCREEN.md`,
`PRIOR_ART.md`, `FOUNDATIONS.md`, `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`, and
P127; added P189 to record the audit pitfall. This is a prior-art scope
correction, not a new candidate or equivalence claim. No source code was
copied, and no experiment was reproduced. K0–K18 remain rejected; Phase 3
has no admitted candidate and Phases 4–6 remain incomplete. Human review is
pending.

## Phase 1 follow-up — contracting recurrent observers — 2026-12-05

Reviewed Andrieu et al.'s full arXiv v1 PDF for a recently posted result on
recurrent state stability and observability. Under differential
observability, sufficient latent dimension, input-to-dynamics injectivity,
and a local filter-rank condition, the paper proves that a contracting
observation-driven latent flow has an injective state-to-latent map; it also
derives an Euler residual-RNN implementation and a sampling condition.
Independently checked that this does not contradict P125: the observer's
contraction compares latent trajectories under the same observation path,
whereas P125's recall bound compares states under a shared arbitrary input
suffix. Distinct physical states generally produce distinct observations.
The source is deterministic observer theory, not an operative PSD sequence
kernel or a generic sequence-learning algorithm. No K19 was opened, no
candidate or core code was added, and no test or experiment was run. K0–K18
remain rejected; Phase 3 has no admitted candidate; Phases 4–6 remain
incomplete. Added P194 and
`CONTRACTING_RNN_OBSERVER_PRIOR_ART_SCREEN.md`; human review is pending.

## Phase 1 follow-up — kernel KKL observer prior art — 2026-12-05

Reviewed Tang's full arXiv:2509.20596v2 HTML for its KKL recurrence,
injectivity result, Koopman/RKHS connection, kernel ridge objective, and
inference-time readout. The recurrence gives a fixed-dimensional causal
prefix state. Composing the state-space Mercer kernel with this causal map
induces a PSD kernel on observed prefixes; the source does not name this
pullback a sequence kernel. Its support set stores training observer states
and physical-state targets and is separate from current-stream history
memory. At order one, its scalar recurrence matches K0 after an invertible
state rescaling; this is not full-model equivalence because its readout is
KRR state estimation. This establishes broad mechanism-family prior art but not a generic
sequence predictor. This screen does not decide equivalence to any
individual K0–K18 candidate. No K19 was
opened, no implementation or test was added, and the source's Lorenz results
were not reproduced. Added P195 and
`KERNEL_KKL_OBSERVER_PRIOR_ART_SCREEN.md`. Phase 3 has no admitted candidate;
Phases 4–6 remain incomplete. Human review is pending.
