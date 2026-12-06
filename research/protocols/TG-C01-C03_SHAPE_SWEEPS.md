# Protocol: TG-C01–C03 shape and length sweeps

## Scope

Validate the four implemented feature cores (`signature`, `log_signature`,
`e2`, `e4`) on CPU, CUDA, and XPU where installed. This is an engineering
correctness/resource study, not a quality or hardware-superiority claim.

## Frozen configuration

- Code: `benchmarks/sequence_core.py` plus the validation harness committed
  with the run; record source SHA-256 values.
- Dtype: float32. Path dimension: 3 unless TG-C02 explicitly varies width.
- Random seed: 20261207; derive a stable per-condition seed from the core,
  batch, width, and length so conditions are repeatable and independent.
- TG-C01: sequence length 32; batch sizes 1, 4, 8, 16, 32; all four cores.
- TG-C02: batch 1, length 4; widths 64, 128, 256, 512, 1024; depth-two
  signature, log-signature, and E2 classifiers/cores, plus E4 core. Measure
  actual parameter count for implemented classifiers. E4 has no classifier
  wrapper or trainable parameters and is recorded as core-only. Skip a
  condition before allocation when its conservative activation estimate
  exceeds 25% of currently available device memory; retain the estimate and
  reason.
- TG-C03: batch 1; lengths 1,024, 2,048, 4,096, 8,192, 16,384, 32,768,
  65,536; all four cores. Start each core at N=1,024. Before a larger run,
  estimate elapsed time from the prior measurement and stop that core's sweep
  before a condition projected to exceed 30 seconds. Record unattempted
  lengths as resource-limited, not as a pass.
- Use one warmup and three synchronized timing samples for TG-C01/02; perform
  one correctness forward/backward for every shape. TG-C03 performs one
  correctness forward/backward per accepted length. Synchronize CUDA/XPU
  before and after timed samples. Measure allocated accelerator memory and
  process RSS where available; also report final state bytes.

## Acceptance

For every attempted condition, output, state and input gradient must be
finite; record output/state shape, latency samples, parameter/buffer/state
bytes and peak memory. An exception or non-finite value is a failure retained
with traceback and condition metadata. Resource-stopped conditions are not
reported as completed. Width support and sequence/resource boundaries must
be stated per variant.

## Transparent amendment — 2026-12-07

The first CPU attempt ran all four cores in one process with the default
24-thread PyTorch pool. It had not completed after more than 60 seconds and
the active process reached 1.35 GiB RSS; it was stopped before any result
was written. The CPU rerun therefore isolates one core per process and sets
one intra-op thread. The grid, 30-second per-condition limit, acceptance
checks and tolerances are unchanged. The timeout record is retained under
`results/test_gaps/TG-C03-cpu-timeout.*`.

