# K10 screening attempt: query-free stable weighted pooling

**Date:** 2026-12-05  
**Status:** Rejected before core implementation  
**Human review:** Pending  
**Purpose:** Record a problem-first screening attempt. K10 is not an accepted
KSKBL mechanism and must not be presented as original.

## Problem and constraints

Consider a causal, fixed-memory summary of a variable-length stream when each
observed item receives a scalar relevance score from that item alone. The
summary should equal the softmax-weighted mean over the observed prefix, remain
numerically stable for large scores, and support exact chunk combination in
real arithmetic. This tests whether a known query-free pooling mechanism can
meet the project requirements without introducing query-addressed retrieval.

The target is deliberately narrow. It does not posit that existing sequence
models cannot solve the task, and it does not identify a demonstrated
task-level deficiency in those models.

## Definitions and derivation

For inputs \(x_i\in\mathcal X\), let a learned scalar scorer be
\(a_i=g_\theta(x_i)\in\mathbb R\), and let the pooled value be
\(v_i=f_\theta(x_i)\in\mathbb R^D\). For a nonempty prefix of length \(t\),
define

\[
p_t=\frac{\sum_{i=1}^{t}e^{a_i}v_i}{\sum_{i=1}^{t}e^{a_i}}.
\]

The expression is a normalized weighted sum. To evaluate it without overflow,
set

\[
m_t=\max_{i\le t}a_i,\qquad
z_t=\sum_{i\le t}e^{a_i-m_t},\qquad
u_t=\sum_{i\le t}e^{a_i-m_t}v_i.
\]

Then \(p_t=u_t/z_t\). For a new finite score \(a_t\), let
\(m_t=\max(m_{t-1},a_t)\) and \(r_t=e^{m_{t-1}-m_t}\), using \(r_1=0\)
for the empty initial state. Substituting the definitions gives

\[
z_t=r_tz_{t-1}+e^{a_t-m_t},\qquad
u_t=r_tu_{t-1}+e^{a_t-m_t}v_t.
\]

This is an exact causal update. For two nonempty chunks A and B, their states
combine by setting \(m=\max(m_A,m_B)\) and

\[
z=z_Ae^{m_A-m}+z_Be^{m_B-m},\qquad
u=u_Ae^{m_A-m}+u_Be^{m_B-m}.
\]

The combine rule follows by expressing both chunk summaries at their common
maximum. It is associative in exact arithmetic because it represents addition
of the underlying unnormalized numerator and denominator. It is also
commutative, so the terminal result is invariant to permutation of the
score-value pairs.

## Mathematical properties and limits

- **Causality:** \(p_t\) depends only on \((x_1,\ldots,x_t)\).
- **Order sensitivity:** The terminal pooled output is permutation invariant
  when \(g_\theta\) and \(f_\theta\) act independently on each input. A
  contextual encoder can inject order, but then that encoder carries the
  order-sensitive sequence mechanism.
- **State size:** The accumulator uses one scalar maximum, one scalar
  normalizer, and a \(D\)-vector numerator per sequence. Scorer/value-network
  costs are additional and unspecified.
- **Numerics:** For finite scores, \(1\le z_t\le t\) in exact arithmetic.
  Floating-point overflow in the exponentials is avoided by subtracting the
  running maximum; underflow of negligible weights can still occur.
- **Kernel status:** An inner product between two resulting feature vectors
  defines a positive-semidefinite kernel by construction. That fact is the
  generic feature-map argument. The normalized pooling rule itself neither
  evaluates a kernel between histories nor specifies a kernel learning
  objective, so it does not satisfy the project's Kernel-Based core
  criterion on its own.
- **Empty input:** The normalized output is undefined when no item has been
  observed. An implementation must expose this boundary instead of dividing
  by zero.

## Prior-art and equivalence audit

Long et al. (AAAI 2018) use score-normalize-pool keyless attention over
bidirectional LSTM annotations for video classification. Liu et al. (2024)
use the same itemwise scoring and weighted-sum pattern hierarchically over
medical codes and modalities. These works establish that query-free weighted
pooling and the “Keyless Attention” terminology predate KSKBL. Their task
pipelines are not asserted equivalent to a causal recurrent KSKBL architecture.

Milakov and Gimelshein (2018) derive the stable online softmax normalizer
update. FlashAttention (Dao et al., 2022) combines online normalization with
weighted-value accumulation for exact attention. K10's recurrence is the same
standard sufficient-statistic update applied to an itemwise weighted pool;
the chunk composition is the existing associative normalization algebra.
This is a mechanism-level overlap, not a claim that all of these complete
models are equivalent.

The K10 formula also fails the project's Kernel-Based requirement absent a
kernel-dependent learning rule, and its itemwise form loses order in the
terminal summary. Making the item embeddings contextual, adding a kernel
readout, or changing the score function alone would not repair the novelty
case; each change would require its own problem-first derivation and audit.

## Decision

**Rejected as a KSKBL core.** The update is a stable evaluation of established
query-free weighted pooling, online softmax normalization, and weighted-value
accumulation. No independent mathematical contribution, kernel learning
mechanism, or order-sensitive capability absent from prior art was found.
No PyTorch core or learning experiment was created. The NumPy witness checks
only direct-sum equality, chunk combination, associativity within floating-
point tolerance, and permutation invariance; it does not establish novelty or
model utility.

## Sources and access

- Long et al. (2018), [Multimodal Keyless Attention Fusion for Video
  Classification](https://doi.org/10.1609/AAAI.V32I1.12319). Official AAAI
  proceedings record and PDF; relevant method equations and bidirectional
  encoder inspected.
- Liu et al. (2024), [DuKA: A Dual-Keyless-Attention Model for Multi-Modality
  EHR Data Fusion and Organ Failure
  Prediction](https://doi.org/10.1109/TBME.2023.3331305). Author-hosted
  published-version PDF; equations and task setup inspected.
- Milakov and Gimelshein (2018), [Online normalizer calculation for
  softmax](https://arxiv.org/abs/1805.02867). Official arXiv v2 full text;
  online recurrence and associative normalizer operator inspected.
- Dao et al. (2022), [FlashAttention: Fast and Memory-Efficient Exact
  Attention with IO-Awareness](https://arxiv.org/abs/2205.14135). Official
  arXiv v2 full text; tiled online-softmax method inspected.
- Gao and Xu (2026), [Keyless Attention: Value-Space Routing and Value-Only
  Caching for Efficient
  Transformers](https://arxiv.org/abs/2606.21848). Official arXiv v3 full
  text and conditional equivalence theorems inspected. It is included to
  disambiguate terminology; it uses query-to-cached-value routing and is not
  equivalent to K10's query-free itemwise pool.

No third-party code, data, figure, or result was copied or reproduced.
