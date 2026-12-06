# Associative-recall experiment

## Research question

Can the attributed causal signature feature model retrieve a value from a
sequence of key-value bindings when the query key appears at the end, and how
does performance change between depth-two features and a depth-three full
signature?

This evaluates learning behavior of established signature features. It does
not test originality. The depth-three condition tests whether an additional
interaction order helps on a task that binds a key to a value and then
conditions the output on a later query key.

## Task and data construction

Each example contains four distinct key tokens, each paired with one of four
value tokens, followed by a query marker and one of those keys:

```text
key_1, value_1, ..., key_4, value_4, query_marker, query_key
```

The target is the value paired with `query_key`. Keys are sampled from a
vocabulary of 16 tokens. For each sampled four-key set and query key, the
generator creates a quartet of examples. Each example uses all four value
tokens exactly once, while cyclically permuting their bindings across the
four keys. The query key therefore selects each of the four value classes
once across the quartet.

All four examples in a quartet have the same token-count vector and all four
labels. Consequently, any classifier that sees only token counts has exactly
25% accuracy within each quartet. This is a task-construction property, not
an empirical result. Pair order is randomized per quartet, and the query key
is appended after all bindings.

The training split contains 1,024 key-set groups (4,096 examples). The test
split contains 256 groups (1,024 examples). A key set cannot appear in both
splits, and all examples within a group stay together. Individual key tokens
can occur in both splits so the test measures composition over familiar key
symbols rather than unseen token embeddings. Every split is balanced across
four output classes. Sequences have length 10, use token ID 0 only as the
reserved padding index, and contain no clock coordinate.

## Model conditions

All conditions use trainable 4-dimensional token embeddings and a four-class
linear readout. They use the same data per seed, full-batch Adam, learning
rate 0.01, 301 epochs, and paired initialization seeds. TensorSketch maps
remain fixed per run.

| Condition | Feature map | Feature width |
| --- | --- | ---: |
| Signature, depth 2 | Exact truncated signature through level 2 | 21 |
| Signature, depth 3 | Exact truncated signature through level 3 | 85 |
| Log-signature, depth 2 | Exact depth-two Lie coordinates | 11 |
| E2, R=4 | Exact area plus width-4 TensorSketch of the symmetric term | 15 |
| E2, R=8 | Exact area plus width-8 TensorSketch of the symmetric term | 19 |

These conditions are not parameter-matched. The experiment records feature
width and trainable parameter count. It compares established representations
and an attributed E2 allocation; it does not compare against a trained
attention architecture.

## Reproducibility

The run seeds are 20261214, 20261215, and 20261216. Data generation uses
Python's seeded `random.Random`; parameter initialization uses PyTorch's
matching run seed. E2 uses a sketch-seed offset of 50,000. The experiment
records per-seed losses and accuracy, software and hardware metadata, Git
state, and SHA-256 hashes for model and experiment sources. Runs use CPU with
one PyTorch thread.

## Interpretation rules

- Report every seed and all five feature conditions.
- A depth-three advantage is evidence about this task and representation
  order only. It does not establish a universal need for depth three.
- E2 comparisons are task-specific and do not establish novelty or speed.
- Do not tune hyperparameters after viewing test results.
- Preserve failed fits and report training accuracy alongside test accuracy.

The experiment is implemented in
`experiments/synthetic/associative_recall.py`. The raw record is written to
`results/associative_recall.json`.

## Observed results

All runs completed on CPU with Python 3.14.7, PyTorch 2.15.0+cpu, Windows 11,
and an Intel Core Ultra 7 270K Plus. Each run used one PyTorch thread. Mean
test accuracies across the three seeds were:

| Condition | Feature width | Parameters | Mean train accuracy | Mean test accuracy | Test chance ceiling for count-only inputs |
| --- | ---: | ---: | ---: | ---: | ---: |
| Signature, depth 2 | 21 | 176 | 0.2643 | 0.2474 | 0.25 |
| Signature, depth 3 | 85 | 432 | 0.3748 | 0.3278 | 0.25 |
| Log-signature, depth 2 | 11 | 136 | 0.2696 | 0.2441 | 0.25 |
| E2, R=4 | 15 | 152 | 0.2634 | 0.2461 | 0.25 |
| E2, R=8 | 19 | 168 | 0.2619 | 0.2507 | 0.25 |

Depth-three signature features performed above the count-only ceiling, but
its mean training accuracy was only 0.3748 and its test accuracy was 0.3278.
The depth-two and E2 conditions remained near 25% test accuracy. These runs
do not demonstrate useful associative recall. The depth-three gap is a weak
signal from three seeds, not evidence of robust retrieval or a statistically
established improvement. The results suggest that the current small,
trainable-embedding configuration is not learning the task; they do not
separate representation limits from embedding-capacity and optimization
limits.

The raw record includes all per-seed losses and accuracies, the environment,
Git state, and source hashes. This failure is retained as a Phase 6 limitation
and motivates a separate frozen one-hot diagnostic that isolates feature-map
capacity from embedding learning. No tuning was performed on these test
results.
