# Protocol: TG-C06 full-sequence and chunk-gradient equivalence

## Frozen configuration

Test `signature`, `log_signature`, `e2`, and `e4` on CPU, CUDA and XPU with
batch 2, length 12, path dimension 3, float32 inputs, and seed 20261212.
Use partitions `[1, 11]`, `[3, 4, 5]`, and `[5, 7]`. Each run computes a
nonzero prefix state through the same graph, then continues from it. The
full and chunk paths use the same fixed linear readout and fixed target over
every emitted prefix; compare input gradients and readout weight/bias
gradients. The cores themselves have no trainable parameters; record their
parameter count and treat core-parameter gradients as not applicable, not as
an omitted result. Compare outputs and gradients at `rtol=5e-4, atol=5e-5`.

## Acceptance

Each core/partition/device condition must match the frozen tolerance and
remain finite. Record exact max absolute errors, trainable readout gradient
errors, initial-state semantics, and whether the path used `forward_chunk` or
repeated `step`. A mismatch is FAIL and is retained.

