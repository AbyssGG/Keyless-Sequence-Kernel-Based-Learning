# Protocol: TG-L03–L06 controlled synthetic learning tasks

## Status and purpose

This is an exploratory capability protocol for attributed sequence
representations already in the repository. Originality approval is not a
prerequisite. Execution PASS means the frozen task, split, baseline, and
measurement protocol completed with finite outputs; it does not mean that a
model learned the task or that KSKBL outperformed a baseline.

## Questions and scope

- TG-L03: Can a classifier retrieve a queried binary value after a controlled
  delay, including a held-out delay bucket?
- TG-L04: How does a classifier perform when its target depends on a cue
  separated from the final query by controlled distractor distances?
- TG-L05: Can a classifier track a binary state updated by set/toggle events,
  including an event order withheld from training and longer sequences?
- TG-L06: How do retrieval results change with stored-item load and controlled
  distractor count before the query?

The fixed feature classifier uses the public depth-two truncated-signature
model with a trainable token embedding and clock channel. The control is a
unidirectional GRU classifier. Parameter counts are recorded and are not
matched; no efficiency or superiority claim will be made. The decision
baselines are count/frequency and exact key-value lookup for recall, a direct
first-cue read for TG-L04, an explicit finite-state reference for TG-L05, and
both count/frequency and exact key-value lookup for TG-L06. Baselines are
computed from input tokens independently of generated labels.

## Frozen task generators and splits

All generators use Python `random.Random` with fixed per-task/per-split seeds.
Each task's train, validation, and test inputs are unique and their serialized
contents are saved with SHA-256 hashes. Labels are balanced within each task
condition; finer TG-L05 transition-count strata can be label-imbalanced.

| Gap | Input and target | Train/validation buckets | Test buckets |
| --- | --- | --- | --- |
| TG-L03 | Four shuffled key/value pairs, a query key, a delay of distractor tokens, then an answer marker; predict the queried binary value. | Delays 2 and 8. | Delays 2, 8, and held-out 32. |
| TG-L04 | Binary cue, repeated random distractors, then a query marker; predict the initial cue. | Distances 8 and 32. | Distances 8, 32, and held-out 128. |
| TG-L05 | Random sequences of SET0, SET1, and TOGGLE events; predict the final state. Train/validation exclude the adjacent order (TOGGLE, SET1). | Lengths 8 and 16 with the seen-order grammar. | At lengths 8, 16, and held-out 32, test the seen-order grammar and a held-out condition requiring at least one adjacent (TOGGLE, SET1) pair; report length, order, and transition-count strata. |
| TG-L06 | Shuffled key/value memory, a controlled number of distractor tokens, then a queried key; predict its stored value. Distance is the number of intervening distractor tokens, not the exact token distance from each stored value. | Loads 2 and 4; distractor counts 4 and 16. | Loads 2, 4, and held-out 8 crossed with distractor counts 4, 16, and held-out 64. |

Each train and test condition has 96 examples, and each validation condition
has 48 examples. Labels are balanced within each condition. The TG-L05 held-out
order is absent from train and validation, and its test condition requires
that order; length-by-order-by-transition-count strata are reported and may be
label-imbalanced. There are three fixed seeds: 20261231, 20261232, and
20261233. No test result selects a checkpoint or changes the training
schedule.

## Models, budget, metrics, and stopping

- Models: depth-two `KSKBLSequenceClassifier` (`embedding_dim=4`, clock
  enabled) and a GRU (`embedding_dim=4`, `hidden_size=16`).
- Optimizer: Adam; learning rate 0.03 for signature and 0.01 for GRU.
- Training: 40 epochs, batch size 64, fixed split, no early stopping,
  scheduler, or hyperparameter search.
- Seeds initialize model weights and data generation separately; each model
  uses the same task split for a given seed.
- Report train/validation/test loss and accuracy per bucket, parameter count,
  gradient norm, update count, wall time, and baseline results. Report mean
  and sample standard deviation across the three seeds; retain per-seed rows.
- Stop a condition on non-finite loss, output, gradient, or parameters and
  retain it as FAIL with the raw record. No accuracy threshold is imposed;
  the experiment tests a capability boundary and records negative results.
- Run on CPU with one intra-op thread. No accelerator timing is claimed.

## Reproduction

```shell
python -m experiments.synthetic.registered_learning_capabilities --output-prefix results/test_gaps/learning/registered-learning
```

The command writes one experiment record, raw split JSON per seed, and a text
summary. The record contains commit, worktree state, source hashes, exact
configuration, environment, commands, metrics, and split hashes.
