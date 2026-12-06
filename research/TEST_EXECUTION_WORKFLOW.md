# Test execution workflow

## Purpose

Use this workflow to execute the open items in `TEST_GAP_REGISTER.csv`. The
register currently contains 54 validation groups. A group can expand into
many parameter combinations, random seeds, and device runs. The 54 count is
not a count of individual test cases.

## Status values

Update the register with one of these values:

| Status | Meaning |
| --- | --- |
| Not started | No execution has been recorded. |
| In progress | A protocol is frozen and a run is active. |
| Verified | The acceptance criteria passed and the evidence artifact is present. |
| Failed | A test completed and contradicted an expected property. Preserve the failure and diagnose it. |
| Unverified (timeout) | The run did not finish within its declared time limit. This is neither a pass nor a correctness failure. |
| Blocked | A required dependency, compiler, resource, or implementation interface is missing. |
| Unavailable on current host | The required hardware or operating system is not available. |
| Not applicable | The test requires a model or interface that does not exist yet. |
| Deferred | The test belongs to a later implementation or deployment phase. |

Never change a row to `Verified` based only on code inspection, a skipped
pytest case, a timeout, or an unrelated run.

## Execution stages

### 1. Select and scope a gap

Choose a register ID. Check its status, priority, blockers, and planned result
path. Do not start a blocked or not-applicable item as if its prerequisite
already existed. Record the actual prerequisite needed to unblock it.

### 2. Freeze a protocol

Before generating evaluation results, create
`research/protocols/<gap-id>.md`. Record:

- The question and the exact property or comparison being tested.
- Input schema, generator or dataset source, license, and split construction.
- Sequence lengths, dimensions, batch sizes, dtypes, masks, and state rules.
- Seeds and the number of independent runs.
- Models, baselines, parameter and compute budgets, and optimizer settings.
- Metrics, acceptance tolerances, statistics, warmups, and repeat counts.
- Hardware, operating system, Python, PyTorch, driver, and backend versions.
- A timeout/resource limit and the conditions that stop a run.
- The exact command and intended raw-result path.

Do not inspect test labels while tuning. For generated data, commit the
generator and record split seeds and hashes. For external data or baselines,
record the original source and license before use.

### 3. Verify the implementation path

Run the relevant unit tests and the full CPU suite before a long experiment.
Run the device-specific tests only in an environment where that backend is
available. For a new backend path, begin with a bounded smoke test. Keep a
timeout outside the default suite if the operation can block the entire test
run.

When a test fails, preserve the command, traceback, inputs, seed, and device
metadata. When it times out, record the elapsed wait and mark the row
`Unverified (timeout)`; do not label it passed or failed.

### 4. Run the experiment

Use the same frozen protocol for all compared models. Seed data generation
and model initialization separately. Synchronize accelerator work before and
after timed samples. Separate compile time from steady-state latency. Record
median and p95 when there are enough repeated samples, and include raw
samples when practical.

For a clean-commit replay, first confirm that the working tree is clean. Write
benchmark JSON outside the repository so the first output does not make the
second run appear dirty:

```powershell
$runDir = Join-Path $env:TEMP "kskbl-clean-replay"
New-Item -ItemType Directory -Force $runDir
python -m benchmarks.sequence_core --device cuda --output (Join-Path $runDir "sequence_core_device_performance.json")
python -m experiments.synthetic.phase8_accelerator_evaluation --output (Join-Path $runDir "phase8_cuda_evaluation.json")
git status --porcelain
```

The repository status must still be clean at the time the records capture
Git metadata. Verify `git_commit`, `working_tree_dirty`, and every source hash
before copying the outputs into a commit-specific directory under
`results/test_gaps/`.

### 5. Save raw evidence

Store results under the `planned_artifact` path from the register. Keep raw
CSV or JSON separate from summaries. Each experiment record must include:

- Register ID and protocol path.
- Git commit and dirty-tree state.
- Source hashes for the implementation, generator, evaluator, and config.
- Hardware and software metadata required by the project experiment protocol.
- Seeds, shapes, dtype, masks, update counts, and compiler mode.
- Warmups, synchronization method, repeats, raw samples, and statistics.
- Actual output, errors, skipped paths, and resource limits.

Do not replace failed or earlier data. Use a new run ID or commit-specific
directory so that the history remains auditable. Generate figures from the
raw files.

### 6. Review and update the register

Before marking a group `Verified`, check that:

1. The frozen acceptance criteria passed.
2. The recorded command reproduces the artifact.
3. Source hashes match the checked-out files.
4. Data splits, seeds, and baselines follow the protocol.
5. No timeout, skip, or unavailable platform is presented as a pass.
6. The result summary states uncertainty and scope limits.

Then update the row's status and artifact path. Add the result to
`research/RESEARCH_LOG.md`, summarize material changes in
`research/TEST_COVERAGE.md`, and commit the raw data and records. For a
`Failed`, `Blocked`, `Unavailable on current host`, or `Not applicable` row,
record the reason and the next condition that could change the status.

## Recommended order

1. Complete correctness groups `TG-C01`–`TG-C07` on CPU and CUDA before
   expanding performance claims.
2. Resolve or document the XPU groups `TG-H01`–`TG-H06` with bounded isolated
   probes.
3. Run the performance and baseline groups `TG-P01`–`TG-P15` after freezing
   the shape grid and comparison budgets.
4. Freeze task protocols and run learning groups `TG-L01`–`TG-L07`.
5. Run ablations `TG-A01`–`TG-A05` only after defining which candidate
   mechanisms are in scope.
6. Schedule platform groups `TG-H07`–`TG-H12` when those systems are
   available.
7. Keep `TG-G01`–`TG-G04` and `TG-D01`–`TG-D03` deferred until a generation
   model or deployment interface exists.
8. Finish with `TG-R01` from a clean, recorded commit.

The owner must preserve the current originality and attribution decisions.
Test completion does not establish novelty or superiority.
