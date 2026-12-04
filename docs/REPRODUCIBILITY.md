# Reproducibility

## Current status

The repository has no Git metadata, so the recorded commit ID is null. Do not
infer authorship or history from filesystem timestamps. Add Git tracking under
the project owner's normal process before treating later results as commit
reproducible.

The recorded K0 reference run used Python 3.14.7 and PyTorch 2.15.0+cpu on
Windows 11, build 26200. The processor is an Intel Core Ultra 7 270K Plus with
24 logical processors and AVX2 support. Windows reported 47.4 GiB of physical
memory, an Intel Graphics device, and an NVIDIA GeForce RTX 5080. The
experiment used CPU only. CUDA and XPU were unavailable in the installed CPU
wheel; neither accelerator was tested.

## Commands

From the repository root, create a virtual environment and install the project:

    python -m venv .venv
    .venv\Scripts\python -m pip install -r requirements-cpu.lock
    .venv\Scripts\python -m pip install -e . --no-deps
    .venv\Scripts\python -m pytest
    .venv\Scripts\python -m experiments.synthetic.lag_one

The synthetic probe fixes its random seed, uses fixed train and test tensors,
and records PyTorch, Python, operating system, CPU, physical memory, device
availability, dtype, configuration, date, commit ID, and training-time
metadata with its measured loss values. Its raw output is
results/lag_one_cpu.json.

The latest K1 verification on this checkout reported 48 Pytest cases passed
in 2.31 seconds. Pyink left the two new Python files unchanged. Pylint rated
the checked source at 10.00/10. Mypy found no issues in nine source files.
The test run emitted a PyTorch warning because NumPy is not installed; the
K1 diagnostic does not use NumPy. An earlier dependency check reported no
broken requirements; pip check was not rerun in the K1 pass. The suite includes
equation-level regression checks for two documented K0 prior-art subcases.
These tests do not validate a novel architecture. It now also includes the
exact K1 finite-horizon closure counterexample. The suite includes CPU
float16, bfloat16, float32, and float64 recurrence checks, but does not measure
mixed-precision training or performance. The earlier K0 synthetic experiment
emitted the same missing-NumPy warning; neither diagnostic uses NumPy.

## Evidence boundaries

The K0 diagnostic uses an eager Python recurrence loop. It does not implement
an associative parallel scan, a fused kernel, or an optimized device path.
Its latency must not be compared with optimized attention or state-space
implementations. The synthetic lag-one probe checks that gradients can tune a
simple memory timescale. With seed 20261204, the held-out mean squared error
was 0.0301, compared with 0.9973 for a zero predictor. This one-seed toy task
does not establish general sequence-learning capability or architectural
advantage.

No Intel XPU, CUDA, MPS, mixed-precision, OpenVINO, or cross-platform result is
claimed unless an experiment records that device and its runtime versions.
