# E4 paired embedding-trainability study

## Research question

Does allowing token embeddings to update improve compositional associative
recall under the same sampled data, initial parameters, and training protocol?
Does this effect differ between the exact depth-three signature and E4 at
TensorSketch width 32?

This study addresses P230. Earlier frozen one-hot and trainable-embedding
experiments used different seeds and representation dimensions. They cannot
isolate an embedding-trainability effect.

## Attribution

The exact truncated-signature baseline and the recursive TensorSketch
signature state are established methods. This experiment makes no algorithm
originality claim. It evaluates a paired optimization ablation on the
project's synthetic task.

## Protocol

Use three fresh seeds: 20261226, 20261227, and 20261228. For each seed,
generate one train/test split with disjoint key-set groups. Use the same split
for all four conditions:

- exact depth-three signature with trainable embeddings;
- exact depth-three signature with frozen embeddings;
- E4 at width 32 with trainable embeddings;
- E4 at width 32 with frozen embeddings.

Within each architecture, create the frozen condition as an exact copy of
the trainable model before fitting. Both architectures start from the same
embedding matrix within each seed. The frozen condition disables gradients
only for the embedding table; the remaining parameters, including the linear
readout, remain trainable. The frozen lift is a copy of a random model
initialization, not an orthogonal one-hot map.

Use full-batch Adam, learning rate 0.01, and 301 epochs, matching the earlier
trainable experiment. Run on CPU with one PyTorch thread. Do not tune the
protocol against test results.

## Measurements

Record per-condition train and test loss and accuracy, total parameter
count, trainable parameter count, and maximum absolute embedding change.
Report paired per-seed and mean test-accuracy differences between trainable
and frozen conditions for each architecture. Record environment, Git
revision, and SHA-256 hashes for the source files used.

## Interpretation limits

Three seeds provide narrow evidence for this synthetic task and optimizer.
The study compares only exact depth three and E4 width 32. It does not match
parameter budgets between architectures, compare one-hot and random lifts,
measure runtime or memory, or establish general learning ability or
algorithm originality.

## Observed results

The experiment completed on CPU with Python 3.14.7, PyTorch 2.15.0+cpu,
Windows 11, and an Intel Core Ultra 7 270K Plus. All frozen embeddings had
zero maximum absolute change; trainable embeddings changed in every run.
Mean accuracy and parameter counts were:

| Condition | Total parameters | Trainable parameters | Mean train accuracy | Mean test accuracy | Mean max embedding change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Exact depth three, trainable | 432 | 432 | 0.3730 | 0.3151 | 0.9240 |
| Exact depth three, frozen | 432 | 344 | 0.3425 | 0.3174 | 0 |
| E4 R=32, trainable | 304 | 304 | 0.3480 | 0.3151 | 0.8016 |
| E4 R=32, frozen | 304 | 216 | 0.3169 | 0.3063 | 0 |

The paired trainable-minus-frozen test-accuracy changes were 1.66, -3.22,
and 0.88 percentage points for exact depth three, with a mean of -0.23
points. For E4 R=32 they were 2.64, 1.17, and -1.17 points, with a mean of
0.88 points. The sign changed across seeds in both comparisons. All mean
accuracies were near chance and training fit remained weak.

The paired design closes the sampled-data confound for the effect of
embedding trainability under this random-initialization protocol. It does
not identify the effect of replacing a random lift with the orthogonal
one-hot lift in the separate frozen-feature study. Three seeds do not
support a general causal or statistical conclusion. No originality or
performance-superiority claim follows.

The complete per-seed record, environment, Git revision, and eight verified
source hashes are stored in `results/e4_paired_embedding_trainability.json`.
The paired-initialization regression test passed. The full repository suite
reported 141 passed and one CUDA-only skip because CUDA was unavailable.
