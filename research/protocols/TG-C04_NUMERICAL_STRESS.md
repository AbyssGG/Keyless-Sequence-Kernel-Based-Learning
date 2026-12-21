# Protocol: TG-C04 magnitude and numerical stress

## Scope and frozen cases

Use the four feature cores at batch 1, path dimension 3, sequence length 256,
on CPU. Compare float32 output, final state and input gradient against an
independent float64 execution of the same frozen inputs. Use seed 20261208.
Use one PyTorch intra-op CPU thread to avoid parallel-kernel overhead on these
small per-step tensors.
For each core, test standard-normal increments at scales 1e-4, 1, and 100,
plus repeated-cancellation increments `(+v, -v, +v, -v, ...)` at scales 1
and 100. Save exact inputs' generator seed, output/state/gradient max and mean
absolute errors, and finiteness flags.

## Acceptance

Both dtypes must produce finite outputs, states and gradients. Compare in
float64; predeclared tolerances are `atol=1e-5, rtol=5e-4` for outputs and
states and `atol=1e-5, rtol=2e-3` for gradients. Keep every counterexample
and error record. A tolerance miss is FAIL and may not be removed by changing
the protocol after execution.

