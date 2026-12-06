# Test coverage and execution status

## Status

This record maps the test requirements in `AGENTS.md` to executable evidence
collected on the hardware available on 2026-12-06. A skipped or timed-out
path is not treated as a pass. Accelerator support is reported per device and
per tested operation.

## Test matrix

| Environment | Full-suite result | Skipped paths |
| --- | --- | --- |
| Project CPU environment, PyTorch 2.15.0+cpu | 148 passed, 31 skipped | CUDA-only checks and one XPU-only check |
| CUDA environment, PyTorch 2.15.0+cu132 | 181 passed, 1 skipped | One Intel XPU-only check |
| Intel XPU environment, PyTorch 2.15.0+xpu | 149 passed, 30 skipped | CUDA-only checks |

The CPU, CUDA, and XPU environments are separate. The CPU environment remains
unchanged. Details are in `CUDA_VALIDATION.md` and `XPU_VALIDATION.md`.

## Requirement coverage

| AGENTS.md area | Existing or added evidence | Status and boundary |
| --- | --- | --- |
| Shapes and boundary inputs | Core tests cover varied batch/path dimensions, empty chunks, single increments, zeros, and bounded long inputs. CUDA adds empty, single, zero, and length-512 checks. | Verified on CPU; CUDA finite-value checks cover four feature cores through length 512. |
| Causality | Signature prefix tests check that future increments do not change earlier features. The causal Transformer control is tested against future-token changes. | Verified for tested paths; no general model-family claim. |
| State and streaming | Step, full-sequence, chunk composition, state transfer, masks, empty chunks, reset, and nonzero initial state have reference tests. | CPU verified; CUDA chunk parity verified for four cores; XPU verified only for truncated signature. |
| Gradients | Analytic/reference comparisons and `gradcheck` cover signature, log-signature, TensorSketch, and diagnostic mechanisms. CUDA checks core input gradients and classifier parameter gradients. | Verified in tested dtype/device paths. |
| Checkpoint persistence | Classifier state-dict round trips check predictions and persistent sketch maps. | CPU and CUDA verified for signature, log-signature, and selective TensorSketch; E4 has a CPU round trip. |
| Numerical behavior | Zero paths, finite gradients, long bounded paths, and mixed precision are checked. | CUDA FP16/BF16 checks establish finite execution only. XPU mixed precision and long paths are unverified. |
| Intel XPU | One targeted truncated-signature parity, gradient, state, and streaming check. | Verified only for that core; sketch/log-signature probes did not complete within bounded waits. |
| CUDA | Full suite plus four-core parity and mixed-precision regression tests. | Verified on one RTX 5080; no cross-device generalization. |
| Learning ability | Existing CPU Phase 6 and Phase 8 synthetic experiments; new CUDA repeat of the three-seed variable-length order comparison. | Narrow synthetic evidence only. No language-model or broad task claim. |
| Performance | CUDA core forward and forward/backward benchmark; CUDA full-classifier training and inference measurements. | Eager-only and local to one device. `torch.compile` could not initialize because Triton was unavailable. No measured FLOPs, energy, or tuned external baselines. |
| Fair comparison | Matched splits and update counts for small signature variants, GRU, and causal Transformer. | Approximate parameter matching, not FLOP matching; baselines are compact controls. Mamba-family baselines are absent. |
| Ablations | Existing paired feature-width, embedding-trainability, and dense-versus-sketch experiments. | Existing small studies remain task-specific; no new universal ablation conclusion. |
| Metadata and reproducibility | Raw JSON records include hardware/runtime, seeds, configurations, Git revision/dirty status, and source hashes. | Hashes were checked against benchmark sources; run records identify a dirty working tree and are not a clean-commit reproduction. |

## New raw records

- `results/sequence_core_device_performance.json`: 24 core conditions across
  four feature maps, two batch sizes, and three lengths. Each forward and
  forward/backward mode uses three warmups and 15 synchronized samples.
- `results/phase8_cuda_evaluation.json`: 18 model/seed training results and
  36 batch-size latency records for the six-model CUDA comparison.

The measurements do not establish that the KSKBL variants are faster. On the
tested order task, their feature classifiers were slower than the small GRU.
The results also do not change the rejected status of K0–K18 or the attributed
status of E1–E4.

## Remaining tests

The current machine cannot execute ROCm or Apple MPS tests. No second Windows,
Linux, macOS, Intel discrete GPU, or additional NVIDIA device is available.
Mamba, Mamba-2, RWKV, RetNet, Average Attention Network, and other official
baseline implementations were not configured, so no measured comparison to
them is claimed. Energy use and hardware-counter FLOPs were not measured.
Prefill, autoregressive decode, KV-cache size, and time-to-first-token tests
do not apply to the current sequence-classification models. They remain
future tests if a causal generation model is implemented.

The XPU E2/E4 probes and earlier log-signature/classifier probes did not
complete within bounded waits. This is a validation limitation, not a
correctness result. See `XPU_VALIDATION.md`.

The open work is tracked as 54 validation groups in
`TEST_GAP_REGISTER.csv`. The count treats each independent validation target
as one group; each shape sweep or model task can expand into multiple runs.
Use `TEST_EXECUTION_WORKFLOW.md` to freeze protocols, execute runs, preserve
raw evidence, and update the register without treating skips or timeouts as
passes.
