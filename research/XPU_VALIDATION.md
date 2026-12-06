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
| Environment | Isolated XPU environment; workstation path omitted. |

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

## Release wheel smoke — 2026-12-06

The final `kskbl-research 0.0.1` wheel was installed into an isolated target
using the isolated XPU environment (PyTorch 2.15.0+xpu, Intel Graphics). A small
`KSKBLSequenceClassifier` forward/backward smoke did not return within the
60-second bound and was interrupted. It produced no pass or failure result;
the installed-wheel XPU path remains unverified. The full source-tree XPU
suite passed 149 tests with 30 CUDA-only skips in 3.46 seconds on the same
environment.

An instrumented rerun confirmed that the installed-wheel smoke imported the
package, created and moved the classifier to XPU, and created the input
tensor. The call to `model(tokens)` did not return during a further 30-second
bounded wait and was interrupted. No output or gradient result was produced;
this remains unverified rather than a correctness failure.
