# Intel XPU validation

## Environment

| Field | Value |
| --- | --- |
| Date | 2026-12-06 |
| Operating system | Windows 11 |
| CPU | Intel Core Ultra 7 270K Plus |
| Python | 3.14.7 |
| PyTorch | 2.15.0+xpu |
| Device | Intel Graphics |
| Intel graphics driver | 32.0.101.9033 |
| Environment | `D:\py\.venvs\kskbl-xpu` |

The XPU backend was available in this environment. The separately installed
CUDA and CPU environments were not modified by this check.

## Verified path

The truncated-signature core passed an XPU-specific CPU parity and streaming
test. The test compares prefix features, recurrent state, input gradients,
and two-chunk output on a small fixed input.

```text
python -m pytest -q tests/test_xpu_execution.py
1 passed

Full suite in the XPU environment:
149 passed, 30 skipped
```

The full-suite skips are CUDA-specific checks. The focused test also passed
independently in 3.64 seconds after XPU initialization.

## Unverified paths

The XPU log-signature path and a small end-to-end classifier did not return
within bounded waits in earlier probes. A focused E2/E4 sketch-core probe
also did not return within 90 seconds and was interrupted. These attempts are
not counted as passed or failed correctness results. The E2/E4 probe was not
retained in the normal test suite because it would cause that suite to block
on the current XPU stack.

XPU validation therefore remains limited to the truncated-signature core.
The log-signature core, TensorSketch cores, classifiers, mixed precision,
long sequences, performance, and peak memory remain unverified on XPU. No
claim is made that those paths are generally unsupported; the current stack
did not complete the bounded probes.
