# E4 trainable associative-recall follow-up

## Research question

Does the recursively maintained third-level TensorSketch remain trainable
when token embeddings are learned end to end on a compositional associative-
recall task? The prior fixed-one-hot experiment isolated feature capacity but
did not establish that gradients can train the full token model.

This evaluates an attributed TensorSketch adaptation. It does not test
algorithm originality.

## Protocol

Use the existing compositional task construction: each sequence contains
four key-value bindings followed by a query key, and the target is the
associated value. Train and test key-set groups are disjoint. Each four-
example group has identical token counts and all four labels, so a
count-only predictor cannot exceed 25% within each group.

Run three new seeds, 20261220, 20261221, and 20261222, to avoid reusing the
previous trainable-embedding splits. For each seed, compare:

- the exact depth-three signature classifier;
- E4 with TensorSketch widths \(R=8,16,32\).

Use path dimension four, sequence length ten, trainable embeddings, no clock
channel, a four-class linear readout, full-batch Adam, learning rate 0.01,
and 301 epochs. Copy the exact model's initial embedding matrix into each E4
model before training. Keep the TensorSketch map fixed per seed and width.
The model and readout initialization seeds are fixed before fitting. Do not
tune hyperparameters or conditions using test results.

The dense feature width is 85. E4 widths are 29, 37, and 53, respectively.
The trainable parameter counts include the 88-entry embedding table and
readout, but no trainable TensorSketch parameters: 432 for the dense
baseline and 208, 240, and 304 for E4. These are not parameter-matched
conditions.

## Measurements and checks

Record per-seed training and test loss, accuracy, feature width, parameter
count, environment, Git revision, and source hashes. Before training, test
logit shapes, finite loss and gradients, embedding and classifier gradient
flow, fixed-map state-dictionary round trips, and paired initial embeddings.
Use one CPU thread. Preserve all outcomes, including failed fits.

## Interpretation

This is a small synthetic capability check with three seeds. A result above
the count-only reference is evidence only for this task and configuration.
It does not establish long-context performance, equal-parameter superiority,
hardware speed, or originality. The E4 recurrence remains attributed to
the established TensorSketch signature-feature family.

## Observed results

The run completed on CPU with Python 3.14.7, PyTorch 2.15.0+cpu, Windows 11,
and an Intel Core Ultra 7 270K Plus. The full-batch experiment used one
PyTorch CPU thread. Mean test accuracy and trainable parameters were:

| Condition | Feature width | Parameters | Mean train accuracy | Mean test accuracy | Test accuracy SD |
| --- | ---: | ---: | ---: | ---: | ---: |
| Dense depth three | 85 | 432 | 0.3577 | 0.3359 | 0.0104 |
| E4, R=8 | 29 | 208 | 0.2898 | 0.2754 | 0.0123 |
| E4, R=16 | 37 | 240 | 0.3118 | 0.2946 | 0.0094 |
| E4, R=32 | 53 | 304 | 0.3364 | 0.3180 | 0.0128 |

Every E4 condition scored below the dense model on all three paired seeds.
R=32 used 29.6% fewer trainable parameters and had 1.79 percentage points
lower mean test accuracy. All means were above the 25% count-only reference,
but training accuracy remained low. This is evidence that gradients pass
through the E4 classifier and that the model fits this task weakly; it is not
evidence of strong associative recall or an advantage over the dense
baseline.

The fixed-one-hot E4 diagnostic used a different, much smaller mapping task.
Its result must not be compared directly with this trainable-embedding
experiment. The raw run, per-seed metrics, environment, and source hashes
are stored in results/e4_trainable_associative_recall.json. No test-driven
tuning followed this run.
