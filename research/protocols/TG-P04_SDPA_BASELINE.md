# Protocol: TG-P04 optimized SDPA Transformer baseline

The existing Phase 8 causal Transformer is the attributed PyTorch baseline.
Confirm its actual forward/backward dispatch through PyTorch's profiler on
CPU and CUDA using a fixed seed, two right-padded sequences, and the model's
fixed one-layer, one-head dimensions. The probe passes only when a
`scaled_dot_product_attention` operator is observed and outputs/gradients are
finite. Profiler overhead is diagnostic, not a latency claim. Quality,
parameter count, training budget, and CPU latency remain linked to the paired
three-seed Phase 8 experiment; verify the source hashes before reuse. This
tiny baseline is an exploratory control, not a tuned state-of-the-art result.

