# Mamba-3 prior-art screen

## Scope and source

This is a targeted mathematical screen of Aakash Lahoti, Kevin Y. Li,
Berlin Chen, Caitlin Wang, Aviv Bick, J. Zico Kolter, Tri Dao, and Albert
Gu, “Mamba-3: Improved Sequence Modeling using State Space Principles,”
arXiv:2603.15569 (2026), published at ICLR 2026:
<https://arxiv.org/abs/2603.15569>.

The full arXiv HTML was inspected, including §§2.2–3.4, Propositions 1–4,
the recurrent and chunked MIMO derivations, and the paper's SSD discussion.
This screen compares mathematical components with the repository's rejected
K0–K16 directions. It does not reproduce code, data, or experiments, and it
does not constitute an exhaustive literature search or human originality
certification.

## Mechanisms inspected

### Exponential-trapezoidal state write

For step size \(\Delta_t\), state \(h_t\), transition \(A_t\), input
direction \(B_t\), scalar observation \(x_t\), and data-dependent
\(\lambda_t\in[0,1]\), Proposition 1 gives

\[
h_t=e^{\Delta_t A_t}h_{t-1}
 +(1-\lambda_t)\Delta_t e^{\Delta_t A_t}B_{t-1}x_{t-1}
 +\lambda_t\Delta_t B_tx_t.
\]

The paper describes this as an exponential-trapezoidal approximation to the
state-input integral. The prior-input term induces a two-tap causal input
filter before the decayed recurrence. The paper states that
\(\lambda_t=1\) recovers the exponential-Euler/Mamba-2 input rule and that
\(\lambda_t=1/2\) recovers the classical endpoint average for the input
integral. Its second-order error claim requires
\(\lambda_t=1/2+O(\Delta_t)\) and the appendix's smoothness and stability
assumptions; the learned model does not enforce that condition by default.

This is direct prior art for any proposal whose main distinction is to add
the previous input alongside the current input in a decayed recurrent write.
It does not by itself provide a Mercer sequence kernel.

### Complex state and data-dependent rotations

Propositions 2–3 rewrite the complex transition as a real state with paired
two-dimensional rotations scaled by exponential decay. The paper also proves
an equivalent data-dependent rotary transformation of the \(B\) and \(C\)
components. This is prior art for using state rotations to enrich a selective
recurrent model and for that particular state-coordinate equivalence. It is
not a new kernel construction or a proof that all rotation-based sequence
models are Mamba-3.

### MIMO state and chunked computation

The paper extends the SISO recurrence to a rank-\(R\) input/output system.
Its training derivation writes the computation as shared-decay SISO
components, sums their states, and reads multiple outputs. Its chunked SSD
analysis accounts separately for within-chunk and between-chunk work. This
is prior art for recurrent matrix-valued state, low-rank multi-input writes,
multi-output reads, and chunked parallel/recurrent evaluation. These generic
properties do not imply a new KSKBL mechanism.

## Relation to KSKBL's audit boundary

Mamba-3 is an SSM sequence architecture. The inspected method does not define
a positive-semidefinite Mercer kernel on sequence histories or make such a
kernel the operative object in its state update or learning rule. The paper's
SSD view maps \(C\) and \(B\) to the query and key factors, respectively,
for a parallel matrix representation. Together with the equivalent SSD
equation \(Y=(L\odot CB^\top)X\), this gives a query/key-weighted sum over
historical values. At the scalar-channel level, the same relation is
\[
y_t=\sum_{s\le t}L_{t,s}(C_t^\top B_s)x_s.
\]
Thus the historical value \(x_s\) is weighted by a score between the current
read factor \(C_t\) and the token-dependent write factor \(B_s\). Under the
project's function-level operational Keyless definition in
`FOUNDATIONS.md`, the Mamba-3 SSM mixer does not pass the Keyless gate: its
exact read is query-conditioned through historical \(B_s\) factors. This
does not mean recurrent inference materializes a token-indexed key cache or
a dense attention matrix. Nor does it make the complete Mamba-3 architecture
equivalent to standard softmax attention. Keyless status must be decided from
the full read/write function, not from variable names or cache
materialization alone.

For K9, the overlap is limited to fixed-state decayed recurrence and
finite-mode filtering as computational families. K9's positive finite
exponential-mixture feature kernel is not the same object as Mamba-3's
input-dependent SSM, and Mamba-3 does not supply K9's kernel definition. The
exponential-trapezoidal term nevertheless closes off novelty claims based
only on adding a prior-token input tap to a decayed recurrence. The review
does not establish complete-model equivalence between Mamba-3 and K9 or any
other KSKBL candidate.

## Adversarial assessment

| Claim under review | Assessment |
| --- | --- |
| “A previous/current input pair in a decayed recurrent write is new.” | Rejected as a novelty claim: Mamba-3 gives this component explicitly. |
| “A complex recurrent state or learned rotation is new for sequence modeling.” | Rejected as a broad novelty claim: Mamba-3 gives a complex SSM and a data-dependent rotation equivalence. |
| “Matrix state with multiple input/output channels plus chunked scans is new.” | Rejected as a broad novelty claim: Mamba-3 derives and implements this SSM family. |
| “Mamba-3 is mathematically equivalent to a KSKBL kernel learner.” | Not established. The paper does not define the required Mercer sequence kernel or a kernel-dependent learning rule. |
| “Mamba-3 is Keyless because its recurrent block does not materialize a Transformer-named K cache.” | Rejected under the repository's function-level rule: the exact SSD form weights historical values by C/Q–B/K interactions. This does not claim that recurrent inference stores a K cache. |

## Disposition

This source adds relevant prior art and narrows future design space. It does
not open a K17 candidate, change any candidate's rejected status, prove
global non-novelty of every possible KSKBL algorithm, or provide evidence of
KSKBL performance. Phase 1 remains in progress; Phase 3 remains open; Phases
4–6 remain incomplete.

## References

- Lahoti et al., [Mamba-3: Improved Sequence Modeling using State Space
  Principles](https://arxiv.org/abs/2603.15569), arXiv:2603.15569, 2026.
- Dao and Gu, [Transformers are SSMs: Structured State Space Duality](https://arxiv.org/abs/2405.21060), 2024.
