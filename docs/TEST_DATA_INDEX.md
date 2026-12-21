# Test and data index

This page separates executed checks and stored records from planned
validation. A skipped, unavailable, blocked, deferred, or timed-out path
is not a passing result.

## Recorded hardware test results

The latest full-suite results below were recorded on 2026-12-07 in isolated
Windows environments after the PSD diagnostic precision correction and the
E4 chunk API regression test. They cover diagnostic and attributed prototype
code; no originality-approved KSKBL core exists. Each JSON record contains
the exact commit and worktree state captured for that run, source hashes,
environment, command, summary, and raw output.

| Environment | Full suite | Scope boundary |
| --- | --- | --- |
| CPU, Python 3.14.7 / PyTorch 2.15.0+cpu, clean `main` commit `c464f12` | 150 passed, 31 skipped | Post-precision-fix regression; 30 CUDA and 1 XPU cases skipped because those backends are unavailable in this environment. [JSON](../results/test_gaps/systematic/full-suite-main-c464f12-cpu-py314.json), [raw](../results/test_gaps/systematic/full-suite-main-c464f12-cpu-py314.txt) |
| CPU, Python 3.10.11 / PyTorch 2.2.2+cpu, clean `main` commit `66d0c06` | 150 passed, 31 skipped | Declared Python floor and PyTorch 2.2.2 minimum tested together after the precision fix; accelerator-only cases skipped. [JSON](../results/test_gaps/systematic/full-suite-main-66d0c06-cpu-py310-torch222.json), [raw](../results/test_gaps/systematic/full-suite-main-66d0c06-cpu-py310-torch222.txt) |
| CUDA, Python 3.14.7 / PyTorch 2.15.0+cu132 / RTX 5080, clean `main` commit `969855b` | 183 passed, 1 skipped | Post-precision-fix regression; the XPU-only test skipped. [JSON](../results/test_gaps/systematic/full-suite-main-969855b-cuda-py314.json), [raw](../results/test_gaps/systematic/full-suite-main-969855b-cuda-py314.txt) |
| Intel XPU, Python 3.14.7 / PyTorch 2.15.0+xpu / Intel Graphics, clean `main` commit `80ed5d3` | 151 passed, 30 skipped | Post-precision-fix regression; CUDA-only cases skipped. [JSON](../results/test_gaps/systematic/full-suite-main-80ed5d3-xpu-py314.json), [raw](../results/test_gaps/systematic/full-suite-main-80ed5d3-xpu-py314.txt) |

## Supplemental Windows HIP runtime check (2026-12-08)

The current Windows host ran the full suite under system Python 3.13.14 and
PyTorch 2.15.0+cu132: 184 passed and 1 XPU-only test skipped. The new
[`test_hip_runtime.py`](../tests/test_hip_runtime.py) test passed direct HIP
device enumeration and 4 MiB allocation/copy/memset checks using the AMD
display driver's `amdhip64.dll`. See the [machine-readable record](../results/test_gaps/platforms/hip-runtime.json)
and [raw full-suite output](../results/test_gaps/platforms/hip-runtime-full-suite.txt).

This does not establish ROCm PyTorch support. AMD ROCm 7.2.1's `hipInfo`
reported no ROCm-capable device; the official PyTorch ROCm wheel likewise
reported zero devices for this Radeon 610M (`gfx1036`). The installed SDK's
target list does not include `gfx1036`. The ROCm backend remains blocked for
this GPU; the direct HIP API smoke is recorded separately from ROCm compute.

The installed-wheel XPU forward path timed out and remains unverified.
Details: [`CUDA_VALIDATION.md`](../research/CUDA_VALIDATION.md),
[`XPU_VALIDATION.md`](../research/XPU_VALIDATION.md),
[`TEST_COVERAGE.md`](../research/TEST_COVERAGE.md), and
[`RELEASE_READINESS.md`](../research/RELEASE_READINESS.md).

## Package, static-quality, and security checks

| Check | Result | Evidence and scope |
| --- | --- | --- |
| Wheel and source distribution | PASS | [Clean-commit record](../results/test_gaps/systematic/package-build-main-4cb8799.json) builds both artifacts, checks archive names, installs the wheel outside the checkout, and runs finite forward/backward smoke. It identifies clean commit `4cb87998061b1db91dd555a6ad1ec5fda9db3d4e` and records artifact hashes. Earlier attempts, including the initial checker failure, remain preserved under `results/test_gaps/`. |
| Static quality | PASS | [Latest record](../results/test_gaps/systematic/static-quality-main-66d0c06.json) captures Pyink, Mypy, Pylint, compileall, and `pip check` commands, outputs, source hashes, and environment. It started with a dirty tree because the current Python 3.10 result records were already present. |
| Dependency and secret inventory | PASS with scoped exception | [Latest audit record](../results/test_gaps/security-inventory-review-checkpoint.json) retains the raw Black advisory, records its reviewed GitHub Action-only scope, scans the current tree, and validates the environment SBOM. See [security audit](../research/SECURITY_AUDIT.md). |
| Environment SBOM | Generated | [CycloneDX JSON](../research/sbom/kskbl-python314-cpu-dev-test-checkpoint.cdx.json), SHA-256 `cc16c9130d4d5139b84f3680f7f69339e9cbcfc19bf825d70cea9005d94ede32`; it describes the local development/test environment, not a release artifact. |

The latest CPU, CUDA, and XPU suites each ran from a clean commit after the precision fix; the Python 3.10.11/PyTorch 2.2.2 CPU suite also passed from clean commit `66d0c06a25777f574d15af892325becf99a32bd4`. The earlier clean TG-R01 replay remains available at commit `85e033f021ac696178cd2cb8d757e0143d2b8cb1`: [JSON](../results/test_gaps/reproducibility/clean-replay-python310-torch22.json) and [raw output](../results/test_gaps/reproducibility/clean-replay-python310-torch22.txt). The latest wheel/sdist build passed from clean commit `4cb87998061b1db91dd555a6ad1ec5fda9db3d4e`; the dependency/secret audit remains a local-environment scan, not a release artifact audit.

After adding the registered learning diagnostics, the full pytest suite was
rerun from clean commit `f8c123fa47f881eb76b4e65241f38d7bfedbdcc6` on the
current `main`: 149 passed and 31 skipped under Python 3.14.7/PyTorch
2.15.0+cpu. The [run record](../results/test_gaps/reproducibility/clean-main-cpu-py314.json)
includes the command, source hashes, hardware and exact skip boundary; see its
[raw output](../results/test_gaps/reproducibility/clean-main-cpu-py314.txt).

## Registered synthetic learning diagnostics

TG-L03–L06 were executed under the frozen [protocol](../research/protocols/TG-L03-L06_LEARNING_TASKS.md) from clean commit `9c8eb74c40c26924c7689f65e404b4de527b7c5c`. The run used CPU only, Python 3.14.7, PyTorch 2.15.0+cpu, Intel Core Ultra 7 270K Plus (24 cores), one PyTorch intra-op thread, and seeds 20261231–20261233. The command was `python -m experiments.synthetic.registered_learning_capabilities --output-prefix results/test_gaps/learning/registered-learning`. All 24 task/model/seed runs completed with finite metrics; all 36 serialized split hashes were independently checked against the three raw split files. The [machine-readable record](../results/test_gaps/learning/registered-learning.json) includes per-seed train/validation/test results, exact configuration, source hashes, parameter counts, update counts, gradient norms, wall times, and token-derived controls. Raw splits: [seed 20261231](../results/test_gaps/learning/registered-learning-raw-seed-20261231.json), [seed 20261232](../results/test_gaps/learning/registered-learning-raw-seed-20261232.json), [seed 20261233](../results/test_gaps/learning/registered-learning-raw-seed-20261233.json).

| Gap and selected held-out condition | Depth-two signature, mean accuracy ± sample SD | GRU, mean accuracy ± sample SD | Input-rule reference, mean accuracy ± sample SD |
| --- | ---: | ---: | ---: |
| TG-L03, delay 32 | 0.549 ± 0.032 | 0.524 ± 0.022 | Count/frequency 0.667 ± 0.036; exact lookup 1.000 ± 0.000 |
| TG-L04, distance 128 | 0.698 ± 0.184 | 0.691 ± 0.535 | First-cue read 1.000 ± 0.000 |
| TG-L05, length 32 with held-out (TOGGLE, SET1) order | 0.503 ± 0.016 | 1.000 ± 0.000 | Finite-state rule 1.000 ± 0.000 |
| TG-L06, load 8 and 64 distractor tokens | 0.528 ± 0.039 | 0.604 ± 0.110 | Count/frequency 0.667 ± 0.028; exact lookup 1.000 ± 0.000 |

The models have 128 and 1,154 trainable parameters respectively; this is not a parameter-matched comparison. Exact lookup, cue read, and finite-state controls are deterministic rules over input tokens, not learned models. `PASS` records completion of the frozen diagnostic, not successful learning, generalization, or superiority. The first run with target-derived controls and the intermediate TG-L05 run without a held-out event order are preserved as [superseded control-leak evidence](../results/test_gaps/learning/superseded-control-leak/VALIDITY.md) and [partial-scope evidence](../results/test_gaps/learning/superseded-no-order-holdout/VALIDITY.md); neither is counted as a passing result.

## Registered sequence-copy diagnostics

TG-L01/L02 were run under the frozen [sequence-copy protocol](../research/protocols/TG-L01-L02_SEQUENCE_COPY.md) from clean commit `e237bb698fadbec9036cf97c07e3c1f5706c12f1`. The CPU run used Python 3.14.7, PyTorch 2.15.0+cpu, Intel Core Ultra 7 270K Plus (24 cores), one PyTorch intra-op thread, and seeds 20261241–20261243. It completed 12 model/seed runs and recorded 18 split hashes. The [machine-readable record](../results/test_gaps/learning/registered-copy.json) includes per-length train/validation/test losses, active-token and exact-sequence accuracy, parameters, gradients, updates, timing, source hashes, and token-derived reference outputs. Raw splits: [seed 20261241](../results/test_gaps/learning/registered-copy-raw-seed-20261241.json), [seed 20261242](../results/test_gaps/learning/registered-copy-raw-seed-20261242.json), [seed 20261243](../results/test_gaps/learning/registered-copy-raw-seed-20261243.json).

| Task | Item count | Signature exact sequence accuracy | GRU exact sequence accuracy | Parser reference |
| --- | ---: | ---: | ---: | ---: |
| TG-L01 copy | 4 | 0.035 ± 0.012 | 0.076 ± 0.016 | 1.000 |
| TG-L01 copy | 8 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1.000 |
| TG-L01 copy | 16 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1.000 |
| TG-L02 selective copy | 4 | 0.264 ± 0.074 | 0.382 ± 0.115 | 1.000 |
| TG-L02 selective copy | 8 | 0.038 ± 0.026 | 0.094 ± 0.058 | 1.000 |
| TG-L02 selective copy | 16 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1.000 |

Values are mean ± sample SD over three seeds. The signature and GRU systems have 3,296 and 2,822 trainable parameters. The exact-sequence results are poor at longer lengths; these negative outcomes remain visible. The output head predicts all slots in parallel from the final feature and is an experimental readout, not the public autoregressive API. `PASS` means the registered measurement completed; it does not indicate successful copying.

## Registered attributed baseline diagnostics TG-P07–P09

The frozen [protocol](../research/protocols/TG-P07-P09_EXTERNAL_BASELINES.md)
was executed from clean commit `5aa8e5de7543e6a4e71e7cef01e74c056445ed08`
on Windows 11 with Python 3.14.7, PyTorch 2.15.0+cpu, one CPU thread, and
seeds 20261211–20261213. The host has an RTX 5080, but this PyTorch build
cannot access CUDA; all conditions ran on CPU. Each seed used the same
reversal-pair split (2,048 train / 1,024 test sequences, lengths 8–24),
full-batch Adam at learning rate 0.03, and 201 updates. No test-set tuning
was performed. [RWKV](../results/test_gaps/baselines/rwkv.json),
[RetNet](../results/test_gaps/baselines/retnet.json), and
[AAN](../results/test_gaps/baselines/average_attention.json) records contain
per-seed metrics, latency samples, process working-set samples, source hashes,
upstream pins, commands, environment and split hashes. The [split files](../results/test_gaps/baselines/paired-sequence-order-splits/)
are retained.

| Condition | Mean held-out accuracy ± population SD (3 seeds) | Trainable parameters | Scope |
| --- | ---: | ---: | --- |
| KSKBL depth-two signature | 0.999 ± 0.002 | 43 | Reference condition |
| RWKV-4 local PyTorch reference port | 0.693 ± 0.076 | 94 | Upstream equations adapted; upstream CUDA kernel not run |
| RetNet TorchScale | 0.668 ± 0.031 | 66 | Pinned upstream model with local classifier adapter |
| Average Attention Network local PyTorch equation port | 0.521 ± 0.035 | 40 | Legacy upstream TensorFlow package not run |

The run passed protocol completion, finite-gradient and suffix-causality
checks. `PASS` does not mean equal-parameter quality, model superiority, or
SOTA evidence: parameter counts differ and this is one small synthetic task.
The process working-set readings are process-wide, not isolated model peaks.
RetNet emitted a Python 3.14 TorchScript support warning while completing
forward/backward. Superseded failed evidence-capture attempts remain under
`results/test_gaps/baselines/superseded-attempt-*`; their scores are excluded.

## Registered equal-quality comparison TG-P12

TG-P12 completed under its preregistered [protocol](../research/protocols/TG-P12_EQUAL_QUALITY.md)
from clean commit `26737353756ff367b3a953abac6dd9c40e1fa29f` on Windows 11,
Python 3.14.7, PyTorch 2.15.0+cpu, one CPU thread. Three new seeds used
pair-disjoint train/validation/test splits (2,048 / 1,024 / 1,024 sequences,
lengths 8–24). The fixed 201-update configurations had no tuning or early
stopping; validation alone gated the 0.95 target. Both models reached 1.000
validation and held-out accuracy on all three seeds, so the predeclared
held-out mean-difference threshold of 0.025 was met. The [run record](../results/test_gaps/equal_quality.json)
contains per-seed raw metrics, confidence intervals, parameter bytes, timing,
process-wide RSS samples, environment and source hashes; the [raw splits](../results/test_gaps/equal-quality-splits/)
are archived with hashes.

| Condition | Held-out accuracy, mean ± population SD | Parameters | Training time, mean ± population SD | Inference median latency, mean ± population SD |
| --- | ---: | ---: | ---: | ---: |
| Depth-two signature | 1.000 ± 0.000 | 43 | 6.056 ± 0.063 s | 1.979 ± 0.046 ms |
| GRU | 1.000 ± 0.000 | 52 | 1.880 ± 0.048 s | 0.452 ± 0.009 ms |

This is an equal-quality match only for this fixed synthetic task, three seeds,
CPU environment and model configurations. Parameter counts are not equal; the
process RSS metric is process-wide, not an isolated peak. The result does not
establish a general speed or efficiency ranking.

## Registered ablation diagnostics TG-A01–A05

TG-A01–A04 completed under the initial version of the frozen
[ablation protocol](../research/protocols/TG-A01-A05_ABLATIONS.md) from
individual clean commits. The [records](../results/test_gaps/ablations/)
include per-seed quality, timing, parameter/state/activation measurements,
process RSS samples, saved-tensor byte estimates, source hashes and shared raw
splits. These small CPU diagnostics have no minimum-accuracy criterion.

| Gap | Completed measurement | Scope |
| --- | --- | --- |
| TG-A01 | Clock-on and zeroed-clock groups both reached 1.000 test accuracy; both used 59 parameters. | One task and update budget; clock utility outside this task is unknown. |
| TG-A02 | The initial sweep changed trainable readout width; the first fixed-width rerun stored its projection as an unregistered tensor (`buffer_bytes=0`) absent from `state_dict`. The protocol-v1.3 rerun passed all fixed-readout, persistent-buffer, finite-value, and complete-record checks. | Three-seed post-result exploratory CPU run: mean accuracy 0.9935/1.0000/0.9997/0.9993 at embedding widths 2/3/4/6; readout input is fixed at 13 and its trainable parameter count is 28. Prior failed runs remain retained; this does not establish confirmation or generalization. |
| TG-A03 | Readout parameter counts 43/81/273/1,041; mean test accuracy 0.999/1.000/0.983/0.976. | A wider readout did not improve this fixed-budget task. |
| TG-A04 | Default and Xavier initialization reached mean test accuracy 0.999 and 1.000. | Three paired seeds and fixed 201-update schedules. |
| TG-A05 | The initial attempt exceeded the length-8 pair capacity and stopped before training. Protocol v1.1 reduced the token budget to feasible counts; the clean rerun completed all 12 conditions with finite outputs/gradients and all split evidence. | Three-seed CPU mean accuracy at lengths 8/16/32/64: 1.000/0.918/0.911/0.948. Fixed token budgets are 21,504 train and 6,144 test per length; see the [corrected run](../results/test_gaps/ablations/TG-A05.json), 24 raw splits, and the preserved [failed attempt](../results/test_gaps/ablations/TG-A05-invalid-attempt-1.json). |

`PASS` for A01–A04 denotes complete registered measurement execution with
finite outputs and gradients, not a quality or superiority claim. A02's two
failed attempts remain preserved alongside its successful exploratory rerun.
A05's capacity failure remains preserved alongside its successful bounded
exploratory rerun. Neither ablation is a general performance claim.

## Test modules

The current tests use small generated tensors and synthetic tasks. No
external benchmark dataset is required by the test suite.

| Module | Coverage indicated by the file name |
| --- | --- |
| [test_area_endpoint_allocation.py](../tests/test_area_endpoint_allocation.py) | area endpoint allocation |
| [test_associative_recall.py](../tests/test_associative_recall.py) | associative recall |
| [test_associative_recall_one_hot.py](../tests/test_associative_recall_one_hot.py) | associative recall one hot |
| [test_constant_decay.py](../tests/test_constant_decay.py) | constant decay |
| [test_cuda_execution.py](../tests/test_cuda_execution.py) | cuda execution |
| [test_e4_fixed_onehot_compositional_recall.py](../tests/test_e4_fixed_onehot_compositional_recall.py) | e4 fixed onehot compositional recall |
| [test_e4_paired_embedding_trainability.py](../tests/test_e4_paired_embedding_trainability.py) | e4 paired embedding trainability |
| [test_e4_trainable_associative_recall.py](../tests/test_e4_trainable_associative_recall.py) | e4 trainable associative recall |
| [test_k1_finite_horizon_counterexample.py](../tests/test_k1_finite_horizon_counterexample.py) | k1 finite horizon counterexample |
| [test_k2_state_capacity.py](../tests/test_k2_state_capacity.py) | k2 state capacity |
| [test_k3_ordered_pair_witness.py](../tests/test_k3_ordered_pair_witness.py) | k3 ordered pair witness |
| [test_logsignature_core.py](../tests/test_logsignature_core.py) | logsignature core |
| [test_logsignature_model.py](../tests/test_logsignature_model.py) | logsignature model |
| [test_model_serialization.py](../tests/test_model_serialization.py) | model serialization |
| [test_phase8_comparative_evaluation.py](../tests/test_phase8_comparative_evaluation.py) | phase8 comparative evaluation |
| [test_prior_art_equivalence.py](../tests/test_prior_art_equivalence.py) | prior art equivalence |
| [test_recursive_signature3_tensorsketch.py](../tests/test_recursive_signature3_tensorsketch.py) | recursive signature3 tensorsketch |
| [test_selective_tensorsketch.py](../tests/test_selective_tensorsketch.py) | selective tensorsketch |
| [test_selective_tensorsketch_model.py](../tests/test_selective_tensorsketch_model.py) | selective tensorsketch model |
| [test_signature_core.py](../tests/test_signature_core.py) | signature core |
| [test_signature_level3_countsketch.py](../tests/test_signature_level3_countsketch.py) | signature level3 countsketch |
| [test_signature_model.py](../tests/test_signature_model.py) | signature model |
| [test_variable_length_order.py](../tests/test_variable_length_order.py) | variable length order |
| [test_xpu_execution.py](../tests/test_xpu_execution.py) | xpu execution |

## Open validation register

[`TEST_GAP_REGISTER.csv`](../research/TEST_GAP_REGISTER.csv) contains 54 validation groups. A group may contain many parameter combinations and device runs. The CSV is authoritative for acceptance criteria, priority, status, blocker, and next artifact. Each executed JSON record contains its own Git SHA and worktree state; runs span multiple recorded commits because the upstream branch advanced during this work.

| Status | Groups |
| --- | ---: |
| PASS | 19 |
| FAIL | 1 |
| SKIP | 13 |
| BLOCKED | 21 |
| NOT_RUN | 0 |

`PASS` means the complete registered acceptance criteria passed. `FAIL` retains an executed counterexample. `SKIP` retains an explicit resource/scope boundary. `BLOCKED` includes missing platform/dependency conditions and bounded timeouts. `NOT_RUN` means no execution was recorded. None is silently converted to a pass. See [`TEST_EXECUTION_WORKFLOW.md`](../research/TEST_EXECUTION_WORKFLOW.md) for the run-record contract and [`ARTIFACT_MANIFEST.csv`](../results/test_gaps/ARTIFACT_MANIFEST.csv) for SHA-256 hashes and metadata of every JSON/raw text artifact in `results/test_gaps/`.

| ID | Category | Test item | Priority | Status | Evidence or next output |
| --- | --- | --- | --- | --- | --- |
| TG-C01 | Correctness | Batch-size sweep | P0 | BLOCKED | [results/test_gaps/TG-C01-cpu.json](../results/test_gaps/TG-C01-cpu.json) |
| TG-C02 | Correctness | Hidden-width sweep | P0 | SKIP | [results/test_gaps/TG-C02-cpu.json](../results/test_gaps/TG-C02-cpu.json) |
| TG-C03 | Correctness | Long-sequence sweep | P0 | BLOCKED | [results/test_gaps/TG-C03-cpu-signature.json](../results/test_gaps/TG-C03-cpu-signature.json) |
| TG-C04 | Correctness | Magnitude and numerical-stress suite | P0 | FAIL | [results/test_gaps/TG-C04-cpu-rerun.json](../results/test_gaps/TG-C04-cpu-rerun.json) |
| TG-C05 | Correctness | Mixed-precision quality and gradient parity | P1 | BLOCKED | CUDA FP16/BF16 both pass 3 seeds after FP32 feature/readout accumulation ([FP16](../results/test_gaps/TG-C05-cuda-fp16-fixed.json), [BF16](../results/test_gaps/TG-C05-cuda-bf16-fixed.json)); XPU FP16/BF16 each timed out at 90 seconds ([FP16](../results/test_gaps/TG-C05-xpu-fp16-fixed-timeout.json), [BF16](../results/test_gaps/TG-C05-xpu-bf16-fixed-timeout.json)). Earlier CUDA BF16 failure remains archived. |
| TG-C06 | Correctness | Full-versus-chunk gradient equivalence | P0 | BLOCKED | [results/test_gaps/TG-C06-cpu-rerun.json](../results/test_gaps/TG-C06-cpu-rerun.json) |
| TG-C07 | Correctness | Accelerator invalid-input and mask behavior | P1 | BLOCKED | [results/test_gaps/TG-C07-cpu-final.json](../results/test_gaps/TG-C07-cpu-final.json) |
| TG-P01 | Performance | Compiled execution and compile-time measurement | P1 | BLOCKED | [results/test_gaps/compiled-performance-cuda.json](../results/test_gaps/compiled-performance-cuda.json) |
| TG-P02 | Performance | FLOPs estimate or profiler record | P1 | PASS | [results/test_gaps/flops-cuda.json](../results/test_gaps/flops-cuda.json) |
| TG-P03 | Performance | Energy measurement | P2 | BLOCKED | [results/test_gaps/platforms/energy.json](../results/test_gaps/platforms/energy.json) |
| TG-P04 | Performance | Optimized PyTorch SDPA Transformer baseline | P1 | PASS | [results/test_gaps/sdpa-baseline-cuda.json](../results/test_gaps/sdpa-baseline-cuda.json); related runs in `results/test_gaps/` |
| TG-P05 | Performance | Mamba baseline | P1 | BLOCKED | [results/test_gaps/platforms/baselines/mamba.json](../results/test_gaps/platforms/baselines/mamba.json) |
| TG-P06 | Performance | Mamba-2 baseline | P1 | BLOCKED | [results/test_gaps/platforms/baselines/mamba2.json](../results/test_gaps/platforms/baselines/mamba2.json) |
| TG-P07 | Performance | RWKV baseline | P1 | PASS | [results/test_gaps/baselines/rwkv.json](../results/test_gaps/baselines/rwkv.json) |
| TG-P08 | Performance | RetNet baseline | P1 | PASS | [results/test_gaps/baselines/retnet.json](../results/test_gaps/baselines/retnet.json) |
| TG-P09 | Performance | Average Attention Network baseline | P1 | PASS | [results/test_gaps/baselines/average_attention.json](../results/test_gaps/baselines/average_attention.json) |
| TG-P10 | Performance | Equal-parameter comparison | P1 | SKIP | [results/test_gaps/TG-P04-phase8-current.json](../results/test_gaps/TG-P04-phase8-current.json) |
| TG-P11 | Performance | Equal-compute comparison | P1 | BLOCKED | [results/test_gaps/flops-cuda.json](../results/test_gaps/flops-cuda.json) |
| TG-P12 | Performance | Equal-quality comparison | P1 | PASS | [results/test_gaps/equal_quality.json](../results/test_gaps/equal_quality.json) |
| TG-P13 | Performance | Training-throughput shape sweep | P1 | SKIP | [results/test_gaps/TG-P13-P15-phase8-cuda-current.json](../results/test_gaps/TG-P13-P15-phase8-cuda-current.json) |
| TG-P14 | Performance | Inference-throughput shape sweep | P1 | SKIP | [results/test_gaps/TG-P13-P15-phase8-cuda-current.json](../results/test_gaps/TG-P13-P15-phase8-cuda-current.json) |
| TG-P15 | Performance | Training and activation-memory sweep | P1 | SKIP | [results/test_gaps/TG-P13-P15-phase8-cuda-current.json](../results/test_gaps/TG-P13-P15-phase8-cuda-current.json) |
| TG-L01 | Learning | Sequence Copy | P1 | PASS | [registered run](../results/test_gaps/learning/registered-copy.json); [protocol](../research/protocols/TG-L01-L02_SEQUENCE_COPY.md) |
| TG-L02 | Learning | Selective Copy | P1 | PASS | [registered run](../results/test_gaps/learning/registered-copy.json); [protocol](../research/protocols/TG-L01-L02_SEQUENCE_COPY.md) |
| TG-L03 | Learning | Delayed Recall | P1 | PASS | [registered run](../results/test_gaps/learning/registered-learning.json); [protocol](../research/protocols/TG-L03-L06_LEARNING_TASKS.md) |
| TG-L04 | Learning | Long-range dependency | P1 | PASS | [registered run](../results/test_gaps/learning/registered-learning.json); [protocol](../research/protocols/TG-L03-L06_LEARNING_TASKS.md) |
| TG-L05 | Learning | State tracking | P1 | PASS | [registered run](../results/test_gaps/learning/registered-learning.json); [held-out order protocol](../research/protocols/TG-L03-L06_LEARNING_TASKS.md) |
| TG-L06 | Learning | Information retrieval | P1 | PASS | [registered run](../results/test_gaps/learning/registered-learning.json); [protocol](../research/protocols/TG-L03-L06_LEARNING_TASKS.md) |
| TG-L07 | Learning | Synthetic language modeling | P2 | SKIP | Next: `results/test_gaps/synthetic_language_modeling.json` |
| TG-A01 | Ablation | Mechanism-removal ablations | P1 | PASS | [results/test_gaps/ablations/TG-A01.json](../results/test_gaps/ablations/TG-A01.json) |
| TG-A02 | Ablation | State-dimension ablation | P1 | PASS | [initial run; readout not held fixed](../results/test_gaps/ablations/TG-A02.json); [fixed-width attempt; projection not serialized](../results/test_gaps/ablations/TG-A02-revised.json); [v1.3 exploratory run](../results/test_gaps/ablations/TG-A02-fixed-readout.json) |
| TG-A03 | Ablation | Parameter-count ablation | P1 | PASS | [results/test_gaps/ablations/TG-A03.json](../results/test_gaps/ablations/TG-A03.json) |
| TG-A04 | Ablation | Initialization ablation | P2 | PASS | [results/test_gaps/ablations/TG-A04.json](../results/test_gaps/ablations/TG-A04.json) |
| TG-A05 | Ablation | Sequence-length ablation | P1 | PASS | [infeasible initial attempt](../results/test_gaps/ablations/TG-A05-invalid-attempt-1.json); [capacity-bounded three-seed run](../results/test_gaps/ablations/TG-A05.json) |
| TG-H01 | Hardware | Intel XPU log-signature core | P1 | BLOCKED | [results/test_gaps/TG-C01-xpu-log-signature-timeout.json](../results/test_gaps/TG-C01-xpu-log-signature-timeout.json) |
| TG-H02 | Hardware | Intel XPU E2 selective TensorSketch | P1 | BLOCKED | [results/test_gaps/TG-C01-xpu-e2-timeout.json](../results/test_gaps/TG-C01-xpu-e2-timeout.json) |
| TG-H03 | Hardware | Intel XPU E4 recursive TensorSketch | P1 | PASS | [results/test_gaps/TG-H03-xpu-e4-rerun.json](../results/test_gaps/TG-H03-xpu-e4-rerun.json) |
| TG-H04 | Hardware | Intel XPU classifiers | P1 | BLOCKED | [results/test_gaps/TG-H04-xpu-signature-timeout.json](../results/test_gaps/TG-H04-xpu-signature-timeout.json) |
| TG-H05 | Hardware | Intel XPU mixed precision | P1 | BLOCKED | [results/test_gaps/TG-C05-xpu-fp16-timeout.json](../results/test_gaps/TG-C05-xpu-fp16-timeout.json) |
| TG-H06 | Hardware | Intel XPU long-sequence performance and memory | P2 | SKIP | [results/test_gaps/TG-H06-xpu-signature-8192.json](../results/test_gaps/TG-H06-xpu-signature-8192.json); related runs in `results/test_gaps/` |
| TG-H07 | Hardware | ROCm backend | P2 | BLOCKED | [historical inventory](../results/test_gaps/platforms/rocm.json); [current HIP/ROCm retest](../results/test_gaps/platforms/hip-runtime.json) |
| TG-H08 | Hardware | Apple MPS backend | P2 | BLOCKED | [results/test_gaps/platforms/mps.json](../results/test_gaps/platforms/mps.json) |
| TG-H09 | Hardware | Linux platform | P2 | BLOCKED | [results/test_gaps/platforms/linux.json](../results/test_gaps/platforms/linux.json) |
| TG-H10 | Hardware | macOS platform | P2 | BLOCKED | [results/test_gaps/platforms/macos.json](../results/test_gaps/platforms/macos.json) |
| TG-H11 | Hardware | Intel discrete GPU | P2 | BLOCKED | [results/test_gaps/platforms/intel_discrete_gpu.json](../results/test_gaps/platforms/intel_discrete_gpu.json) |
| TG-H12 | Hardware | Second NVIDIA GPU | P2 | BLOCKED | [results/test_gaps/platforms/second_nvidia.json](../results/test_gaps/platforms/second_nvidia.json) |
| TG-G01 | Generation | Prefill latency | P3 | SKIP | Next: `results/test_gaps/generation/prefill.json` |
| TG-G02 | Generation | Token decode latency | P3 | SKIP | Next: `results/test_gaps/generation/decode.json` |
| TG-G03 | Generation | Inference-state/cache memory | P3 | SKIP | Next: `results/test_gaps/generation/state_memory.json` |
| TG-G04 | Generation | Time to first token | P3 | SKIP | Next: `results/test_gaps/generation/ttft.json` |
| TG-D01 | Deployment | OpenVINO export and inference | P3 | SKIP | Next: `results/test_gaps/deployment/openvino.json` |
| TG-D02 | Deployment | ONNX export and inference | P3 | SKIP | Next: `results/test_gaps/deployment/onnx.json` |
| TG-D03 | Deployment | Intel NPU validation | P3 | BLOCKED | Next: `results/test_gaps/deployment/intel_npu.json` |
| TG-R01 | Reproducibility | Clean-commit benchmark replay | P1 | PASS | [results/test_gaps/reproducibility/clean-replay-python310-torch22.json](../results/test_gaps/reproducibility/clean-replay-python310-torch22.json) |

The current overall result is mixed: the latest CPU, CUDA, and XPU full pytest suites passed with environment-specific skips; TG-C04 remains a frozen numerical-stress `FAIL`; TG-C05's CUDA FP16/BF16 parity passes after FP32 feature/readout accumulation, while XPU FP16/BF16 remain `BLOCKED` by 90-second timeouts. Earlier CUDA BF16 tolerance failures are retained and are not presented as current passes. Each result is linked to its own artifact.

## Synthetic experiment scripts

Scripts are listed separately from raw results. A script name alone does
not prove that every associated configuration completed successfully.
Read the script and result metadata for the exact protocol.

| Script |
| --- |
| [area_endpoint_allocation.py](../experiments/synthetic/area_endpoint_allocation.py) |
| [associative_recall.py](../experiments/synthetic/associative_recall.py) |
| [associative_recall_one_hot.py](../experiments/synthetic/associative_recall_one_hot.py) |
| [compositional_recall_utils.py](../experiments/synthetic/compositional_recall_utils.py) |
| [e4_fixed_onehot_compositional_recall.py](../experiments/synthetic/e4_fixed_onehot_compositional_recall.py) |
| [e4_paired_embedding_trainability.py](../experiments/synthetic/e4_paired_embedding_trainability.py) |
| [e4_trainable_associative_recall.py](../experiments/synthetic/e4_trainable_associative_recall.py) |
| [lag_one.py](../experiments/synthetic/lag_one.py) |
| [logsignature_ablation.py](../experiments/synthetic/logsignature_ablation.py) |
| [phase8_accelerator_evaluation.py](../experiments/synthetic/phase8_accelerator_evaluation.py) |
| [phase8_comparative_evaluation.py](../experiments/synthetic/phase8_comparative_evaluation.py) |
| [recursive_signature3_tensorsketch.py](../experiments/synthetic/recursive_signature3_tensorsketch.py) |
| [recursive_signature3_tensorsketch_benchmark.py](../experiments/synthetic/recursive_signature3_tensorsketch_benchmark.py) |
| [run_artifacts.py](../experiments/synthetic/run_artifacts.py) |
| [selective_tensorsketch.py](../experiments/synthetic/selective_tensorsketch.py) |
| [selective_tensorsketch_sequence_order.py](../experiments/synthetic/selective_tensorsketch_sequence_order.py) |
| [sequence_order.py](../experiments/synthetic/sequence_order.py) |
| [signature_level3_countsketch.py](../experiments/synthetic/signature_level3_countsketch.py) |
| [variable_length_order.py](../experiments/synthetic/variable_length_order.py) |

## Stored experiment results

These are the current JSON files under `results/`. Each file is linked
without editing its values. Most records explicitly report a dirty
working tree; inspect the recorded commit, source hashes, seeds, and
hardware before reusing a result.

| Result file | Recorded experiment | Commit | Dirty at run |
| --- | --- | --- | --- |
| [area_endpoint_allocation.json](../results/area_endpoint_allocation.json) | area_endpoint_allocation | 0c43ab0065ec | Yes |
| [area_endpoint_allocation_pilot_10_seed.json](../results/area_endpoint_allocation_pilot_10_seed.json) | area_endpoint_allocation | 0c43ab0065ec | Yes |
| [associative_recall.json](../results/associative_recall.json) | compositional_associative_recall | 0c43ab0065ec | Yes |
| [associative_recall_one_hot.json](../results/associative_recall_one_hot.json) | one_hot_associative_recall_capacity | 0c43ab0065ec | Yes |
| [e4_fixed_onehot_compositional_recall.json](../results/e4_fixed_onehot_compositional_recall.json) | e4_fixed_onehot_compositional_recall | 0c43ab0065ec | Yes |
| [e4_paired_embedding_trainability.json](../results/e4_paired_embedding_trainability.json) | e4_paired_embedding_trainability | 0c43ab0065ec | Yes |
| [e4_trainable_associative_recall.json](../results/e4_trainable_associative_recall.json) | e4_trainable_associative_recall | 0c43ab0065ec | Yes |
| [lag_one_cpu.json](../results/lag_one_cpu.json) | K0 constant-decay diagnostic | Not recorded | Not recorded |
| [logsignature_ablation.json](../results/logsignature_ablation.json) | depth_two_signature_vs_log_signature | 0c43ab0065ec | Yes |
| [phase8_comparative_evaluation.json](../results/phase8_comparative_evaluation.json) | phase8_variable_length_order_comparison | 0c43ab0065ec | Yes |
| [phase8_cuda_evaluation.json](../results/phase8_cuda_evaluation.json) | phase8_variable_length_order_cuda_comparison | e0676155dad0 | Yes |
| [recursive_signature3_tensorsketch.json](../results/recursive_signature3_tensorsketch.json) | recursive_signature3_tensorsketch | 0c43ab0065ec | Yes |
| [selective_tensorsketch.json](../results/selective_tensorsketch.json) | selective_tensorsketch_depth_two_signature | 0c43ab0065ec | Yes |
| [selective_tensorsketch_seed_2027.json](../results/selective_tensorsketch_seed_2027.json) | selective_tensorsketch_depth_two_signature | 0c43ab0065ec | Yes |
| [selective_tensorsketch_seed_31415.json](../results/selective_tensorsketch_seed_31415.json) | selective_tensorsketch_depth_two_signature | 0c43ab0065ec | Yes |
| [selective_tensorsketch_sequence_order.json](../results/selective_tensorsketch_sequence_order.json) | selective_tensorsketch_sequence_order | 0c43ab0065ec | Yes |
| [sequence_core_device_performance.json](../results/sequence_core_device_performance.json) | sequence_core_device_performance | e0676155dad0 | Yes |
| [signature_level3_countsketch.json](../results/signature_level3_countsketch.json) | signature_level3_countsketch_recall | 0c43ab0065ec | Yes |
| [signature_order.json](../results/signature_order.json) | signature_feature_sequence_order | 0c43ab0065ec | Yes |
| [variable_length_order.json](../results/variable_length_order.json) | variable_length_order_learning | 0c43ab0065ec | Yes |

## Other machine-readable research records

| Record |
| --- |
| [research/TEST_GAP_REGISTER.csv](../research/TEST_GAP_REGISTER.csv) |
| [research/third_party_inventory.json](../research/third_party_inventory.json) |
| [results/test_gaps/ARTIFACT_MANIFEST.csv](../results/test_gaps/ARTIFACT_MANIFEST.csv) |

## Evidence and maintenance tooling

| Tool | Purpose |
| --- | --- |
| [index_test_artifacts.py](../benchmarks/index_test_artifacts.py) | Hash and index every JSON result and captured text output under `results/test_gaps/`; `--check` detects stale manifests. |
| [check_repository_docs.py](../benchmarks/check_repository_docs.py) | Check local Markdown links, indexed test modules, gap statuses, and required governance files. |
| [run_recorded_pytest.py](../benchmarks/run_recorded_pytest.py) | Run pytest and record exact command, runtime, commit/worktree state, source hashes, environment, and output. |
| [validate_static_quality.py](../benchmarks/validate_static_quality.py) | Run and record formatting, typing, lint, syntax compilation, and dependency consistency checks. |
| [validate_package_build.py](../benchmarks/validate_package_build.py) | Build wheel and sdist, inspect archive names, install wheel outside the checkout, and run forward/backward smoke. |
| [validate_security_inventory.py](../benchmarks/validate_security_inventory.py) | Audit installed dependencies, scan current tracked/new files for selected secret patterns, and generate a locked-environment SBOM. |

## Reproduction commands

Run from the repository root in the documented Python environment:

```shell
python -m pytest -q
```

See [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) for environment setup.
