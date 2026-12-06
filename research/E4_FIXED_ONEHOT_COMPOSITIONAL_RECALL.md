# E4 fixed-one-hot compositional recall

## Research question

Does the exact depth-three signature feature map, or its E4 TensorSketch
allocation, support a linear readout on the compositional associative-recall
task when token embeddings are fixed to an orthogonal one-hot basis?

The previous end-to-end experiment showed weak fit with trainable embeddings.
This follow-up isolates the representation and linear readout from embedding
optimization. It uses the same task generator but new seeds; it is an
exploratory diagnostic, not a replacement for end-to-end learning evidence.

## Protocol

Use three new seeds, 20261223, 20261224, and 20261225. For each seed,
generate 1,024 training key-set groups and 256 disjoint test groups using
the existing compositional task generator. Each example has four key-value
bindings and a final query key. The fixed one-hot input has path dimension
21 for the 21 non-padding vocabulary symbols.

Compare frozen exact depth-three signature features with recursively
maintained E4 TensorSketch features at \(R=128,256,512,1024\). For all
conditions, train only a four-class linear readout using full-batch Adam,
learning rate 0.01, and 301 epochs. Keep each sketch map fixed per seed and
width. Extract final-prefix features in batches of 16 to bound temporary
memory. Do not tune the model or protocol based on test outcomes.

The exact feature width is 9,724. E4 widths are 591, 719, 975, and 1,487.
The corresponding readout parameter counts are 38,900 for the exact model
and 2,368, 2,880, 3,904, and 5,952 for E4. All conditions use the same
frozen one-hot lift and data split within each seed. The task's group
construction gives a 25% count-only accuracy reference.

## Measurements

Record per-seed training and test loss and accuracy, feature width, readout
parameter count, metadata, Git revision, and source hashes. Verify that
feature extraction returns finite tensors of the expected dimensions and
that every readout can backpropagate through its input features. The
recursive state identity is checked separately in the E4 core tests.

## Interpretation

This test measures frozen-feature capacity on one synthetic task. It does
not show that trainable embeddings can learn the relevant representation.
It does not match parameter budgets, compare with attention architectures,
measure runtime or memory, or establish algorithm originality. The
TensorSketch recurrence remains attributed prior art.

## Observed results

The run completed on CPU with Python 3.14.7, PyTorch 2.15.0+cpu, Windows 11,
and an Intel Core Ultra 7 270K Plus. The readouts used one PyTorch CPU
thread. Mean results across the three seeds were:

| Condition | Feature width | Readout parameters | Mean train accuracy | Mean test accuracy | Test accuracy SD |
| --- | ---: | ---: | ---: | ---: | ---: |
| Dense depth three | 9,724 | 38,900 | 1.0000 | 0.4733 | 0.0362 |
| E4, R=128 | 591 | 2,368 | 0.4081 | 0.2894 | 0.0093 |
| E4, R=256 | 719 | 2,880 | 0.4700 | 0.3177 | 0.0048 |
| E4, R=512 | 975 | 3,904 | 0.5880 | 0.3717 | 0.0115 |
| E4, R=1024 | 1,487 | 5,952 | 0.7943 | 0.4225 | 0.0128 |

All E4 means exceeded the 25% count-only reference, and test accuracy
increased with sketch width in these four tested conditions. Dense depth
three reached perfect training accuracy but only 0.4733 mean test accuracy,
showing a substantial generalization gap. E4 at R=1024 reduced feature and
readout width by 84.7% and had 5.08 percentage points lower mean test
accuracy. This is a task-specific width/accuracy tradeoff, not a win over
the dense feature model.

The separate trainable-embedding experiment used three other seeds and
achieved lower training accuracy. The result is consistent with embedding
optimization being a limitation, but the seed sets are not paired; it does
not isolate the causal effect of freezing the one-hot lift. The full
per-seed record and source hashes are in
results/e4_fixed_onehot_compositional_recall.json.
