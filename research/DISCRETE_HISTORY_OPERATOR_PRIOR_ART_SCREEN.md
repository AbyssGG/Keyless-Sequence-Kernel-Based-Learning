# Discrete history operators: prior-art screen

## Status

- **Date:** 2026-12-05.
- **Source:** Bin Zhou, Rong Gao, and Zhao-Yan Li, “Discrete History
  Operators: Exact State-Space Realization for Sequence Memory,”
  arXiv:2611.07396 (submitted 2026-11-05).
- **Disposition:** Direct prior art for exact realization and finite-state
  compression of linear history analyses. It is not a kernel-learning
  algorithm and is not complete-model equivalent to an unspecified KSKBL
  learner.
- **Candidate status:** K0–K13 unchanged; no K14 was opened.
- **Human review:** Pending. This source screen is not an originality
  certification.

The primary arXiv full text was inspected for the DHO definition, exact
closure theorem, kernel-inclusion condition, minimum augmentation result,
reachable task quotient, countable-history Meixner realization, and its
arithmetic and conditioning statements. The experiments were not reproduced.

## Problem and mathematical mechanism

The paper studies a prescribed linear analysis of a causal history. Let
\(h_k\in\mathcal{H}_k\) be the history at step \(k\), with linear transport
and new-input insertion
\[
  h_{k+1}=\mathcal{S}_k h_k+\mathcal{E}_{k+1}u_{k+1}.
\]
A discrete history operator (DHO) is a bounded linear map
\(\mathcal{K}_k:\mathcal{H}_k\to\mathbb{F}^{N_k}\), and its prescribed
state is \(x_k=\mathcal{K}_k h_k\). The question is whether this exact
history statistic can update using only its current value and the new input:
\[
  x_{k+1}=A_kx_k+B_{k+1}u_{k+1}.
\]

For surjective \(\mathcal{K}_k\), the paper's exact-closure condition is
\[
  \mathcal{K}_{k+1}\mathcal{S}_k=A_k\mathcal{K}_k,
  \qquad B_{k+1}=\mathcal{K}_{k+1}\mathcal{E}_{k+1}.
\]
Equivalently, a transition matrix \(A_k\) exists exactly when
\[
  \ker\mathcal{K}_k\subseteq
  \ker(\mathcal{K}_{k+1}\mathcal{S}_k).
\]
Here \(\ker\mathcal{K}_k\) denotes the operator null space; it is unrelated
to a positive-definite Mercer kernel.
The condition says that every history direction erased by the current
analysis must remain irrelevant to the next prescribed analysis after
transport. The factorization gives a short independent check: if
\(\mathcal{K}_k h=0\), then exact closure requires
\(\mathcal{K}_{k+1}\mathcal{S}_k h=0\). Conversely, under surjectivity,
the inclusion makes the rule
\(A_k(\mathcal{K}_k h)=\mathcal{K}_{k+1}\mathcal{S}_k h\) well defined.

For a fixed finite horizon and finite-dimensional history spaces, the paper
also characterizes the minimum exact augmentation when the state coordinates
may be redesigned. Its backward-invariant row-space envelope is
\[
  \mathcal{V}_t=\operatorname{row}K_t,\qquad
  \mathcal{V}_k=\operatorname{row}K_k+\mathcal{V}_{k+1}S_k.
\]
Within the paper's admissible linear class, \(\dim\mathcal{V}_k\) is the
minimum full-history realization dimension and
\(\dim\mathcal{V}_k-\operatorname{rank}K_k\) is the minimum number of
additional independent directions beyond the prescribed analysis. A
separate reachable-task quotient gives minimum state dimension for specified
future linear tasks on reachable histories. These are scoped to the stated
linear realization class; the finite-horizon dimension results do not cover
nonlinear state encoders or recurrences with independent access to discarded
history.

## Meixner specialization and K0 overlap

For a stationary geometrically weighted Meixner history analysis, the paper
derives a state transition that can be evaluated using diagonal scaling and
prefix sums in \(O(N)\) arithmetic per input, where \(N\) is the fixed
number of retained analysis coordinates. This is linear in state dimension;
over \(T\) inputs the arithmetic is \(O(TN)\), apart from initialization
and output costs.

At \(N=1\), the scaled recurrence in Proposition 5.6 reduces to
\[
  p_{t+1}=\sigma p_t+(1-\sigma)u_{t+1}.
\]
K0 uses \(s_{t+1}=\sigma s_t+u_{t+1}\). Under the invertible rescaling
\(p_t=(1-\sigma)s_t\), these are the same one-pole state update for
\(0<\sigma<1\), with a correspondingly rescaled readout. This is an exact
restricted state-update overlap, not equivalence of the complete DHO paper
and K0. It reinforces K0's rejected status.

The paper explicitly notes that the scaled Meixner coordinates have
condition number \(\kappa_2(S_\sigma)=\sigma^{-(N-1)/2}\), and establishes
no uniform finite-precision error bound. Its \(O(N)\) arithmetic result is
not evidence of measured speed or numerical robustness.

## Adversarial comparison with KSKBL

| Property | DHO source | KSKBL implication |
| --- | --- | --- |
| Sequence history | A linear analysis of a causal history in a Hilbert space. | Strong prior art for deriving and checking exact finite-state history recurrences. |
| Keyless storage | Carries analysis coordinates and new inputs; no query-to-token-address retrieval is specified. | Supports the general keyless-history category, but fixed state is not a novelty claim. |
| Kernel | The central object is a prescribed bounded linear history operator. No Mercer kernel or kernel-dependent learning objective is defined. | A post-hoc Gram kernel \(k(h,h')=\langle\mathcal{K}h,\mathcal{K}h'\rangle\) is PSD but does not by itself satisfy the KSKBL kernel-core gate. |
| Learning | Exact realization, task quotients, and state-dimension analysis; not a trainable sequence-learning algorithm. | Does not supply the required KSKBL learning objective or parameter-estimation method. |
| Complexity | Fixed state order \(N\), \(O(N)\) update; Meixner scaling conditioning worsens with order. | State the dependence on state width and verify numerical behavior; do not report only sequence-length scaling. |
| Novelty scope | Exact closure and augmentation for prescribed linear history analyses, plus structured Meixner realizations. | A KSKBL candidate using the same linear analysis/update or Meixner state is not a new state realization. No complete-model equivalence to an unspecified nonlinear kernel learner is established. |

### Kernel-core gate

A linear history state can induce the PSD feature kernel
\[
  k_k(h,h')=\langle\mathcal{K}_k h,\mathcal{K}_k h'\rangle.
\]
This follows from the Gram identity. It is a standard kernel on the output
of the state map; it does not show that a Mercer kernel determined the state
map, its transition, or a learning rule. Therefore neither the DHO result
nor a finite-dimensional state feature inner product alone establishes a
KSKBL core. A future candidate must specify an operative positive-definite
kernel whose role survives this distinction and must be compared with both
linear history realization theory and existing recurrent kernel models.

## Research disposition

The DHO paper narrows KSKBL's design space in two ways: exact closure of a
linear history analysis is governed by a kernel-inclusion/factorization
condition, and minimal exact state can require information discarded by the
current analysis. This prevents treating an arbitrary projection recurrence
or a generic “minimum memory” claim as new. The Meixner one-coordinate case
also intersects K0 by invertible scaling.

No candidate has been derived from this source. No new sequence kernel,
learning rule, or KSKBL theorem follows from the audit. The source is direct
prior art for linear exact history realization, adjacent to but not
equivalent to kernel-based learning. Phase 1–2 remain in progress; Phase 3
remains open; Phases 4–6 remain incomplete.

## Limitations and provenance

- The primary preprint was read, but its numerical experiments were not
  reproduced.
- No code or data were copied or run.
- This screen does not provide an exhaustive search of discrete state-space
  realization or kernel-filtering literature.
- The closure proof above restates the source's condition and includes the
  direct well-definedness argument; it is not a new theorem.
- The assessment is not human originality certification.
