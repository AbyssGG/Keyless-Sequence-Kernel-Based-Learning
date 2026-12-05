# Replay-free recurrent state migration prior-art screen

## Status and scope

- **Screen date:** 2026-12-05.
- **Candidate status:** K0–K16 remain rejected as KSKBL cores; no K17 was opened.
- **Finding:** An adjacent information-theoretic result for retaining causal memory before an affine recurrent model replacement is known.
- **Classification:** Prior art for local-order state migration and fixed-horizon recovery bounds. It is not a kernel-based sequence learner and is not equivalent to fixed-model causal prediction.
- **Human review:** Pending.

## Primary source

Khizar Qureshi, “Information Limits of Replay-Free Recurrent State Migration,” arXiv:2611.19345v2 (2026), submitted 2026-11-14 and last revised 2026-11-17.

- [Official arXiv record](https://arxiv.org/abs/2611.19345)
- [Official full text](https://arxiv.org/html/2611.19345)

The official v2 full text was inspected for the problem definition, main local-memory theorem, scalar-input bound, finite-horizon tolerance and bit bounds, causal constructions, and scope statements. The paper's experiments and any associated code were not independently reproduced or audited.

## Problem and mathematical result

The paper considers a time-invariant affine recurrent family whose transition is changed after an input history has already been processed. For a parameter vector \(a\), the target state follows

\[
  h_t(a)=\left(A_0+\sum_{i=1}^{p}a_iA_i\right)h_{t-1}(a)+Bx_t,
  \qquad h_0(a)=0.
\]

The current model with \(a=0\) is the anchor. Before the replacement parameter is known, a causal encoder maintains an auxiliary summary \(S_t\). A later decoder uses the exact anchor state and this summary to approximate what the replacement model would have computed on the same complete prefix. Order-\(k\) local migration requires state error \(O(\lVert a\rVert^{k+1})\) as \(a\to0\), at each finite horizon.

The paper forms a lifted linear system for the coefficients through order \(k\). If \(\mathcal{K}_k\) is its reachable coefficient subspace and \(\pi_0\) selects the anchor coefficient, its minimum continuous causal auxiliary dimension is

\[
  \nu_k=\dim\mathcal{K}_k-\dim(\pi_0\mathcal{K}_k).
\]

For a controllable \(d\)-state model with scalar input, it gives a sharp worst-case bound of \(kd\) additional real coordinates for arbitrary transition replacements. The paper separately treats a fixed finite query set and nonzero tolerance: the minimum continuous auxiliary dimension is the number of singular values of the projected stacked target operator above the tolerance. Its finite-bit lower bound is also scoped to that normalized finite-query recovery problem with the old state supplied exactly.

## Relation to KSKBL

| Property | State-migration source | KSKBL implication |
| --- | --- | --- |
| Task | After streaming, answer how one of a family of replacement affine recurrences would have processed the same prefix. | KSKBL's stated task uses a fixed learned model to make causal predictions; parameter migration is not currently a requirement. |
| State | Adds causal coefficient/history information to an exact anchor state before the future replacement is revealed. | Does not define the ordinary KSKBL inference state or a sequence-learning operator. |
| Kernel | No positive-definite sequence kernel or kernel-dependent update/read is defined. | Not a kernel-based KSKBL mechanism. |
| Capacity | Exact local order counts continuous real coordinates. Fixed-tolerance and bit results use additional finite-query, old-state, continuity, and norm assumptions. | Do not interpret real-coordinate counts as bits, bytes, runtime, or a bound for KSKBL. |
| Input domain | Real-valued inputs on an open Euclidean ball for the topological local lower bound. The paper states that the result does not automatically transfer to finite-alphabet language histories. | Do not apply its lower bound to token sequences without a separate encoding and continuity argument. |
| Computation | Provides causal coefficient and history-basis constructions, with update, conditioning, and setup costs treated separately. | No KSKBL performance result or accepted algorithm follows. |

This paper is relevant when a research claim concerns preserving information for later model replacement, but it does not constrain fixed-model KSKBL state capacity under the stated assumptions. Its coordinate lower bound is not a bit lower bound, and its finite-query bit result does not establish an optimal causal coding scheme over an unrestricted query family. The theorem also does not supply an operative kernel or a learning objective for sequence prediction.

## Adversarial assessment

**Developer case.** The source gives a scoped way to distinguish historical information needed for a future model-change query from information already present in the anchor state. Its state summaries are causal and may motivate future resource accounting if KSKBL later supports post-streaming parameter migration.

**Reviewer case.** Reusing the reachable-coefficient construction or claiming its minimum-memory theorem as a KSKBL result would copy a distinct prior contribution. Applying its \(kd\) or singular-value bounds to ordinary fixed-model sequence prediction would also change the task and assumptions. The paper's arithmetic-coordinate results alone say nothing about a positive-definite sequence kernel, hardware cost, or finite-precision implementation.

**Decision.** Record this as adjacent theory for model migration and state-capacity scope. It is not direct prior art for a KSKBL sequence operator, not a KSKBL candidate, and not a reason to change any candidate disposition.

## Limitations

- The source is an arXiv preprint; peer-review status was not verified.
- The theorem summary above follows the stated assumptions in the v2 full text; the experiments and implementation were not independently reproduced.
- The continuous local-order bound does not automatically apply to finite-alphabet inputs or to finite-tolerance prediction.
- This screen is targeted and provides no global originality certification.
