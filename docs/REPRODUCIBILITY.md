# Reproducibility

## Published source snapshot

The public GitHub pre-release `v0.0.1` points to commit
`7ea3c5dafeeaf6cf90a141b269dec8e5baeabfab`. Its source archive is recorded at
[Zenodo DOI 10.5281/zenodo.24899866](https://doi.org/10.5281/zenodo.24899866).
The record was created manually because GitHub-to-Zenodo automatic archival
could not load the citation metadata. The Zenodo record uses MIT. At the time
of this release, first-party source files used Apache-2.0 OR MIT. Current
first-party source code remains under those terms; first-party documentation
is additionally offered under CC BY 4.0, and first-party research data is
dedicated under CC0 1.0. See [`LICENSE.md`](LICENSE.md) and
[`DATA_LICENSE.md`](../DATA_LICENSE.md). These later terms do not change the
archived snapshot. The archive does not include a wheel or model weights.

The historical K0 diagnostic information below is retained as a record of
that earlier experiment. Use [`RELEASE_READINESS.md`](../research/RELEASE_READINESS.md)
and [`TEST_COVERAGE.md`](../research/TEST_COVERAGE.md) for the v0.0.1
validation snapshot and its boundaries.

## Historical K0 diagnostic environment

Git is initialized. The diagnostic test run recorded below used source at
commit `c75c4a21101173e9808df137a529a116bf0a7328`; the working tree also
contained uncommitted research-document changes. Do not infer authorship or
history from filesystem timestamps. Earlier candidate research predates Git
initialization and has no contemporaneous commits.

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

The latest full test run was executed on 2026-12-05 with
`.venv\Scripts\python.exe -m pytest -q`. Pytest reported 68 passed in 2.25
seconds, using Python 3.14.7 and PyTorch 2.15.0+cpu. The suite covers K0–K3
diagnostics, their stated mathematical witnesses, and prior-art regression
checks. K4–K8 have no core implementations; K8 has a separate NumPy identity
witness. No accepted KSKBL core exists, so this run does not complete Phase 5
for a KSKBL algorithm or establish originality.

The same review ran `research/candidates/K10/verify_pooling_identity.py` with
Python 3.14.7 and NumPy 2.5.5. The direct/streaming, direct/chunked,
associativity, and permutation checks had maximum absolute errors of
0, 2.22e-16, 0, and 2.22e-16, respectively. These checks cover one seeded
float64 diagnostic of a rejected pooling identity; they are not a core test,
learning experiment, benchmark, or originality evidence. Pyink left the
script unchanged, and Pylint rated it 10.00/10.
Earlier test and static-analysis results remain as historical records.

The K0 experiment record has `git_commit: null` because that experiment ran
before Git initialization. That historical value is accurate; it does not
mean the current checkout lacks Git metadata. The experiment is a one-seed
CPU sanity check of a rejected diagnostic and does not complete Phase 6 for
KSKBL.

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
