# Test scope decisions and remaining prerequisites

This record explains conditional `SKIP` outcomes and material `NOT_RUN`
groups in [`TEST_GAP_REGISTER.csv`](TEST_GAP_REGISTER.csv). A skip is an
applicability decision, never a passing test. Unrun experiments remain unrun
until their protocols and outputs exist. Decisions are based on the public
interfaces in `kskbl/model.py` and observed host inventory; they do not
assume that an attributed algorithm must be original or admitted as the
project's core before it may be studied.

## Conditional interface and platform decisions

| ID | Status | Evidence-based reason | Condition to reopen |
| --- | --- | --- | --- |
| TG-L07 | SKIP | The public package implements sequence classifiers that return one class-logit vector per sequence. It has no next-token training objective, autoregressive output head, or language-model interface. | Add a causal next-token model and data-split protocol, then test NLL/perplexity with held-out generated text. |
| TG-G01 | SKIP | No autoregressive model or prompt-prefill API exists. | Implement causal prompt prefill and freeze prompt lengths, batch sizes, warmups, repeats, and synchronization. |
| TG-G02 | SKIP | No token-by-token decode API or generation state lifecycle exists. | Implement step-wise token decoding and freeze per-token latency and quality checks. |
| TG-G03 | SKIP | Classifier core states are explicit feature states, not a model-owned generation cache; no generation cache/reset interface exists. | Add a generation model/cache and measure persistent state separately from temporary allocations. |
| TG-G04 | SKIP | There is no generated-token endpoint from which to measure time to first token. | Implement prefill plus first-token decode and freeze the timing boundary. |
| TG-D01 | SKIP | No stable export target or OpenVINO state/dynamic-shape protocol has been selected. | Select the supported model API and verify required operators, dynamic lengths, and state behavior before export. |
| TG-D02 | SKIP | No stable ONNX export contract exists for the explicit streaming state and variable-length path. | Define an exportable state/mask interface and parity tolerances before selecting an ONNX opset/runtime. |
| TG-D03 | BLOCKED | No Intel NPU or compatible runtime is enumerated/configured by this host. The PyTorch backend inventory and Windows Plug-and-Play query are in [`intel_npu.json`](../results/test_gaps/platforms/intel_npu.json). | Re-run the registered conversion and inference protocol on a host with a compatible NPU/runtime. |

## Completed exploratory learning protocol

TG-L01–L02 completed as synthetic sequence-output diagnostics using a
research-only parallel readout from clean commit
`e237bb698fadbec9036cf97c07e3c1f5706c12f1`. TG-L03–L06 completed as
classification diagnostics from clean commit
`9c8eb74c40c26924c7689f65e404b4de527b7c5c`. The protocols, raw splits,
metrics, and limitations are in [`TG-L01-L02_SEQUENCE_COPY.md`](protocols/TG-L01-L02_SEQUENCE_COPY.md),
[`registered-copy.json`](../results/test_gaps/learning/registered-copy.json),
[`TG-L03-L06_LEARNING_TASKS.md`](protocols/TG-L03-L06_LEARNING_TASKS.md), and
[`registered-learning.json`](../results/test_gaps/learning/registered-learning.json).
Longer copy exact-match accuracy is poor; parameter budgets are unequal and
no autoregressive or general sequence-learning capability is established.
Superseded attempts are retained under `results/test_gaps/learning/` with
validity notes.

## Completed attributed baseline diagnostics

TG-P07–P09 completed under the frozen
[external-baseline protocol](protocols/TG-P07-P09_EXTERNAL_BASELINES.md)
from clean commit `5aa8e5de7543e6a4e71e7cef01e74c056445ed08`. The run records
and limits are linked from [`TEST_DATA_INDEX.md`](../docs/TEST_DATA_INDEX.md).
These are diagnostic CPU comparisons with unequal parameter counts; the
RWKV/AAN equation ports and RetNet TorchScale adapter are scoped as recorded.

## Completed equal-quality diagnostic

TG-P12 completed under the frozen [protocol](protocols/TG-P12_EQUAL_QUALITY.md)
from clean commit `26737353756ff367b3a953abac6dd9c40e1fa29f`. Signature and
GRU met the validation and held-out quality thresholds on all three seeds.
The measured latency and parameter-count differences are documented in the
[run record](../results/test_gaps/equal_quality.json) and
[test index](../docs/TEST_DATA_INDEX.md); interpretation is limited to the
single synthetic task and CPU setup.

## Experiments not yet executed

The following groups have no result data. Their current `NOT_RUN` states are
intentional and must not be upgraded by analogy to another experiment.

| IDs | Missing work | Next concrete step |
| --- | --- | --- |
| TG-A01 | No one-mechanism-at-a-time ablation has run for a scoped attributed candidate. Lack of an originality-approved core is not an exclusion criterion. | Freeze an E2/E4 mechanism and task, define its removal without changing other components, then record quality and resources over paired seeds. |
| TG-A02 | Existing E4 sketch-width results are exploratory and lack the full registered latency, activation-memory, and held-fixed-readout measurements. | Preregister state widths and a task-specific readout, then measure accuracy, state bytes, activation memory, latency, and parameters. |
| TG-A03 | Phase 8 has approximate nearby model sizes, not a controlled parameter-budget ablation. | Define parameter-count targets and train/evaluation budgets before selecting configurations; report achieved counts and resource outcomes. |
| TG-A04–A05 | Initialization alternatives and controlled token/update-budget length sweep were not preregistered. | Freeze paired seeds and initialization schemes, or equal-token/equal-update sequence-length conditions, before inspecting outcomes. |
| TG-P11 | Profiler FLOPs omit or incompletely count FFT, scatter, reductions, and Python-loop operations; the external baselines are also incomplete. | Add a reviewed operation-count method or compiler trace and matched baselines before equal-compute comparison. |

## Interpretation boundary

Each scope decision applies to the checked public interface and local machine
at the recorded run date. A later API or hardware change reopens the item. The
complete current statuses and evidence paths are in the register; the
content-hashed index of recorded JSON and raw text is
[`ARTIFACT_MANIFEST.csv`](../results/test_gaps/ARTIFACT_MANIFEST.csv).
