# SPARE prior-art screen

## Status and scope

- **Screen date:** 2026-12-05.
- **Candidate status:** K0–K13 remain rejected as KSKBL cores; no K14 was
  opened.
- **Finding:** Direct prior art for offline-calibrated low-rank compression
  of recurrent matrix states, including a Mamba-2 instantiation with no
  token-addressed key retrieval.
- **Classification:** Component-level overlap for fixed-subspace recurrent
  state representation and resource-bounded state compression. Not a
  kernel-based sequence-learning architecture or complete-model equivalence
  to a KSKBL candidate.
- **Human review:** Pending.

## Primary source

Ke Wan, Zaiyi Zheng, and Chen Chen, “SPARE: State-Aware Recurrent Memory
Compression for Efficient Hybrid Language Models,” arXiv:2611.07552v3,
dated 2026-11-30. [Version 3 full PDF](https://arxiv.org/pdf/2611.07552v3).

The complete v3 manuscript was inspected, including its state compression
formulation, Gated DeltaNet and Mamba-2 update equations, exactness condition,
rank allocation, implementation notes, and evaluation setup. The PDF reports
4x recurrent-state compression and up to 2.00x peak decoding throughput on
OLMo Hybrid 7B and Granite 4.0 H-Small with NVIDIA A100 GPUs. Those results
were not reproduced. Earlier arXiv metadata can show the first-version
title “Fast Linear Attention Decoding with Compact Recurrent States”; this
screen identifies the inspected v3 manuscript by its current title.

## Mathematical mechanism

For a recurrent model with matrix state \(S_t\), SPARE fixes an orthonormal
basis \(P\in\mathbb{R}^{d_s\times r}\), \(P^\top P=I_r\), and represents the
state by a compact coefficient \(Z_t\in\mathbb{R}^{d_v\times r}\):

\[
S_t\approx \widehat S_t=Z_tP^\top.
\]

The basis is estimated offline from state statistics. In v3, the state-aware
form uses the leading eigenvectors of
\[
\Sigma=\mathbb{E}_{\mathrm{cal}}[S_t^\top S_t],
\]
which minimize average squared reconstruction error among rank-\(r\)
orthogonal right projections for the calibration distribution. A rank budget
can be allocated across layers and heads using calibration-state spectral
energy. The basis and rank remain fixed during inference.

For the Mamba-2-style matrix recurrence in the paper,
\[
S_t=a_tS_{t-1}+u_tB_t^\top,\qquad o_t=S_tC_t,
\]
SPARE projects the write and read directions into the retained subspace:
\[
\widehat B_t=P^\top B_t,\quad \widehat C_t=P^\top C_t,\qquad
Z_t=a_tZ_{t-1}+u_t\widehat B_t^\top,\quad
\widehat o_t=Z_t\widehat C_t.
\]
The paper states exact state/output agreement when the initial state is
representable and every state-writing direction lies in the retained
subspace, under identical inputs and transition parameters. Otherwise the
compression is approximate. This is a conditional invariant-subspace fact;
it does not imply lossless compression for arbitrary recurrent trajectories.

SPARE also covers Gated DeltaNet. That branch reads and writes through
projected query/key vectors and is not keyless under the project's
no-token-addressed-retrieval definition. The Mamba-2 branch does not use
query-to-token-key retrieval, but it remains a compressed state-space-model
inference path.

## Relation to KSKBL

SPARE is sequence-related and provides direct prior art for representing
recurrent matrix memory in a fixed, calibrated low-rank subspace. Its
Mamba-2 application also shows that fixed-subspace state compression can be
used in a recurrence that satisfies the project's operational no-key
criterion. Therefore, neither “fixed-size keyless state” nor “low-rank
compression of recurrent memory” is sufficient evidence of a KSKBL
contribution.

SPARE does not define or learn a positive-definite kernel on inputs, hidden
states, or sequence histories. It does not define a sequence-kernel feature
map, a kernel-induced prefix update, or a kernel-based training objective.
Its principal-subspace calculation is a post-training compression procedure
over states from calibration data, not the learning rule for a new sequence
architecture. The Gated DeltaNet branch retains key-based associative
retrieval; the Mamba-2 branch is keyless in the operational sense but does
not add a kernel mechanism.

This is not complete-model equivalence to any unspecified KSKBL candidate.
It does narrow claims for compact recurrent state representations, offline
state-PCA subspaces, rank-budgeted recurrent-state compression, and direct
read/write execution in the compressed state. A future candidate would need
to demonstrate a distinct kernel role, sequence-history domain, objective,
or provable capability beyond choosing a different projection basis or
state rank. SPARE's empirical compression results are source-reported and
remain unverified here.

## Adversarial assessment

**Developer case.** KSKBL's required contribution is a kernel-based causal
sequence-learning operator. SPARE compresses an already-trained recurrent
model's state and does not supply such a kernel or learning rule. A kernel
operator over prefix histories could therefore have a different mathematical
object and objective.

**Reviewer case.** A proposal that only stores a recurrent matrix state in a
fixed low-rank basis, allocates different ranks to state channels, or performs
the same recurrence directly in projected coordinates is already close to
SPARE. Calling the projected subspace a feature space does not make it a
reproducing-kernel Hilbert space, and operational keylessness alone does not
establish a kernel-based contribution.

**Decision.** Add SPARE as adjacent prior art for keyless recurrent
state-space compression and direct prior art for compact recurrent matrix
states. Do not treat it as a KSKBL core or as a sequence-kernel learner. No
new candidate is admitted.

## Limitations of this screen

- The full arXiv v3 PDF was inspected; peer-review status is not established
  in this screen.
- The stated subspace-exactness condition was checked against the paper's
  algebra but not independently reproduced in code.
- The authors' benchmark results were not independently reproduced.
- This is a focused prior-art screen, not an exhaustive search.
- No KSKBL candidate, implementation, test, or experiment was created.
