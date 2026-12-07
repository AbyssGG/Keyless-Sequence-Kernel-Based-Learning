# Test coverage and execution status

## Run context

The following latest full pytest suites ran on 2026-12-07 after the PSD diagnostic was changed to compute its Gram matrix/eigenspectrum in float64 and the E4 chunk API regression was added. They validate diagnostic and attributed prototypes; they do not approve a distinct KSKBL core. Each record stores its captured Git SHA and dirty-tree state, source hashes, environment, command, suite summary, and raw output.

| Environment | Result | Evidence |
| --- | --- | --- |
| Python 3.14.7, PyTorch 2.15.0+cpu, clean `main` commit `c464f12` | 150 passed, 31 skipped | Post-precision-fix regression; 30 CUDA and 1 XPU cases skipped. [record](../results/test_gaps/systematic/full-suite-main-c464f12-cpu-py314.json), [raw output](../results/test_gaps/systematic/full-suite-main-c464f12-cpu-py314.txt) |
| Python 3.10.11, PyTorch 2.2.2+cpu, clean `main` commit `66d0c06` | 150 passed, 31 skipped | Verifies the declared Python floor and minimum tested PyTorch version after the precision fix. [record](../results/test_gaps/systematic/full-suite-main-66d0c06-cpu-py310-torch222.json), [raw output](../results/test_gaps/systematic/full-suite-main-66d0c06-cpu-py310-torch222.txt) |
| Python 3.14.7, PyTorch 2.15.0+cu132, RTX 5080, clean `main` commit `969855b` | 183 passed, 1 skipped | Post-precision-fix regression; the XPU-only test skipped. [record](../results/test_gaps/systematic/full-suite-main-969855b-cuda-py314.json), [raw output](../results/test_gaps/systematic/full-suite-main-969855b-cuda-py314.txt) |
| Python 3.14.7, PyTorch 2.15.0+xpu, Intel Graphics, clean `main` commit `80ed5d3` | 151 passed, 30 skipped | Post-precision-fix regression; CUDA-only cases skipped. [record](../results/test_gaps/systematic/full-suite-main-80ed5d3-xpu-py314.json), [raw output](../results/test_gaps/systematic/full-suite-main-80ed5d3-xpu-py314.txt) |

The Python 3.10.11/PyTorch 2.2.2 run verifies the declared Python floor and minimum tested PyTorch version on CPU. Accelerator skips in CPU environments and CUDA-only skips in XPU are not passes for those devices. Each post-fix suite has its own clean commit, source hashes and exact runtime metadata. The [clean TG-R01 replay](../results/test_gaps/reproducibility/clean-replay-python310-torch22.json) remains additional evidence; the GitHub Actions workflow has not run remotely.

The complete suite was rerun after the registered experiment additions from
clean `main` commit `f8c123fa47f881eb76b4e65241f38d7bfedbdcc6` using Python
3.14.7/PyTorch 2.15.0+cpu: 149 passed, 31 skipped. See the [clean-main
record](../results/test_gaps/reproducibility/clean-main-cpu-py314.json) and
[raw output](../results/test_gaps/reproducibility/clean-main-cpu-py314.txt).

After the A02/A05 and FP32 mixed-precision accumulation changes, the full
suite passed on CPU, CUDA, and XPU. Each record identifies its own clean main
commit and stores source hashes, environment, raw output, and skips; skipped
backend cases are not counted as passes.

## Correctness gaps TG-C01–TG-C07

| Gap | Result | Evidence and limitation |
| --- | --- | --- |
| TG-C01 batch sweep | BLOCKED | CPU and CUDA sweeps passed for four feature candidates at B=1,4,8,16,32. XPU Signature and E4 passed; LogSignature and E2 bounded probes timed out. See [CPU](../results/test_gaps/TG-C01-cpu.json), [CUDA](../results/test_gaps/TG-C01-cuda.json), and XPU attempt records. |
| TG-C02 width sweep | SKIP | CPU/CUDA widths 64–1024 were measured; dense signature depth-3 widths 512 and 1024 were skipped by the preregistered allocation guard. XPU width coverage is absent. See [CPU](../results/test_gaps/TG-C02-cpu.json) and [CUDA](../results/test_gaps/TG-C02-cuda.json). |
| TG-C03 long sequences | BLOCKED | CPU/CUDA records include finite outputs, state, gradients, time, and memory through resource-limited lengths. XPU Signature and E4 were measured through N=8192; XPU LogSignature/E2 did not finish their bounded probes. See [CPU Signature](../results/test_gaps/TG-C03-cpu-signature.json), [CUDA Signature](../results/test_gaps/TG-C03-cuda-signature.json), and [XPU Signature](../results/test_gaps/TG-H06-xpu-signature-8192.json). |
| TG-C04 numerical stress | FAIL | The frozen 20-case FP32-vs-FP64 suite had 7 PASS and 13 FAIL at its stated output/state/gradient tolerances; all recorded tensors were finite. The failure is retained in [the rerun](../results/test_gaps/TG-C04-cpu-rerun.json). An 80-case growth diagnostic finds errors increasing with sequence magnitude/horizon while E4 double precision agrees with its dense reference; it does not convert the frozen suite to PASS. See [diagnostic](../results/test_gaps/TG-C04-error-growth-diagnostic.json). |
| TG-C05 mixed precision | BLOCKED, partial pass | Explicit FP32 feature recurrence/readout reduced CUDA logit parity errors; FP16 and BF16 each passed all three seeds with their frozen output/gradient tolerances, and all trained models reached 1.000 held-out accuracy. XPU FP16/BF16 reruns each timed out at 90 seconds with no metrics, so cross-device acceptance remains blocked. The original CUDA BF16 failure is preserved. See [current CUDA FP16](../results/test_gaps/TG-C05-cuda-fp16-fixed.json), [current CUDA BF16](../results/test_gaps/TG-C05-cuda-bf16-fixed.json), [original failure](../results/test_gaps/TG-C05-cuda-bf16.json), and [XPU timeouts](../results/test_gaps/TG-C05-xpu-fp16-fixed-timeout.json) / [BF16](../results/test_gaps/TG-C05-xpu-bf16-fixed-timeout.json). |
| TG-C06 chunk gradients | BLOCKED | CPU/CUDA and XPU Signature/E4 full-versus-chunk output, state, input-gradient and readout-gradient checks passed. XPU LogSignature/E2 timed out. The feature cores expose no trainable parameters; readout parameter gradients are tested. See [CPU](../results/test_gaps/TG-C06-cpu-rerun.json), [CUDA](../results/test_gaps/TG-C06-cuda.json), and XPU records. |
| TG-C07 accelerator contracts | BLOCKED | CPU/CUDA invalid-input, mask, state, empty-batch/chunk checks passed across four cores and three classifiers. XPU invalid-input checks passed; valid masked-prefix paths did not finish within 90 seconds, even at batch 2/length 2. See [CPU](../results/test_gaps/TG-C07-cpu-final.json), [CUDA](../results/test_gaps/TG-C07-cuda-final.json), and XPU records. |

The PSD regression test originally failed on Python 3.10/PyTorch 2.2.2 because the FP32 eigensolver returned -2.02e-5 for a rank-deficient Gram matrix. The test now casts the explicit features to float64 before the Gram product and tightens the eigenspectrum tolerance to -1e-10. The resulting implementation still tests the same F Fᵀ PSD property with less eigensolver noise; both the Python 3.10 and current-PyTorch suites pass with that correction. The original failure logs remain in `results/test_gaps/python310-suite-*.txt`.

## Performance and baseline gaps TG-P01–TG-P15

| Gap | Result | Evidence and limitation |
| --- | --- | --- |
| TG-P01 compile | BLOCKED | CUDA `torch.compile` raised `TritonMissing`; no compile-time or steady-state result is claimed. [Record](../results/test_gaps/compiled-performance-cuda.json). |
| TG-P02 profiler | PASS | CPU and CUDA PyTorch profiler runs record operators, shapes, timings, memory and reported FLOPs for four cores. The FLOP estimator omits or incompletely counts FFT, scatter, reductions and Python-loop operations. See [CPU](../results/test_gaps/flops-cpu.json) and [CUDA](../results/test_gaps/flops-cuda.json). |
| TG-P03 energy | BLOCKED | No calibrated energy meter. `nvidia-smi` instantaneous power telemetry was not integrated or presented as an energy measurement. [Inventory record](../results/test_gaps/platforms/energy.json). |
| TG-P04 SDPA Transformer | PASS, scoped | The PyTorch causal Transformer profiler observes `scaled_dot_product_attention` on CPU and CUDA. CUDA selected the math backend for this tiny model. The paired Phase 8 study uses three seeds, the same A-before-B data splits and 201 updates; the CUDA repeat records quality, throughput, median/p95 latency, parameters and peak allocation. It is a compact synthetic control, not a tuned SOTA result. See [CPU dispatch](../results/test_gaps/sdpa-baseline-cpu.json), [CUDA dispatch](../results/test_gaps/sdpa-baseline-cuda.json), [CPU experiment](../results/test_gaps/TG-P04-phase8-current.json), and [CUDA experiment](../results/test_gaps/TG-P13-P15-phase8-cuda-current.json). |
| TG-P05/P06 Mamba/Mamba-2 | BLOCKED | The official upstream Mamba repository lists Linux as a core requirement; this Windows host has no Linux baseline environment. No Mamba package was installed or run. See [Mamba](../results/test_gaps/platforms/baselines/mamba.json), [Mamba-2](../results/test_gaps/platforms/baselines/mamba2.json), and the [upstream README](https://github.com/state-spaces/mamba/blob/main/README.md). |
| TG-P07–P09 RWKV/RetNet/AAN | PASS, scoped | Frozen three-seed, 201-update CPU diagnostics completed on shared variable-length order splits with finite gradients, suffix-causality checks, per-seed quality/timing/process-memory data, source pins and licenses. RWKV and AAN are local equation ports; RetNet is pinned TorchScale with a local adapter. Parameters differ (40–94 vs KSKBL 43), PyTorch is CPU-only despite the visible RTX 5080, and RetNet emitted a Python 3.14 TorchScript warning. This is not an equal-parameter or SOTA comparison. See the three records and protocol in the test index. |
| TG-P10 equal parameters | SKIP | Phase 8 parameter counts were approximate (31–52), not exactly matched as required. |
| TG-P11 equal compute | BLOCKED | Profiler FLOPs are incomplete for relevant operators and the external baselines are absent; no equal-compute budget can yet be supported. |
| TG-P12 equal quality | PASS, scoped | The preregistered validation target (0.95) and held-out mean-difference tolerance (0.025) were met by depth-two signature and GRU on all three seeds: each reached 1.000 held-out accuracy. Median CPU latency was 1.979 ms vs 0.452 ms; parameter counts were 43 vs 52. One synthetic task and process-wide RSS limit interpretation. See [protocol](protocols/TG-P12_EQUAL_QUALITY.md), [result](../results/test_gaps/equal_quality.json), and the test index. |
| TG-P13 training throughput | SKIP | Phase 8 records sequences/s and valid tokens/s across three seeds on CPU/CUDA, but not the complete B/D/N grid or XPU classifiers. |
| TG-P14 inference throughput | SKIP | Synchronized warmup/repeated median and p95 were measured at B=1,128 and padded length 24; the registered full grid is incomplete. |
| TG-P15 training memory | SKIP | CUDA peak/incremental allocation and core state/RSS/device peaks are recorded. Full training activation decomposition across the B/D/N grid is absent. |

The CUDA study recorded six small models on one RTX 5080. It found the tiny GRU and Transformer controls faster on this task than the feature-recursive candidates. This does not establish general speed superiority or inferiority outside the exact task/configuration.

## Ablation groups TG-A01 to TG-A05

| Gap | Current result | Evidence and limitation |
| --- | --- | --- |
| TG-A01 clock removal | PASS | Clock-on and zeroed-clock models used equal 59-parameter shapes; both reached 1.000 test accuracy over three seeds. [Record](../results/test_gaps/ablations/TG-A01.json). |
| TG-A02 state dimension | PASS, exploratory | Initial sweep changed readout width and the first fixed-width attempt omitted persistent-buffer registration; both failures remain archived. Protocol-v1.3 fresh-seed run passed all 12 fixed-readout/persistent-projection conditions. Mean test accuracy at widths 2/3/4/6 was 0.9935/1.0000/0.9997/0.9993; projection buffer bytes and state-dict presence were verified. This is not confirmatory evidence. [Initial](../results/test_gaps/ablations/TG-A02.json), [failed fixed-readout attempt](../results/test_gaps/ablations/TG-A02-revised.json), [corrected run](../results/test_gaps/ablations/TG-A02-fixed-readout.json), [protocol](protocols/TG-A01-A05_ABLATIONS.md). |
| TG-A03 parameter count | PASS | Fixed feature map with readout counts 43/81/273/1,041; larger readouts had lower mean accuracy at widths 16 and 64. No accuracy threshold is imposed. [Record](../results/test_gaps/ablations/TG-A03.json). |
| TG-A04 initialization | PASS | Default and Xavier-uniform conditions completed with finite gradients; mean held-out accuracy was 0.999 and 1.000. [Record](../results/test_gaps/ablations/TG-A04.json). |
| TG-A05 sequence length | PASS, exploratory | The infeasible initial attempt remains retained. The v1.1 run completed 12 length/seed conditions with 21,504 training and 6,144 test valid tokens per length and finite outputs/gradients; all 24 raw splits are archived. Mean test accuracy at lengths 8/16/32/64 was 1.000/0.918/0.911/0.948, with substantial seed variation after length 8. No monotonic degradation or general length claim is established. [Failed attempt](../results/test_gaps/ablations/TG-A05-invalid-attempt-1.json), [corrected run](../results/test_gaps/ablations/TG-A05.json), [protocol](protocols/TG-A01-A05_ABLATIONS.md). |

## Device gaps TG-H01–TG-H12

- **TG-H01 LogSignature — BLOCKED:** bounded XPU core probe timed out.
- **TG-H02 E2 — BLOCKED:** bounded XPU core probe timed out.
- **TG-H03 E4 — PASS:** focused CPU parity, states, input gradients, step-wise continuation, and `forward_chunk` parity passed. The initial harness API error remains recorded. [Core record](../results/test_gaps/TG-H03-xpu-e4-rerun.json), [chunk API record](../results/test_gaps/TG-H03-xpu-e4-forward-chunk-api.json).
- **TG-H04 classifiers — BLOCKED:** independent Signature, LogSignature and E2 model probes exceeded 90 seconds; core support is not generalized to classifiers.
- **TG-H05 XPU mixed precision — BLOCKED:** FP16 and BF16 quality/gradient probes exceeded 90 seconds.
- **TG-H06 XPU long sequences — SKIP/partial:** Signature and E4 have exploratory B=1 measurements from N=1024 to N=8192 with finite forward/backward values, RSS and device allocator peaks. The preregistered warmups/repeats and long-sequence batch sweep are incomplete; other XPU cores remain unverified.
- **TG-H07 ROCm/PyTorch — BLOCKED; native HIP API — PASS, narrow scope:** `tests/test_hip_runtime.py` passed device enumeration, 4 MiB allocation, host/device copies, and device memset through the Windows driver's `amdhip64.dll`. The separate AMD ROCm 7.2.1 `hipInfo` probe reported no ROCm-capable device, and PyTorch `2.9.1+rocm7.2.1` reported `torch.cuda.is_available() == False` with zero devices. `offload-arch` identified the Radeon 610M as `gfx1036`, which is absent from the installed SDK target list and AMD's Windows ROCm support matrix. This is not a compiled-kernel, ROCm PyTorch, or training pass. See the [HIP record](../results/test_gaps/platforms/hip-runtime.json) and [full-suite output](../results/test_gaps/platforms/hip-runtime-full-suite.txt).
- **TG-H08–H12 — BLOCKED:** this host has no Apple MPS, WSL Linux distribution, macOS, Intel Arc discrete GPU, or second NVIDIA GPU. Individual inventory artifacts are under `results/test_gaps/platforms/`.

## Learning, ablation, generation, deployment, reproducibility

- **TG-L01–L06 — PASS, exploratory protocol execution:** L01/L02 used a research-only parallel sequence readout from clean commit `e237bb698fadbec9036cf97c07e3c1f5706c12f1`; L03–L06 ran from clean commit `9c8eb74c40c26924c7689f65e404b4de527b7c5c`. The [copy record](../results/test_gaps/learning/registered-copy.json), [copy protocol](protocols/TG-L01-L02_SEQUENCE_COPY.md), [learning record](../results/test_gaps/learning/registered-learning.json), and [learning protocol](protocols/TG-L03-L06_LEARNING_TASKS.md) retain per-seed metrics, controls, and split hashes. Copy exact-match accuracy is near zero at longer lengths; no general learning or superiority claim is made. The sequence readout is not a public autoregressive API, and the model parameter budgets differ.
- **TG-L07 — SKIP:** no autoregressive next-token model interface.
- **TG-A01–A04 — PASS, scoped diagnostics:** the registered mechanism, state-dimension, parameter-count, and initialization ablations were executed on synthetic CPU tasks; A02 is a post-result exploratory rerun with two preserved failed attempts. These experiments do not validate an admitted production KSKBL core or establish broad performance.
- **TG-A05 — PASS, scoped exploratory run:** the corrected capacity-bounded three-seed length sweep completed. The initial capacity failure remains in the record; observed accuracy variation does not establish a general length trend.
- **TG-G01–G04 — SKIP:** there is no autoregressive generation API, decode state or cache.
- **TG-D01/D02 — SKIP:** no stable export target or deployment protocol is admitted. **TG-D03 — BLOCKED:** no Intel NPU target/runtime is available.
- **TG-R01 — PASS:** the complete CPU suite replayed from clean commit `85e033f021ac696178cd2cb8d757e0143d2b8cb1` under Python 3.10.11/PyTorch 2.2.2. CUDA raw-record replay remains a separate follow-up. [Record](../results/test_gaps/reproducibility/clean-replay-python310-torch22.json).

The complete 54-group status register is [`TEST_GAP_REGISTER.csv`](TEST_GAP_REGISTER.csv); test/data link index is [`docs/TEST_DATA_INDEX.md`](../docs/TEST_DATA_INDEX.md). Failure, timeout, skip and not-run evidence remains distinct. No missing platform or interface is represented as a successful test.
