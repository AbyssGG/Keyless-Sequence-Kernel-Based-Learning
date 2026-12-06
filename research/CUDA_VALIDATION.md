# CUDA validation

## Scope

This record covers correctness tests, a core-level CUDA benchmark, and a small
matched-budget learning comparison. It does not establish algorithm
originality or a general performance advantage.

## Environment

| Field | Value |
| --- | --- |
| Date | 2026-12-06 |
| Operating system | Windows 11 |
| CPU | Intel Core Ultra 7 270K Plus |
| Python | 3.14.7 |
| PyTorch | 2.15.0+cu132 |
| PyTorch CUDA runtime | 13.2 |
| NVIDIA driver | 621.24; CUDA UMD 13.5 |
| GPU | NVIDIA GeForce RTX 5080, 16 GB |
| Compute capability | 12.0 (`sm_120`) |
| CUDA environment | Isolated CUDA environment; workstation path omitted. |
| Captured Git revision | `e0676155dad0d4c92494f2c68973ccd6e6501235` |
| Working tree at run time | Dirty; source hashes are in each JSON record |

The CUDA PyTorch wheel is isolated from the project's CPU-only environment.

## Reproduction

Run these commands from the repository root with the CUDA environment active:

```shell
python -m pytest -q
python -m benchmarks.sequence_core --device cuda --output results/sequence_core_device_performance.json
python -m experiments.synthetic.phase8_accelerator_evaluation --output results/phase8_cuda_evaluation.json
```

## Correctness results

The CUDA tests cover four feature cores: truncated signature, log-signature,
selective TensorSketch, and recursive TensorSketch. They check CPU/CUDA output
and state parity, input-gradient parity, chunked execution, empty and single
token inputs, zero increments, bounded length-512 paths, FP16 and BF16 core
execution, and classifier autocast. Signature, log-signature, and selective
TensorSketch classifiers also have CPU/CUDA logit and parameter-gradient
parity checks. Classifier state-dict round trips run on CPU and CUDA.

Actual results:

```text
CUDA environment: python -m pytest -q
181 passed, 1 skipped

Focused CUDA and checkpoint modules:
35 passed
```

The one skip is the Intel XPU-only test. The separate CPU-only environment
reported 148 passed and 31 expected accelerator skips. See
`TEST_COVERAGE.md` for the three-environment matrix.

## Release wheel verification — 2026-12-06

Re-ran the full suite from the current worktree with the CUDA environment:
181 passed, 1 Intel XPU-only test skipped. Installed the release wheel
`kskbl_research-0.0.1-py3-none-any.whl` into a separate target directory and
ran `KSKBLSequenceClassifier`, `LogSignatureSequenceClassifier`, and
`SelectiveTensorSketchSequenceClassifier` on the NVIDIA GeForce RTX 5080.
Each model produced finite logits with shape `[2, 3]` and finite parameter
gradients. The wheel SHA-256 was
`4895cb54c124642684df502032817cc8a701e919b3df64561b877dbde1c0304b`.
This verifies the tested CUDA path for this wheel and configuration; it does
not establish general model quality or CUDA performance.

## Core benchmark

`results/sequence_core_device_performance.json` records 24 conditions: four
cores, batch sizes 1 and 4, sequence lengths 32, 128, and 512, and separate
forward and forward/backward measurements. Each condition used three warmups
and 15 synchronized samples in eager mode. The record includes median,
nearest-rank p95, min, max, sample values, throughput, peak allocated memory,
final recurrent-state bytes, parameter count, and parameter/buffer bytes.

For batch size 1 and length 512, median forward latency was 251.76 ms for the
signature core, 97.12 ms for log-signature, 218.09 ms for E2, and 367.84 ms
for E4. These figures show that the current eager, token-recursive reference
implementations are slow on this device. They do not compare optimized
kernels or quality-matched models. Peak allocated bytes at this shape are
recorded in the JSON and include the allocator's measured high-water mark;
they are not total process memory.

At this shape, final recurrent states occupied 160, 24, 24, and 116 bytes
for signature, log-signature, E2, and E4 respectively. Forward allocator
peaks were 436,224, 299,520, 367,104, and 394,240 bytes. Forward/backward
peaks were 2,081,792, 1,353,216, 2,469,376, and 4,330,496 bytes. These are
core-only allocator measurements for batch size 1; the raw JSON also records
batch size 4 and the other sequence lengths.

## Learning comparison

`results/phase8_cuda_evaluation.json` repeats the existing variable-length
order task on CUDA. It uses the same three data seeds, disjoint train/test
reversal pairs, six compact models, and 201 full-batch Adam updates per
condition. The JSON records loss, accuracy, parameter and buffer size,
training time and throughput, peak allocated memory, and synchronized
classifier latency for batch sizes 1 and 128.

Mean test accuracy over three seeds was 0.99 for depth-two signature and 1.00
for log-signature, E2 R=4, E2 R=8, and GRU. The 44-parameter Transformer
control averaged 0.50. At batch size 1, mean median latency was 7.45 ms for
signature, 4.27 ms for log-signature, 8.89 ms for E2 R=4, 8.97 ms for E2
R=8, 0.20 ms for GRU, and 0.75 ms for the Transformer. On this one task,
the KSKBL feature classifiers were slower than the small GRU. The Transformer
did not learn the task, so its latency is not a quality-matched comparison.

This is a small synthetic classifier study, not a language-model result. The
parameter counts are similar but not equal, and the experiment does not match
FLOPs. The results do not establish broad learning ability or performance
superiority.

## Limits

- One RTX 5080 and one Windows software stack were tested.
- Core timings include Python-level recurrence and eager operator launch
  overhead. A compile smoke test raised `TritonMissing` on the Windows CUDA
  environment, so compiled latency and compile time are unavailable. Custom
  kernels were not evaluated.
- The core benchmark did not measure FLOPs, energy, or external baselines.
- The learning comparison does not include Mamba, Mamba-2, RWKV, RetNet, or an
  optimized Transformer baseline.
- The task models are sequence classifiers. Prefill, token decode, KV-cache,
  and time-to-first-token measurements do not apply to these models.
- Mixed-precision tests check finite execution, not training-quality parity.
- These results do not establish support for other NVIDIA devices, Intel XPU
  sketch cores, ROCm, or Apple MPS.
