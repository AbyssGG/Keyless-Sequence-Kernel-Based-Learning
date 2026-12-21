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

TG-L03–L06 completed as synthetic classification diagnostics from clean commit
`9c8eb74c40c26924c7689f65e404b4de527b7c5c` on CPU with three seeds. The
protocol, raw splits, metrics, and run limits are in
[`TG-L03-L06_LEARNING_TASKS.md`](protocols/TG-L03-L06_LEARNING_TASKS.md) and
[`registered-learning.json`](../results/test_gaps/learning/registered-learning.json).
These results do not cover sequence-copy generation (TG-L01/L02), public data,
parameter-matched comparisons, or broad sequence-learning claims. Superseded
attempts are retained under `results/test_gaps/learning/` with validity notes.

## Experiments not yet executed

The following groups have no result data. Their current `NOT_RUN` states are
intentional and must not be upgraded by analogy to another experiment.

| IDs | Missing work | Next concrete step |
| --- | --- | --- |
| TG-L01–L02 | No sequence-copy or selective-copy output head, held-out split, or exact-match diagnostic exists. Existing order and associative-recall experiments are different tasks. | Implement a task-specific sequence-output readout over causal prefix features; preregister generator, disjoint splits, length/selection conditions, simple controls, seeds, stopping rules, and exact-match metrics before training. |
| TG-P07–P09 | No pinned RWKV, RetNet, or Average Attention implementation was selected and license-reviewed; there is no task adapter with a matched quality/update budget. | Select upstream versions, record licenses and source hashes, then freeze an identical dataset, parameter/search/training budgets and hardware protocol. |
| TG-P12 | No target accuracy tolerance or tuning budget was preregistered; the compact Transformer control in Phase 8 remained near chance on the order task. | First choose a task and quality target attainable by all compared conditions using validation only; then freeze the search budget and test protocol. |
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
