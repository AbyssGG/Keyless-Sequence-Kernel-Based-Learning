# Fixed-feature associative-recall capacity diagnostic

## Motivation

The end-to-end associative-recall experiment in
ASSOCIATIVE_RECALL_EXPERIMENT.md remained near its 25% uniform-class
reference accuracy.
Its 4-dimensional trainable embeddings and optimization jointly determine
the result, so that failure alone does not identify a feature-map limitation.
This diagnostic freezes token embeddings to one-hot vectors and trains only
the linear readout. It uses a four-key, four-value version of the task to
isolate the causal signature feature map.

## Rejected depth-three witness

Token IDs 1–4 encode keys, IDs 5–8 encode values, and ID 9 is a query marker.
Every input contains four key-value bindings followed by the query marker and
the queried key. The initial derivation proposed the depth-three coordinate
sum

\[
\ell_c(X)=\sum_{k=1}^{4} S^{(3)}_{k,c,k}(X),
\]

but a test exposed a counterexample before the planned fixed-feature training
run. Tensor-signature coordinates aggregate time-ordered increment
interactions; they do not impose adjacency. For query key 1, the sequences
(1, 5, 2, 6, 3, 7, 4, 8, 9, 1) and
(1, 6, 2, 5, 3, 7, 4, 8, 9, 1) bind different values to key 1, yet the
proposed sum gives the same score for all four value classes. For each value
class, the coordinate \((1,c,1)\) receives one contribution from the ordered
positions of the first key, that value, and the final query key. The value
tokens need not be adjacent to their bound keys. The original witness is
therefore invalid and is retained here as a rejected derivation.

This diagnostic makes no claim that depth-three signature features are
linearly sufficient or insufficient for the task. The trained-readout study
below measures only the specified fixed features, data split, and optimizer.

## Dataset and conditions

The 24 bijections from four keys to four values are split by mapping: 18 are
used for training and 6 are held out. Each mapping is combined with every
query key and every ordering of the four key-value pairs. This produces
1,728 training and 576 test sequences per split. Every mapping uses all four
values, so labels are balanced overall. Token bags are identical except for
the query key, which appears twice; a count-only classifier can therefore
condition on that key. Train/test mappings are disjoint.

All neural conditions use the same fixed one-hot embedding and a learned
linear readout. The conditions are depth-two signature, depth-three
signature, depth-two log-signature, and E2 with TensorSketch widths 64 and
128. Each uses 301 full-batch Adam epochs at learning rate 0.01 and seeds
20261217, 20261218, and 20261219. E2 sketch buffers remain fixed. The
experiment trains only the linear readouts. The protocol was revised before
its main training run to remove the invalid analytic witness; feature
conditions, data split, and optimizer were retained.

Only the classifier readout is optimized in this diagnostic. It measures
linear learnability from fixed kernel features, not end-to-end token-embedding
learning. No hyperparameter tuning is permitted after test evaluation.

## Results

The experiment completed on CPU with three paired mapping-split and
initialization seeds. The 25% value is the uniform-mapping reference, not a
strict ceiling on each finite split. The train-fitted count-only baseline
predicts the training majority label for each query key. The test oracle
chooses the majority label separately for each query key using test labels;
it is an upper bound for any count-only classifier on that test split, not a
deployable baseline. The table reports held-out accuracy for each run, the
mean and population standard deviation, feature width, and trainable readout
parameters.

| Condition | Width | Trainable parameters | Seed accuracies | Mean ± population SD |
| --- | ---: | ---: | --- | ---: |
| Signature depth 2 | 111 | 448 | 0.111, 0.049, 0.000 | 0.053 ± 0.045 |
| Signature depth 3 | 1,111 | 4,448 | 0.927, 0.880, 0.807 | 0.872 ± 0.049 |
| Log-signature depth 2 | 56 | 228 | 0.087, 0.089, 0.000 | 0.058 ± 0.041 |
| E2, TensorSketch 64 | 120 | 484 | 0.090, 0.069, 0.000 | 0.053 ± 0.039 |
| E2, TensorSketch 128 | 184 | 740 | 0.083, 0.078, 0.000 | 0.054 ± 0.038 |
| Count-only train majority | — | — | 0.083, 0.083, 0.000 | 0.056 ± 0.039 |
| Count-only test oracle | — | — | 0.417, 0.417, 0.500 | 0.444 ± 0.039 |

Depth-three signature readouts reached 1.0 training accuracy on all three
splits. The other neural conditions reached 0.28–0.33 training accuracy.
Depth-three signature exceeded the count-only test oracle on all three
splits, while the other feature conditions remained close to the train-fitted
count-only baseline. This is evidence that the depth-three feature map and
trained linear readout use sequence information beyond token counts on these
held-out mapping assignments under this protocol. The feature and parameter
budgets differ substantially, the training set contains 18 of only 24
possible bijections, and there are only three split/initialization runs.
These results do not establish an equal-budget advantage or broad
associative-recall capability.

The first attempted run stopped before training because inference-mode
tensors were passed to an autograd-tracked readout; no result was produced by
that invocation. The run was repeated after changing feature extraction to
no-gradient mode. Results and environment metadata are recorded in the
JSON result artifact under results/associative_recall_one_hot.json.

## Interpretation

- Trained readout results measure performance for these fixed features and
  this training split. Low accuracy alone cannot distinguish
  non-separability from optimization failure.
- Differences between depth two, depth three, and E2 are specific to this
  synthetic task and feature map.
- No originality or runtime claim follows.

The experiment is implemented in
`experiments/synthetic/associative_recall_one_hot.py`. Results are stored in
`results/associative_recall_one_hot.json`.
