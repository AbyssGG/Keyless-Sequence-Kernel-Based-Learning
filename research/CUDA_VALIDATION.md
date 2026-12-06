# CUDA correctness validation

## Scope

This validation checks that the current native PyTorch implementations run on
CUDA and preserve their CPU reference behavior for small inputs. It is a
correctness check, not a CUDA performance benchmark.

## Environment

| Field | Value |
| --- | --- |
| Date | 2026-12-06 |
| Operating system | Windows 11 |
| Python | 3.14.7 |
| PyTorch | 2.15.0+cu132 |
| PyTorch CUDA runtime | 13.2 |
| NVIDIA driver | 621.24; CUDA UMD 13.5 |
| GPU | NVIDIA GeForce RTX 5080, 16 GB |
| Compute capability | 12.0 (`sm_120`) |
| NumPy | 2.5.5 |
| CUDA environment | Isolated at `D:\py\.venvs\kskbl-cuda` |
| Repository base revision | `7b8ac02` |
| CUDA test source SHA-256 | `9F88C32EFBDE47BE336B468F8BDBE2DB4C07394BAD3028C8E48DFEEAF7CA138D` |

The existing CPU-only environment was not modified. The CUDA wheel was
installed in a separate virtual environment from the official PyTorch CUDA
wheel index:

```shell
python -m pip install torch==2.15.0+cu132 --index-url https://download.pytorch.org/whl/cu132
```

## Checks

The CUDA test module covers:

- CPU/CUDA forward outputs and recurrent states for the truncated signature,
  log-signature, selective TensorSketch, and recursive TensorSketch cores.
- CPU/CUDA input-gradient agreement and finite gradients for each core.
- Full-sequence versus two-chunk output equivalence on CUDA.
- CPU/CUDA logits and parameter-gradient agreement for the signature,
  log-signature, and selective TensorSketch classifiers.
- Finite forward values and gradients for FP16 and BF16 core execution and
  CUDA autocast classifier execution.

Results on the CUDA environment:

```text
python -m pytest -q tests/test_cuda_execution.py
21 passed
python -m pytest -q
167 passed
```

The full suite also passed in the unchanged CPU-only environment:

```text
145 passed, 22 skipped
```

All 22 skips are CUDA-only tests, as expected when running the CPU build.
Pyink, Mypy, and Pylint checks passed for `tests/test_cuda_execution.py`; the
Pylint score was 10.00/10.

## Limits

The tests cover one RTX 5080 and small correctness inputs. They do not measure
CUDA latency, throughput, peak allocated memory, energy, long-sequence
stability, full training convergence, or performance relative to optimized
baselines. They do not establish support for other NVIDIA devices, Intel XPU,
ROCm, or Apple MPS. FP16 and BF16 checks establish finite execution only; they
do not establish model-quality parity under mixed-precision training.
