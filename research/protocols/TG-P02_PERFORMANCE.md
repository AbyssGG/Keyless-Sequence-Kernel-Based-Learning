# Protocol: TG-P02 profiler FLOPs and operator record

Profile B=1, L=8, path_dim=3 float32 forward plus backward for each existing
candidate core. Use `torch.profiler` with CPU activity, the selected
accelerator activity when available, input shapes, memory profiling, and
PyTorch's FLOP estimator. Record every aggregated operator, shape, timing,
memory count, and reported FLOP count. PyTorch's FLOP estimator is partial for
operators such as scatter, FFT, reductions, and Python-loop recurrences; do
not present its aggregate as a complete theoretical operation count.

