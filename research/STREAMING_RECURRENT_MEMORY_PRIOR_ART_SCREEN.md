# Streaming Recurrent Memory prior-art screen

## Status and scope

- **Review date:** 2026-12-06.
- **Primary source:** Mohamed Elsayed, Minh Pham, and A. Rupam Mahmood,
  *Streaming Recurrent Memory*, arXiv:2610.34833v1 (2026-10-26). The official
  arXiv HTML was inspected for the state construction, recurrence, readout,
  streaming-learning setup, and limitations.
- **Classification:** adjacent prior art for fixed content-time key-value
  writes, learned associative reads, one-step backpropagation through time,
  and a separate noncommuting tracking state.
- **KSKBL disposition:** not a candidate. The memory read explicitly matches
  a current query against stored keys. The paper does not define an operative
  positive-definite kernel on complete ordered prefixes.
- **Evidence boundary:** reported experiments and code were not reproduced.
  This is not a review of SRM's originality and does not assert complete-model
  equivalence to a KSKBL candidate.

## Research question

Does a fixed-size recurrent memory become Keyless when it avoids storing an
explicit token table, even if its output still retrieves values through
query-key similarity? The SRM equations provide a direct counterexample to
that inference.

## Primary-source mechanism

SRM maintains a content memory \(H_t\in\mathbb{R}^{d_k\times d_v}\) and a
tracking state \(z_t\in\mathbb{R}^{G}\):

\[
H_t=\Lambda(x_t)H_{t-1}+k_tv_t^\top,\qquad
z_t=(I-\beta_tu_tu_t^\top)z_{t-1},\qquad
r_t=\begin{bmatrix}q_t^\top H_t\\z_t\end{bmatrix}.
\]

The memory uses a learned diagonal retention \(\Lambda(x_t)\), fixed
semi-orthogonal key and value maps, a content-time clock, and a learned
query. The tracking state uses a fixed axis map and an input-dependent
generalized Householder transition with \(\beta_t\in(0,2)\). The paper
keeps these states' updates separate.

Expanding the memory recurrence gives

\[
H_t=\sum_{\tau\le t}
  \left(\prod_{s=\tau+1}^{t}\Lambda(x_s)\right)k_\tau v_\tau^\top,
\]

and therefore

\[
q_t^\top H_t=\sum_{\tau\le t}
  q_t^\top\left(\prod_{s=\tau+1}^{t}\Lambda(x_s)\right)
  k_\tau\,v_\tau^\top.
\]

The read remains an explicit query-to-(possibly decayed)-key match followed
by retrieval of the associated value. A fixed matrix state is not evidence
that this addressing operation disappeared. The separate \(z_t\) channel
tracks order-sensitive transformations; it does not remove the associative
read from \(H_t\).

## Relationship to KSKBL

SRM is relevant prior art for recurrent memory under streaming updates and
for the combination of a content-time associative store with a distinct
order-tracking state. It fails the repository's strict Keyless criterion
because \(q_t\) reads historical values through key similarity. Its clock,
fixed projections, key-value outer-product write, learned associative read,
and Householder tracking channel are disclosed mechanisms that a KSKBL
candidate must not repackage as its own core.

SRM's learning constraint is one-step truncated backpropagation through time:
later feedback cannot train earlier writes directly. The paper responds by
fixing its write and learning its read. The KSKBL specification does not
require one-step streaming learning, so that problem framing is not by itself
a KSKBL research gap. Any future work that adopts this constraint must define
why it matters for the target application and compare the full state and
learning mechanisms against SRM and related fast-weight, linear-attention,
reservoir, and recurrent-kernel methods.

For key width \(d_k\), value width \(d_v\), and tracking width \(G\), the
recurrent state stores \(d_kd_v+G\) scalars per example. The diagonal
retention, outer-product write, and associative read each require
\(O(d_kd_v)\) arithmetic per step; the Householder tracking update requires
\(O(G)\). These counts exclude key/value/query projections, the output head,
and training workspaces. They are operation-count estimates from the displayed
equations, not measured latency or energy results.

No positive-definite kernel over complete ordered prefixes or kernel-based
learning rule is specified by SRM. This is a scoped finding about the
inspected architecture, not a claim that its component operations cannot be
interpreted with kernels after additional choices.

## Decision

Record SRM as adjacent prior art and preserve the search-index source
correction in P209. The Householder component was already screened in K17;
P211 sharpens the whole-model Keyless read boundary and source attribution,
without changing K17's rejection. Do not open a KSKBL candidate from its
fixed-write, content-time-address, or Householder-tracking components. No
code, tests, training, or experiments were added.

## Primary source

- Mohamed Elsayed, Minh Pham, and A. Rupam Mahmood. *Streaming Recurrent
  Memory*. arXiv:2610.34833v1, 2026-10-26.
  [Official arXiv full text](https://arxiv.org/html/2610.34833),
  [abstract and version record](https://arxiv.org/abs/2610.34833).
