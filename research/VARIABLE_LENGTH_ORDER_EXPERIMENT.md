# Variable-length order-learning experiment

## Research question

Can the implemented depth-two signature feature maps learn an order-sensitive
rule on independently sampled, variable-length sequences, beyond the earlier
20-sequence permutation universe?

This experiment evaluates learning behavior. It does not test algorithmic
originality, general-purpose capability, or runtime efficiency. The truncated
signature is an attributed baseline. The log-signature and selective
TensorSketch variants are attributed adaptations of established signature
features and sketching methods.

## Task and data

Each sequence has a length sampled uniformly from 8 through 24. It contains
exactly one token `A`, exactly one token `B`, and random distractor tokens
`C` or `D` at all remaining positions. The binary label is 1 if `A` appears
before `B`; otherwise it is 0. The task depends on order, not token counts.

Each independently sampled sequence is paired with its reversal. A reversal
has the same token-count vector and the opposite label. The training split has
1,024 pairs (2,048 sequences); the test split has 512 pairs (1,024 sequences).
Pair keys are deduplicated across both splits, so neither a sequence nor its
reversal can cross the split. Sequences are padded to length 24 with token ID
0 and passed with explicit lengths. Padding has a fixed zero embedding, and
no clock coordinate is appended.

The generator uses Python's seeded `random.Random`; model initialization uses
the same per-run seed. The paired construction gives exactly balanced labels
and a 50% accuracy ceiling for any deterministic classifier that depends only
on token counts. This ceiling is a task property, not an estimated model
result.

## Conditions

All neural conditions use trainable 3-dimensional token embeddings and a
two-class linear readout. They use the same train/test examples, initialization
seed, full-batch training, Adam optimizer, 201 epochs, and learning rate 0.03.

| Condition | Feature map | Feature width |
| --- | --- | ---: |
| Signature | Exact truncated signature, depth 2 | 13 |
| Log-signature | Exact depth-2 log-signature coordinates | 7 |
| E2, R=4 | Exact area plus width-4 TensorSketch of the symmetric term | 11 |
| E2, R=8 | Exact area plus width-8 TensorSketch of the symmetric term | 15 |

The dimensions follow from path dimension 3 and the implemented feature
definitions. These are not parameter-matched conditions. Feature widths and
trainable parameter counts are reported so readers can interpret the
comparison. A constant class predictor has 50% test accuracy because every
test split is balanced; a count-only predictor cannot distinguish a sequence
from its reversal.

## Reproducibility

The fixed run seeds are 20261211, 20261212, and 20261213. The experiment
records every run, initial and final training loss, train and test accuracy,
parameter counts, feature widths, software versions, CPU metadata, Git
revision, working-tree state, and SHA-256 hashes for the implementation
sources. CPU execution uses one PyTorch thread. No accelerator or latency
measurement is included.

## Interpretation rules

- Report per-seed results and their arithmetic mean and population standard
  deviation.
- Do not treat a result on this synthetic task as evidence of broad
  generalization, long-range recall, or performance superiority.
- Attribute signature and TensorSketch mechanisms to their prior research.
- Interpret any E2 difference as a task-specific feature-allocation result.
- Retain failures, including failure to fit the training data.
- Do not tune hyperparameters after examining these test results.

The experiment is implemented in
`experiments/synthetic/variable_length_order.py`. Raw results are written to
`results/variable_length_order.json`.

## Observed results

The preregistered run completed on CPU with Python 3.14.7, PyTorch 2.15.0+cpu,
Windows 11, and an Intel Core Ultra 7 270K Plus. Each model used one PyTorch
thread. The per-seed held-out accuracies were:

| Condition | Feature width | Trainable parameters | Seed 20261211 | Seed 20261212 | Seed 20261213 | Mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Signature | 13 | 43 | 1.0000 | 0.9961 | 1.0000 | 0.9987 |
| Log-signature | 7 | 31 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| E2, R=4 | 11 | 39 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| E2, R=8 | 15 | 47 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

All conditions reached 1.0 training accuracy except the depth-two signature
condition at seed 20261212 (0.9937). E2 with R=4 used fewer feature coordinates
and trainable parameters than the exact signature baseline while matching
test accuracy on these three runs. The established log-signature condition
used fewer coordinates and parameters than both and also reached 1.0 test
accuracy. E2 therefore showed no advantage over the log-signature condition
in this experiment.

This result improves on the earlier finite permutation check because the
test contains 1,024 independently sampled sequences per seed and shares no
reversal pair with training. It remains one synthetic rule with fixed model
dimensions and training settings. It does not establish broad generalization,
long-range recall, a runtime benefit, or originality. The raw result contains
per-run losses, hardware metadata, Git state, and source hashes. The initial
direct-file invocation failed before importing the experiment and produced no
data; the successful run used `python -m` from the repository root.
