# TG-A01–A05 preregistered ablation protocol

Status: preregistered before executing these ablations. The selected methods
are attributed PyTorch implementations already present in the repository;
formal originality approval is not required for a scoped diagnostic.

## Shared task, data, and run rules

- TG-A01–A04 use the registered variable-length order generator in
  `experiments/synthetic/variable_length_order.py`. Each length is 8–24, token
  IDs 1 and 2 define the label (`1` iff token 1 appears first), IDs 3/4 are
  distractors, and 0 is padding. Use train/test split seeds
  `20261261`, `20261262`, `20261263`; each seed has 2,048 train and 1,024 test
  examples sampled as unique, balanced reversal pairs.
- TG-A05 uses fixed lengths 8, 16, 32, and 64 from the same token rule. For
  every seed and length, use exactly 32,768 training tokens and 8,192 test
  tokens by choosing the corresponding even sequence counts; all pairs are
  unique across train and test. Use seeds `20261271`, `20261272`, `20261273`.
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
with the constant clock channel enabled. This changes the mathematical state
dimension and downstream feature width; parameter count is recorded rather
than falsely held constant. Report state elements/bytes per sequence and batch,
feature width, autograd-saved tensor bytes, activation-output bytes, quality,
latency, and process working set.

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
budgets fixed at 32,768 and 8,192 tokens respectively, use 201 updates per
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

Repeat the command with `TG-A02` through `TG-A05` after committing the prior
run's output and manifest update.
