# Streaming Recurrent Memory prior-art screen

## Scope and source

This screen examines Elsayed, Pham, and Mahmood, “Streaming Recurrent Memory,”
arXiv:2610.34833v1 (2026-10-26), [full text](https://arxiv.org/html/2610.34833v1) and
[record](https://arxiv.org/abs/2610.34833). The primary HTML was inspected for state
construction, equations (5)–(6), the Householder tracking channel, associative read, and
stated limitations.

## Mechanism relevant to KSKBL

SRM separates a content-memory matrix \(H_t\) from a tracking vector \(z_t\):

\[
H_t=\Lambda(x_t)H_{t-1}+k_tv_t^\top,\qquad
z_t=(I-\beta_tu_tu_t^\top)z_{t-1},\qquad
r_t=[q_t^\top H_t;z_t].
\]

The paper defines \(u_t=Ux_t/\|Ux_t\|\) and \(\beta_t=2\sigma(w_\beta^\top
x_t+b_\beta)\). The tracking channel is an input-dependent generalized Householder
recurrence. With matching finite feature-axis and strength maps, it is
equation-identical to K17's finite-dimensional update.

The content channel separately stores fixed key–value outer products, and its learned
query reads historical values by query-key similarity. That channel fails KSKBL's strict
Keyless criterion. The tracking channel alone does not perform that content read;
preserve this component/full-model distinction.

## Limits and classification

SRM is prior art for a separate fixed-size, input-dependent Householder tracking state
and streaming learning with one-step backpropagation through time. The paper reports
interference from its fixed write and small-scale experiments; neither the experiments
nor code were reproduced. It defines no positive-definite kernel over token histories or
KSKBL-specific sequence kernel. The full SRM model is not classified as equivalent to
KSKBL. Its tracking update is adjacent component-level prior art that undercuts K17's
finite-feature novelty claim.

## Review disposition

This is a targeted source screen, not a complete review of SRM's experiments,
implementation, or learning theory. No code, data, or reported result was copied or
reproduced. Human review remains pending.
