# Protocol: TG-P01 compiled execution

Run a fixed B=1, L=8, path_dim=3, depth-2 truncated-signature module on the
selected device. Record the default `torch.compile`/Inductor backend, first
compile-and-run wall time, three synchronized steady-state calls, and eager
parity. If the platform lacks the required compiler/runtime, record BLOCKED
with the original exception and environment; do not substitute a different
backend without a separate protocol.

