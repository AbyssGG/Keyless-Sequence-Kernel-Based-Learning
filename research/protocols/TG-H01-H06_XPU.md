# Protocol: TG-H01–H06 Intel XPU probes

Use the Intel XPU wheel and device independently from CPU/CUDA environments.
Record XPU name, driver/runtime, Python/PyTorch version and all source hashes.
Use seeded batch-1, length-8 float32 inputs and compare CPU references for
forward features, final state, input gradients and chunk continuation for
log-signature, E2 and E4. Probe each classifier independently for forward,
backward, right-padding and state-dict round trip. Apply a 90-second external
timeout to each isolated probe; a timeout is BLOCKED pending diagnosis, not a
pass or correctness failure. Mixed precision uses the separate TG-C05
protocol. Long sequence and performance use TG-C03's length grid and the
benchmark protocol with accelerator synchronization and memory high-water
measurements.

Acceptance requires matching the predeclared CPU-parity tolerance, finite
gradients, and completed chunk/checkpoint checks. Keep each core/model/dtype
as a separate result.

