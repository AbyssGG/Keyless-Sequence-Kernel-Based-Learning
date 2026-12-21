# Protocol: TG-C05 mixed-precision quality and gradient parity

## Scope and frozen task

Run on CUDA and XPU separately. Use the depth-two signature classifier with
embedding width 4, vocabulary 4, two classes, no clock channel, Adam with
learning rate 0.03 and epsilon 1e-4, full-batch training for 60 updates, and
three fixed seeds (20261209–20261211). Generate a balanced synthetic task in
which the label indicates whether token A occurs before token B; create train
and held-out sets from separate seeded generators. Keep data identical across
FP32, FP16 and BF16. Clone the same FP32 initialization into each dtype.

Before training, compare logits and parameter/input gradients with the FP32
reference on a fixed batch. Then train all three dtypes and record per-seed
initial/final loss, held-out accuracy, convergence, finite status, max/mean
absolute output error and relative gradient error. Synchronize the device.
No precision condition is silently retried with changed hyperparameters.

## Acceptance

The protocol measures quality and gradient parity, not merely finite
execution. Report unsupported operations as SKIP with the exact operation;
report non-finite or tolerance misses as FAIL. FP16 tolerances are 1e-2
absolute logits and 5e-2 relative gradients; BF16 tolerances are 5e-2 and
1e-1 respectively. Accuracy and loss are descriptive outcomes, not a
predeclared superiority test.

