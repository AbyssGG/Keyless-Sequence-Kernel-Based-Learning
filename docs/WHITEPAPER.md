# KSKBL: Research status and evaluated prototypes

**Public research whitepaper**

| Field | Value |
| --- | --- |
| Developed by | Isvik-Team |
| Version | 1.0 research draft |
| Date | 2026-12-07 |
| Status | Research report; not peer reviewed; included in the archived v0.0.1 software snapshot |
| Software snapshot DOI | [10.5281/zenodo.24899866](https://doi.org/10.5281/zenodo.24899866) |

This document uses concise, evidence-led research writing. It does not imply
an affiliation with Google or any other research organization.

## Abstract

Keyless Sequence Kernel-Based Learning (KSKBL) is a research project studying
causal sequence computation under two project-defined constraints: a
positive-definite kernel on ordered histories must affect inference-time
state formation, updating, or prediction; and the model must not retrieve
stored historical token values through query-addressed lookup. This report
summarizes the mathematical audit, attributed PyTorch prototypes, synthetic
experiments, hardware checks, and open limits recorded through 2026-12-07.
The current evidence includes full suites on a central processing unit (CPU),
one NVIDIA graphics processing unit (GPU) using Compute Unified Device
Architecture (CUDA), and scoped testing on Intel XPU.

The review rejected K0–K18 as distinct KSKBL core contributions. The
repository nevertheless contains runnable sequence-classification prototypes
based on established truncated-signature features and attributed
log-signature and TensorSketch variants. These implementations demonstrate
specific mathematical and software properties, not a new accepted
architecture. Synthetic tasks show that some feature maps can learn narrow
order-dependent rules. The measured comparisons do not show a general quality
or speed advantage; on the variable-length order task, the compact gated
recurrent unit (GRU) was faster than the signature-feature classifiers. CPU
and one NVIDIA CUDA device have broad test coverage, while Intel XPU
verification covers only the truncated-signature core. The prior-art search
is targeted rather than exhaustive, and human originality review remains
pending.

At the project level, Isvik-Team presents KSKBL as a research-framing
contribution: a sustained investigation of causal sequence learning under a
kernel-based history-organization objective and an explicit exclusion of
query-addressed retrieval, supported by documented mathematical screening,
attribution, reproducibility records, and negative results. This is a
project-level contribution claim. It does not assert global priority for the
research question or originality of a distinct core algorithm.

## Executive summary

| Question | Current finding |
| --- | --- |
| What is the project-level contribution? | A defined research framing and auditable process for studying kernel-based causal sequence learning under a no-query-addressed-retrieval constraint. This does not establish global priority or a novel core algorithm. |
| Is there an accepted KSKBL core? | No. No candidate has passed review as a distinct core mechanism. |
| What can be run? | Native PyTorch sequence classifiers using truncated path-signature features and attributed variants. |
| What do the experiments show? | Narrow synthetic-task results only. They do not establish general learning ability or superiority. |
| What do the hardware checks show? | CPU and one NVIDIA CUDA device have broad suite results. XPU validation is limited to one core path. |
| What remains unresolved? | Broader prior-art coverage, stronger tasks, optimized and compute-matched baselines, cross-device evaluation, and human review. |

The repository preserves the derivations, failed candidates, raw results,
test gaps, and source provenance. Use the [repository and research index](INDEX.md)
for navigation and the [research log](../research/RESEARCH_LOG.md) for the
chronological record.

## 1. Introduction

KSKBL investigates whether causal sequence models can organize information
from an ordered prefix in a compact state, use a sequence kernel as part of
inference, and avoid query-addressed retrieval of stored token contents. The
project also studies memory use, numerical behavior, streaming execution, and
hardware portability.

These are research questions, not achieved properties of an accepted KSKBL
architecture. The current code evaluates established feature constructions
and project-specific adaptations. The project does not currently provide a
language model or a general-purpose sequence-generation model.

This report has four purposes:

1. Define the project’s working mathematical admission criteria.
2. Explain the implemented feature-map baseline and its computational cost.
3. Summarize reproducible evidence without extending claims beyond the
   measured tasks and devices.
4. Make rejected ideas, attribution boundaries, and open validation work
   visible to public readers.

## 2. Problem statement and working definitions

Let $X_t$ take values in an observation space $\mathcal{X}$, and let
$H_t=(X_1,\ldots,X_t)$ be the ordered history through step $t$. A causal
output $Y_t$ must be a function of $H_t$ only. For stochastic prediction,
this means $Y_t$ is measurable with respect to
$\mathcal{F}_t=\sigma(X_1,\ldots,X_t)$. A task is sequence-sensitive when
permuting the same observations can change the correct output.

The terms below are project-specific audit definitions. They are not claims
that the concepts or definitions are new.

### 2.1 Keyless

For this project, a mechanism is operationally keyless when inference does not
retrieve historical token values by scoring the current input against
token-indexed addresses or keys. This definition is broader than “remove the
Key projection” and does not, by itself, imply originality. Existing
address-free recurrences and kernel sequence models remain relevant prior art.

### 2.2 Sequence

A sequence is an ordered history. The model must preserve order whenever the
task depends on order. A permutation-invariant terminal summary is suitable
only for tasks whose target is also permutation invariant.

### 2.3 Kernel-based

A kernel $k: \mathcal{U}\times\mathcal{U}\to\mathbb{R}$ must be symmetric
and positive semidefinite on its stated domain. Equivalently, the model may
use an explicit feature map $\phi$ for which
$k(u,v)=\langle\phi(u),\phi(v)\rangle$. For a KSKBL core, this kernel or
feature map must materially determine inference-time history-state
formation, state updating, or prediction readout. A kernel used only in a
training loss or post-hoc analysis does not meet this criterion.

### 2.4 Learning

The implemented learner fits task parameters from data through a specified
objective. Merely assigning a kernel to an already-defined recurrent state
after the fact does not make the inference mechanism kernel-based.

The full audit contract, including domain, causality, and kernel-scope
boundaries, is in [Working mathematical definition](../research/FOUNDATIONS.md).

## 3. Research objectives and constraints

The project studies causal sequence models with compact recurrent state,
streaming and chunked execution, automatic differentiation, and low
sequence-interaction cost. It also aims to support parallel training and
common accelerators through native PyTorch operations.

These objectives are evaluated separately. Linear arithmetic in sequence
length does not establish low latency. A fixed-size state does not establish
adequate information capacity. Removing an attention matrix does not establish
useful learning ability. The research records therefore distinguish:

- Mathematical properties proved from the update rule.
- Correctness properties checked in code.
- Learning results measured on specified datasets.
- Performance measured under a stated device and protocol.
- Originality conclusions limited to the reviewed sources.

The project’s core implementation policy is native PyTorch, Intel-first
validation, and hardware-agnostic mathematics. No CUDA-only extension is
required by the current feature baseline.

## 4. Candidate review and attribution

The candidate ledger currently has no distinct KSKBL core proposal. The
disposition is intentionally separate from whether a diagnostic or
attributed method is useful to implement.

| Work | Current status | Scope of the finding |
| --- | --- | --- |
| K0–K18 | Rejected as distinct KSKBL cores | Candidate-specific derivations and prior-art comparisons are preserved under [research](../research/ORIGINALITY.md). The finding does not mean every candidate is mathematically identical to every cited method. |
| K0 | Rejected; retained as a diagnostic | Its constant-decay recurrence is exactly a diagonal linear time-invariant state-space recurrence and is related by state rescaling to simple exponential smoothing. |
| K13 / truncated signature | Attributed baseline | The path-signature feature map and its update are established mathematics. It is implemented to study correctness and task behavior, not claimed as an original KSKBL mechanism. |
| E1 / log-signature | Attributed adaptation | Uses established depth-two log-signature coordinates. Its compact coordinates change the explicit feature inner product and linear readout class; no originality claim is made. |
| E2 / selective TensorSketch | Attributed adaptation; potential overlap | Allocates sketching to selected signature components. TensorSketch and projected signature features are prior art. The project result is a scoped implementation and task comparison. |
| E3 / CountSketch readout | Experimental variant; potential overlap | Sketches the top-level readout features. It still computes the dense signature state, so it does not establish state-memory or core-compute reduction. |
| E4 / recursive TensorSketch state | Experimental adaptation; potential overlap | Recursively maintains a sketched higher-order signature representation. Recursive TensorSketch signature features have prior art; E4 is not admitted as a distinct core. |

The audit is targeted, not exhaustive. It searches for equation-level
matches, special cases, parameter and state reparameterizations, and
computation-graph equivalence. A “distinct candidate” would indicate a
scoped finding in the reviewed material, not proof of global novelty. The
[originality ledger](../research/ORIGINALITY.md), [similarity audit](../research/SIMILARITY_AUDIT.md),
and [prior-art register](../research/PRIOR_ART.md) contain the detailed
candidate records.

## 5. Related work

The project sits among several established lines of sequence research:

- Self-attention models form query-conditioned interactions among sequence
  positions [1].
- Linear-attention and state-space approaches reorganize sequence
  computation into recurrent or structured operators [2, 3, 4].
- Average aggregation, recurrent gating, and selective state updates provide
  established fixed-state or near-linear sequence mechanisms [5, 9, 11].
- Path signatures and signature kernels provide order-sensitive feature
  constructions for sequentially ordered data [6, 7].
- Recurrent signature learning is direct prior art for learned recurrent
  sequence-kernel models [8].
- TensorSketch and related random-feature methods provide established
  approximations to polynomial feature maps [10]. The recursive
  TensorSketch-signature construction used by E4 has direct prior art in
  KSig [12].

These families are not interchangeable, and a family-level resemblance does
not establish complete-model equivalence. Each candidate record states the
compared equations and the limits of the comparison. The literature screen
also covers kernel state estimation, predictive-state methods, weighted
automata, higher-order attention, recurrent-state compression, and other
adjacent work. See [Prior art](../research/PRIOR_ART.md) and its linked
source-specific screens.

## 6. Attributed mathematical baseline

The principal reference implementation maps token sequences to paths and
computes a truncated path signature for each valid prefix. Let
$\Delta x_t\in\mathbb{R}^{d}$ denote the path increment at step $t$.
For truncation depth $M$, let $S_t^{(k)}$ be the degree-$k$ signature
component after processing that increment. With an empty-path initial state,

$$
S_0^{(0)}=1,\qquad S_0^{(k)}=0\quad (k>0).
$$

The standard update is

$$
S_t^{(k)}
=
\sum_{j=0}^{k}
S_{t-1}^{(k-j)}
\otimes
\frac{(\Delta x_t)^{\otimes j}}{j!},
\qquad 0\leq k\leq M.
$$

The prefix feature map is

$$
\phi_M(x_{1:t}) =
\left(S_t^{(0)},S_t^{(1)},\ldots,S_t^{(M)}\right).
$$

It induces the finite feature kernel

$$
K_{M,\theta}(u,v)
=
\left\langle
\phi_M(E_\theta(u)),\phi_M(E_\theta(v))
\right\rangle,
$$

where $E_\theta$ maps tokens to path increments using learned embeddings
and may append a clock coordinate when configured. For any finite histories
$u_1,\ldots,u_n$ and coefficients $c_1,\ldots,c_n$,

$$
\sum_{i,j=1}^{n}c_i c_j K_{M,\theta}(u_i,u_j)
=
\left\|\sum_{i=1}^{n}c_i\phi_M(E_\theta(u_i))\right\|^2
\geq 0.
$$

Thus the induced kernel is positive semidefinite by construction. The model
uses the explicit feature vector and does not materialize a pairwise
sequence-kernel matrix. The embedding and readout are learned end to end.

This is an attributed implementation of established signature features. The
positive-definiteness argument validates the feature inner product; it does
not establish originality, characteristicness on unrestricted histories, or
adequate task capacity. See [Signature-feature baseline](SIGNATURE_BASELINE.md)
for input contracts, masking behavior, gradients, and detailed complexity.

## 7. Prototype architecture

The sequence classifier follows this data path:

![KSKBL attributed research prototype data path](figures/sequence_feature_pipeline.svg)

Token embeddings, the signature recurrence, optional clock increments,
log-signature coordinates, TensorSketch maps, and linear readouts are
implemented as PyTorch research prototypes. The exact signature core exposes
causal prefix features and state-aware step and chunk operations. Classifier
models currently perform final-prefix sequence classification; they are not
autoregressive language models.

The E1–E4 variants isolate changes to feature representation or computation.
Their code and results are kept attributable and are not presented as an
original KSKBL core. The E3 readout compression does not remove the dense
signature state. E4’s recursive TensorSketch form reduces selected state
coordinates in specified experiments, but its recurrence is established
prior art and remains an experimental adaptation.

## 8. Computational complexity

Let $B$ be batch size, $N$ the padded sequence length, $D$ embedding
width, $d$ path dimension, $M$ truncation depth, $H$ the signature
feature width, $L$ the number of stacked sequence cores, $V$ vocabulary
size, and $C$ class count. The current classifier uses one core, so $L=1$.
For the exact truncated signature,

$$
H=\sum_{k=0}^{M}d^k.
$$

One core update computes $k+1$ tensor-product terms at degree $k$. Its
per-token cost is

$$
O\!\left(B\sum_{k=0}^{M}(k+1)d^k\right).
$$

For $L$ similar stacked cores, the full-sequence cost is

$$
O\!\left(LBN\sum_{k=0}^{M}(k+1)d^k\right)
$$

For fixed $M$ and $d>1$, this is commonly summarized as
$O(LBNMH)$; the explicit sum is more informative for concrete
configurations. This repository currently uses $L=1$. Token embedding
adds $O(BND)$ data movement, and the final linear classifier adds
$O(BCH)$ arithmetic.

The exact recurrent state across a batch uses $O(BLH)$ values. Returning
all prefix features materializes $O(BNH)$ output values for the current
single-core classifier. Reverse-mode training retains intermediate tensors
with a reference upper-order $O(LBNMH)$ storage requirement, in addition
to outputs and embeddings. The signature recurrence has no trainable
parameters. For the current classifier, embedding and readout parameters
scale as $VD+C(H+1)$, apart from configuration-dependent buffers.

The formulas describe arithmetic and tensor sizes, not latency. The current
reference loops over tokens in PyTorch and does not implement an associative
parallel scan or fused kernel. The state width grows exponentially with
truncation depth when $d>1$. A linear sequence-length bound therefore does
not imply a practical long-context advantage.

## 9. Validation and experimental method

### 9.1 Correctness checks

The repository maps project test requirements to executable evidence in
[Test coverage](../research/TEST_COVERAGE.md). The recorded full-suite
results are:

| Environment | Result | Scope |
| --- | --- | --- |
| CPU, Python 3.14.7 / PyTorch 2.15.0+cpu | 150 passed, 31 skipped | Clean main replay after FP32 low-precision accumulation change; CUDA/XPU-only checks are skipped. |
| CPU, Python 3.10.11 / PyTorch 2.2.2+cpu | 149 passed, 31 skipped | Declared Python floor and PyTorch 2.2.2 tested together; accelerator-only checks are skipped. |
| CUDA, Python 3.14.7 / PyTorch 2.15.0+cu132 | 183 passed, 1 skipped | Clean main replay on one NVIDIA GeForce RTX 5080. FP16 and BF16 C05 parity each pass all three seeds after explicit FP32 feature/readout accumulation. |
| Intel XPU, Python 3.14.7 / PyTorch 2.15.0+xpu | 151 passed, 30 skipped | Clean main replay on one Intel Graphics device; CUDA-only tests are skipped. Separate XPU mixed-precision checks remain blocked by 90-second timeouts. |

The latest CPU, CUDA, and XPU suite records were captured from separate clean
main commits after the precision change; source hashes, exact commit IDs, and
raw output are linked in the [test/data index](TEST_DATA_INDEX.md). The Python
3.10.11/PyTorch 2.2.2 run validates that declared floor pair. These results do
not establish cross-version compatibility or approve a distinct KSKBL core.
The Python 3.10.11/PyTorch 2.2.2 run validates that declared floor pair. The
suite records do not establish cross-version compatibility or approve a
distinct KSKBL core.

CUDA FP16 and BF16 completed the registered three-seed output/gradient parity
and training-quality protocol after the model began promoting half-precision
embedding outputs to FP32 for feature recurrence and the readout. This policy
passed the frozen CUDA tolerances on one RTX 5080; it does not imply parity on
other accelerators. Both corresponding XPU mixed-precision attempts exceeded
the 90-second bound without producing metrics. The XPU E2 and log-signature
probes also remain blocked; focused E4 checks passed. AMD ROCm and Apple MPS
were not tested.

### 9.2 Synthetic sequence-order comparison

The variable-length order task contains one A and one B token, with random
distractors and lengths from 8 through 24. The label indicates whether A
precedes B. Each example is paired with its reversal; reversal pairs are
disjoint across training and test sets. The CPU comparison uses three seeds,
1,024 training pairs, 512 held-out pairs per seed, full-batch Adam, 201
updates, and near-matched parameter counts. The conditions are exact
signature, log-signature, two E2 sketch widths, GRU, and a compact causal
Transformer.

| CPU condition | Trainable parameters | Mean test accuracy | Mean batch-one median (ms) | Mean batch-128 median (ms) |
| --- | ---: | ---: | ---: | ---: |
| Exact signature | 43 | 0.9893 | 2.885 | 3.555 |
| Log-signature | 31 | 1.0000 | 1.438 | 1.635 |
| E2, R=4 | 39 | 1.0000 | 2.806 | 3.162 |
| E2, R=8 | 47 | 0.9997 | 2.824 | 3.199 |
| GRU | 52 | 1.0000 | 0.385 | 0.766 |
| Causal Transformer | 44 | 0.5065 | 0.206 | 0.947 |

This task is simple and may saturate. The Transformer control did not fit it
under the fixed small configuration. Parameter counts are similar, but
floating-point operation counts are not matched. Signature, log-signature,
and E2 classifiers were slower than the compact GRU at both measured batch
sizes. The result supports no
general quality or speed ranking. The CUDA repeat used the same task with
three additional seeds; mean test accuracies were 0.9893, 1.0000, 1.0000,
0.9997, 1.0000, and 0.5046 in the same row order. Its eager classifier
comparison also found no speed advantage over the GRU. Raw CPU and CUDA
records are available in
[phase8_comparative_evaluation.json](../results/phase8_comparative_evaluation.json)
and [phase8_cuda_evaluation.json](../results/phase8_cuda_evaluation.json).

### 9.3 Fixed-feature associative-recall diagnostic

A separate CPU experiment froze token embeddings to one-hot vectors and
trained only a linear readout on a four-key, four-value associative-recall
task. Eighteen of 24 key-value mappings were used for training and six were
held out; each condition used three split/initialization seeds. Depth-three
signature features reached mean held-out accuracy $0.872\pm0.049$, above
the test-split count-only oracle $0.444\pm0.039$. Depth-two signature,
depth-two log-signature, and the tested E2 variants remained near the
train-fitted count-only baseline.

This is evidence that the specified depth-three feature/readout pair uses
sequence information beyond token counts on this finite task. The feature
width and parameter budget differ substantially across conditions. Only 24
mappings exist, and there are three runs. It is not an equal-budget result,
a general associative-recall claim, an end-to-end embedding result, or
evidence of an original mechanism. See the
[diagnostic report](../research/ASSOCIATIVE_RECALL_CAPACITY_DIAGNOSTIC.md)
and raw [result record](../results/associative_recall_one_hot.json).

### 9.4 E4 state-sketch experiment

E4 maintains a fixed TensorSketch representation of the degree-three
signature state rather than materializing the corresponding dense level. In
one three-split fixed-feature task, a sketch width of 512 reduced the
reported state coordinates by 43.9% and reached mean held-out accuracy
0.788, compared with 0.872 for the exact depth-three signature condition.
A CPU pilot across path dimensions 10, 16, 24, and 32 measured 1.3%–48.5%
lower median core-forward time than the repository’s dense reference for
the tested shapes.

These measurements are scoped to those experiments and a local reference
implementation. They do not establish lower training memory, lower total
network latency, a speed advantage over optimized alternatives, or a
distinct algorithm. E4 is an attributed experimental adaptation with
potential overlap. See the [E4 record](../research/candidates/E4_RECURSIVE_TENSORSKETCH_STATE.md)
and [raw results](../results/recursive_signature3_tensorsketch.json).

### 9.5 Registered learning capability diagnostics

A frozen three-seed CPU protocol evaluated delayed recall (TG-L03), long-range
cue dependency (TG-L04), state tracking with a held-out adjacent event order
(TG-L05), and controlled key-value retrieval (TG-L06). It compared the
depth-two signature classifier (128 trainable parameters) with a GRU (1,154
parameters) under the same task splits, 40 epochs, and no hyperparameter
search. The following values are mean accuracy ± sample standard deviation
over three seeds for selected held-out conditions:

| Task condition | Depth-two signature | GRU | Deterministic input rule |
| --- | ---: | ---: | ---: |
| TG-L03, delay 32 | 0.549 ± 0.032 | 0.524 ± 0.022 | Count/frequency 0.667 ± 0.036; exact lookup 1.000 ± 0.000 |
| TG-L04, distance 128 | 0.698 ± 0.184 | 0.691 ± 0.535 | First-cue read 1.000 ± 0.000 |
| TG-L05, length 32 with held-out (TOGGLE, SET1) order | 0.503 ± 0.016 | 1.000 ± 0.000 | Finite-state rule 1.000 ± 0.000 |
| TG-L06, load 8 and 64 intervening distractor tokens | 0.528 ± 0.039 | 0.604 ± 0.110 | Count/frequency 0.667 ± 0.028; exact lookup 1.000 ± 0.000 |

The input-rule references parse the tokens and do not use generated labels.
They are deterministic task solutions rather than learned-model controls.
The signature and GRU parameter budgets differ substantially, and these
synthetic classification diagnostics do not support a general capability,
quality, or efficiency ranking. Their protocol, per-seed outcomes, split
hashes, raw data, and scope limits are in the
[test/data index](TEST_DATA_INDEX.md) and
[machine-readable record](../results/test_gaps/learning/registered-learning.json).

### 9.6 Registered sequence-copy diagnostics

A separate frozen CPU experiment evaluated four-, eight-, and sixteen-item
copy and selective-copy tasks. The task-specific output head predicts all
output positions in parallel from the final signature or GRU feature; it is
not an autoregressive decoder or public package interface. Mean exact-sequence
accuracy ± sample standard deviation over three seeds was:

| Task | Items | Depth-two signature | GRU |
| --- | ---: | ---: | ---: |
| Copy | 4 | 0.035 ± 0.012 | 0.076 ± 0.016 |
| Copy | 8 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Copy | 16 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| Selective copy | 4 | 0.264 ± 0.074 | 0.382 ± 0.115 |
| Selective copy | 8 | 0.038 ± 0.026 | 0.094 ± 0.058 |
| Selective copy | 16 | 0.000 ± 0.000 | 0.000 ± 0.000 |

The deterministic token parser reproduced every reference output. These
negative outcomes show that the tested learned readouts did not solve the
longer tasks under this fixed budget. The parameter counts differ (3,296 for
the signature readout and 2,822 for the GRU), so the experiment supports no
quality or efficiency ranking. The protocol, raw results, and execution scope
are in the [test/data index](TEST_DATA_INDEX.md) and
[machine-readable record](../results/test_gaps/learning/registered-copy.json).

## 10. Performance and hardware interpretation

The CUDA core benchmark measured 24 conditions across four feature cores,
two batch sizes, and three sequence lengths. Each mode used three warmups and
15 synchronized samples; the report stores median, nearest-rank p95, minimum,
maximum, throughput, state bytes, and allocator peak memory. It measured
feature-core forward and forward/backward paths only. It did not measure
floating-point operations (FLOPs), energy, compilation, decode, prefill, or
time to first token. See
[sequence_core_device_performance.json](../results/sequence_core_device_performance.json).

The complete-classifier comparison and core-only benchmark answer different
questions. Neither establishes a performance advantage over tuned
state-of-the-art systems. Compact CPU diagnostics cover pinned RetNet, a local
RWKV-4 reference port, a local AAN equation port, and a fixed-quality
Signature/GRU comparison on one synthetic task. Signature and GRU each reached
1.000 held-out accuracy in the equal-quality run; the GRU had lower measured
CPU latency in that configuration. Their parameter counts differ and these
results do not support a general performance ranking. Mamba and Mamba-2 remain
blocked on this Windows host. These are small controls, not substitutes for
carefully tuned external benchmarks.

## 11. Reproducibility and data

The code, test records, and raw experiment outputs are in the public
repository. For the CPU environment, the documented setup and suite command
are:

    python -m pip install -r requirements-cpu.lock
    python -m pip install -e . --no-deps
    python -m pytest

The hardware-specific environment and experiment procedures are documented
in [reproducibility](REPRODUCIBILITY.md),
[CUDA validation](../research/CUDA_VALIDATION.md),
[XPU validation](../research/XPU_VALIDATION.md), and the linked experiment
reports. The [test and data index](TEST_DATA_INDEX.md) maps test modules,
synthetic experiment scripts, raw JSON/CSV results, and open validation
groups. The current open-test register contains 54 independent validation
groups; this count is a work queue, not a fraction of tests passed.

Experiment JSON records include seeds, configuration, software and hardware
metadata, Git references, worktree state, and source hashes where available.
Many records identify a dirty working tree, so a commit ID alone does not
reproduce every run. The referenced source hashes and local experiment
protocols must be checked alongside each record.

## 12. Limitations and open work

The current evidence does not support the following claims:

- That KSKBL has an accepted or globally original core algorithm.
- That the project outperforms attention, state-space, recurrent, or kernel
  sequence models in general.
- That synthetic-task accuracy predicts language, speech, time-series, or
  multimodal performance.
- That linear interaction cost produces lower end-to-end latency or memory.
- That one tested CUDA device or one Intel graphics device establishes
  hardware portability.

Important open work includes broader literature review; independent human
review of the candidate ledger; larger, diverse, and preregistered tasks;
equal-compute and stronger baseline comparisons; additional Intel and
non-Intel devices; mixed-precision training checks; compiler and kernel
profiling; and evaluation on memory, latency, and numerical stability at
larger sequence lengths.

First-party software source is licensed under Apache-2.0 OR MIT. First-party
documentation is additionally offered under CC BY 4.0; first-party research
data is dedicated under CC0 1.0. See [the documentation license](LICENSE.md)
and [the data license](../DATA_LICENSE.md) for scope and exclusions.
Third-party materials retain their own terms. The package is a research
prototype, and validation on one installed CPU wheel does not establish a
stable release. Release status and checks are tracked in
[release readiness](../research/RELEASE_READINESS.md).

## 13. Failed approaches and research controls

The project retains failures because they change the next research decision.

| Pitfall | What was learned | Record |
| --- | --- | --- |
| Rebranding K0’s decay accumulation | Its update is a known diagonal state-space recurrence; a new name or parameterization would not create a distinct mechanism. | [K0 derivation](../research/candidates/K0/DERIVATION.md) |
| Treating tensor-signature coordinates as adjacent n-grams | Signature coordinates encode ordered multi-time interactions, not a general adjacency test. A proposed analytic witness was falsified before the main readout experiment. | [Associative-recall diagnostic](../research/ASSOCIATIVE_RECALL_CAPACITY_DIAGNOSTIC.md) |
| Reusing generic CountSketch variance formulas for structured TensorSketch | The variance expression must be derived for the actual dependent sketch map; exhaustive tiny-map tests found that the generic formula did not transfer. | [Selective TensorSketch record](../research/candidates/E2_SELECTIVE_TENSORSKETCH.md) |
| Calling a narrower readout a smaller state | E3 sketches the final readout features but still computes the full signature state. It cannot support a state-memory reduction claim. | [E3 record](../research/candidates/E3_LEVEL3_COUNTSKETCH_READOUT.md) |
| Treating local timing as a speed claim | E4’s CPU pilot compares against this repository’s dense reference only. It is not an optimized external baseline or end-to-end result. | [Pitfalls log](../research/PITFALLS.md) |
| Publishing an unchecked paper identifier | A valid-looking arXiv URL can resolve to an unrelated work; verify title, authors, year, and venue against the primary record. | [P236](../research/PITFALLS.md#L5) |

The [pitfalls index](../research/PITFALLS_INDEX.md) links every numbered
entry in the preserved research log. No failure record is removed to make
the project appear more successful.

## 14. Conclusion

KSKBL is an active research project with a tested, attributed PyTorch
sequence-feature baseline and several isolated adaptations. The current
work establishes specified correctness properties and task-specific
synthetic results. It does not establish an accepted KSKBL core, algorithmic
originality, general sequence-learning capability, or a performance
advantage.

The next evidence-based step is to continue testing concrete, attributed
extensions against the stated research question, retain negative outcomes,
and compare each proposed contribution with its closest prior art before
making a claim.

## References

1. Vaswani, Ashish, et al. 2017. “Attention Is All You Need.”
   [arXiv:1706.03762](https://arxiv.org/abs/1706.03762).
2. Katharopoulos, Angelos, et al. 2020. “Transformers are RNNs: Fast
   Autoregressive Transformers with Linear Attention.”
   [PMLR](https://proceedings.mlr.press/v119/katharopoulos20a.html).
3. Gu, Albert, Karan Goel, and Christopher Ré. 2021. “Efficiently Modeling
   Long Sequences with Structured State Spaces.”
   [arXiv:2111.00396](https://arxiv.org/abs/2111.00396).
4. Gu, Albert, and Tri Dao. 2023. “Mamba: Linear-Time Sequence Modeling with
   Selective State Spaces.”
   [arXiv:2312.00752](https://arxiv.org/abs/2312.00752).
5. Zhang, Biao, Deyi Xiong, and Jinsong Su. 2018. “Accelerating Neural
   Transformer via an Average Attention Network.”
   [arXiv:1805.00631](https://arxiv.org/abs/1805.00631).
6. Király, Franz J., and Harald Oberhauser. 2019. “Kernels for Sequentially
   Ordered Data.” *Journal of Machine Learning Research* 20(31): 1–45.
   [Paper](https://www.jmlr.org/papers/v20/16-314.html).
7. Salvi, Cristopher, et al. 2021. “The Signature Kernel Is the Solution of
   a Goursat PDE.” *SIAM Journal on Mathematics of Data Science* 3(3).
   [DOI:10.1137/20M1366794](https://doi.org/10.1137/20M1366794).
8. Tóth, Csaba, et al. 2025. “Learning to Forget: Bayesian Time Series
   Forecasting using Recurrent Sparse Spectrum Signature Gaussian
   Processes.” AISTATS 2025.
   [PMLR](https://proceedings.mlr.press/v258/toth25b.html).
9. Cho, Kyunghyun, et al. 2014. “Learning Phrase Representations using RNN
   Encoder–Decoder for Statistical Machine Translation.”
   [arXiv:1406.1078](https://arxiv.org/abs/1406.1078).
10. Pham, Ninh, and Rasmus Pagh. 2013. “Fast and Scalable Polynomial Kernels
    via Explicit Feature Maps.” *Proceedings of the 19th ACM SIGKDD
    International Conference on Knowledge Discovery and Data Mining*, 239–247.
    [DOI:10.1145/2487575.2487591](https://doi.org/10.1145/2487575.2487591).
11. Yang, Songlin, et al. 2025. “Gated Delta Networks: Improving Mamba2 with
    Delta Rule.” International Conference on Learning Representations
    (ICLR) 2025.
    [OpenReview](https://openreview.net/forum?id=r8H7xhYPwz);
    [arXiv:2412.06464](https://arxiv.org/abs/2412.06464).
12. Tóth, Csaba, Danilo Jr Dela Cruz, and Harald Oberhauser. 2025. “A User's
    Guide to KSig: GPU-Accelerated Computation of the Signature Kernel.”
    [arXiv:2501.07145](https://arxiv.org/abs/2501.07145).

## Research records

- [Working mathematical definition](../research/FOUNDATIONS.md)
- [Candidate originality ledger](../research/ORIGINALITY.md)
- [Prior-art register](../research/PRIOR_ART.md)
- [Similarity audit](../research/SIMILARITY_AUDIT.md)
- [Research provenance](../research/PROVENANCE.md)
- [Phase status](../research/PHASE_STATUS.md)
- [Test coverage](../research/TEST_COVERAGE.md)
- [Test and data index](TEST_DATA_INDEX.md)
- [Pitfalls index](../research/PITFALLS_INDEX.md)
- [Historical Phase 0 note](../research/PHASE0_RESEARCH_NOTE_ARCHIVE.md)

## AI-use statement

Artificial intelligence (AI) assistance was used to organize and edit this
report. The project records
which research tasks used AI and requires human verification of mathematical
claims, citations, data interpretation, and originality conclusions. This
document is not an independent peer review or an academic originality
certificate. See [AI use disclosure](../research/AI_USAGE.md).
