# TG-A01–A05 preregistered ablation protocol

Status: preregistered before executing these ablations. The selected methods
are attributed PyTorch implementations already present in the repository;
formal originality approval is not required for a scoped diagnostic.

Revision 1.1 (2026-12-07), before any valid TG-A05 measurements: the initial
length-8 budget requested more unique reversal pairs than exist in the sample
space. That failed attempt is retained in
`results/test_gaps/ablations/TG-A05-invalid-attempt-1.json`; no model training
or outcome inspection occurred. The A05 token budgets below are reduced to a
feasible count, with the derivation and next-run bounds frozen before retry.

Revision 1.2 (2026-12-07): the first TG-A02 run changed the signature feature
width and trainable linear readout width together, so it did not satisfy the
register's fixed-readout-capacity condition. Its measurements remain in
`results/test_gaps/ablations/TG-A02.json` but are reclassified as `FAIL` for
TG-A02 acceptance. A revised exploratory repetition uses a fixed 13-dimensional
non-trainable projection into the same linear readout for every state width and
fresh seeds `20261281`, `20261282`, and `20261283`. This is a post-result
protocol correction, not a preregistered confirmation.

Revision 1.3 (2026-12-07): review of the revision 1.2 result found that its
fixed projection was a plain tensor attribute rather than a registered module
buffer. The record therefore reports zero buffer bytes and the projection is
absent from `state_dict`; retain this complete run as `FAIL` for protocol
acceptance in `results/test_gaps/ablations/TG-A02-revised.json`. The runner now
requires the projection to be a registered buffer present in `state_dict`,
records its shape/hash/bytes, and checks the fixed readout width and trainable
readout parameter count. A fresh post-result exploratory rerun uses seeds
`20261291`, `20261292`, and `20261293`; it remains exploratory rather than a
confirmatory test.

## Shared task, data, and run rules

- TG-A01–A04 use the registered variable-length order generator in
  `experiments/synthetic/variable_length_order.py`. Each length is 8–24, token
  IDs 1 and 2 define the label (`1` iff token 1 appears first), IDs 3/4 are
  distractors, and 0 is padding. Use train/test split seeds
  `20261261`, `20261262`, `20261263`; each seed has 2,048 train and 1,024 test
  examples sampled as unique, balanced reversal pairs.
- TG-A05 uses fixed lengths 8, 16, 32, and 64 from the same token rule. For
  every seed and length, use exactly 21,504 training tokens and 6,144 test
  tokens by choosing the corresponding even sequence counts; all pairs are
  unique across train and test. Use seeds `20261271`, `20261272`, `20261273`.
  At length 8 this is 1,344 train and 384 test reversal pairs. The maximum is
  `L*(L-1)*2^(L-3)` distinct pairs, or 1,792 at L=8; the protocol requests
  1,728 total. The generator must reject any request exceeding that bound and
  stop after a finite proposal limit.
- Every condition uses full-batch Adam, learning rate 0.03, and 201 updates.
  There is no hyperparameter search or early stopping. One CPU thread is used.
  Conditions share the seed's data. Condition order alternates by seed.
- There is no accuracy threshold: `PASS` means the registered measurement
  completed with finite outputs/gradients and a complete raw record. Negative
  quality outcomes remain valid evidence and are not concealed.

## Registered ablations

### TG-A01: remove one mechanism

Use the depth-two signature classifier with embedding width 3 and a four-
dimensional path. Compare the standard constant clock increment against a
zeroed clock channel. The core, embedding, readout dimensions, initialization,
data, and optimizer are identical; both conditions have the same trainable
parameter count. The zeroed channel carries no position information. Report
quality, parameters, latency, working set, and the fixed-state/activation
memory measures below.

### TG-A02: state dimension

Use depth-two signature models with embedding dimensions 2, 3, 4, and 6,
with the constant clock channel enabled. Map each core feature vector through
a seed-fixed, non-trainable projection to 13 dimensions before the same
trainable linear readout. The projection is identity at 13 core features and a
seeded Gaussian matrix scaled by `1/sqrt(feature_width)` for larger states.
Record its hash and buffer bytes. This holds trainable readout capacity
constant while changing the mathematical state dimension; embedding parameter
count still changes and is reported. Use the fresh seeds above for the revised
run. Report state elements/bytes per sequence and batch, feature width,
autograd-saved tensor bytes, activation-output bytes, quality, latency, and
process working set.

### TG-A03: parameter count

Hold the depth-two signature feature map fixed at embedding dimension 3 with
no clock. Compare a direct linear readout with ReLU readout widths 4, 16, and
64. This changes trainable readout capacity only; report achieved parameter
counts and the same quality/resource measures.

### TG-A04: initialization

Hold the depth-two signature classifier fixed at embedding dimension 3 with
no clock. Compare PyTorch default initialization with Xavier-uniform matrix
weights and zero linear biases; reset the padding embedding row to zero in
both cases. Pair data and seeds, and report initial/final loss, gradient
finiteness, held-out quality, and resources.

### TG-A05: sequence length

Train the fixed depth-two signature classifier (embedding dimension 3, no
clock) at lengths 8, 16, 32, and 64. Keep the train and test valid-token
budgets fixed at 21,504 and 6,144 tokens respectively, use 201 updates per
condition, and record the resulting sequence counts, accuracy, latency, state
bytes, autograd-saved tensor bytes, activation-output bytes, and working set.
This controls token budget and target rule; lengths change the number of
examples by design.

## Common measurements and archive contract

For every condition/seed, record train/test loss and accuracy, parameter and
buffer bytes, train time and throughput, 5 warmups plus 31 CPU latency samples
at batch 128, sampled process working set at start and after every optimizer
update, core feature/state width, and autograd-saved tensor bytes at the peak
update. Also report the full-sequence core-feature output byte count as an
activation-size lower-bound proxy. Saved-tensor bytes include tensors retained
by autograd and are not a total peak-memory measure. Process RSS is process-
wide and includes allocator retention; do not attribute it to one condition
as an isolated peak.

Store the exact commit, initial worktree state, command, software/hardware,
source hashes, seeds, configurations, raw split data and hashes, per-seed
metrics, summary mean/population SD, and any failed condition. A condition
failure remains in the result and is not retried away. Use one test ID per
command so result artifacts can be committed and each subsequent run can
start from a clean tree.

Run one test ID at a time. After preserving its result and split JSON in the
artifact manifest, commit them before starting the next ID so every run can
record a clean worktree at start. Example:

```powershell
.\.venv\Scripts\python.exe -m experiments.synthetic.registered_ablations --test-id TG-A01
```

For the revised A02 exploratory run, use its fresh seed set and separate
output path:

```powershell
.\.venv\Scripts\python.exe -m experiments.synthetic.registered_ablations --test-id TG-A02 --seeds 20261281 20261282 20261283 --output results/test_gaps/ablations/TG-A02-revised.json
```

For the corrected A02 buffer-persistence rerun, use a new fresh seed set and
separate output path:

```powershell
.\.venv\Scripts\python.exe -m experiments.synthetic.registered_ablations --test-id TG-A02 --seeds 20261291 20261292 20261293 --output results/test_gaps/ablations/TG-A02-fixed-readout.json
```

Run A03, A04, and A05 separately with their default preregistered seeds,
committing each result and manifest update before the next invocation.
