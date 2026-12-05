# Recurrent-state quantization prior-art screen

## Scope and source

This screen audits decay-aware mixed-precision allocation for recurrent
states and derives the exact error recursion needed to interpret its risk
score. It does not propose a KSKBL candidate or reproduce the reported
experiments.

Tao Zhang, Jianchao Tan, Pingwei Sun, Yanqi Yu, Zunhai Su, Zixu Jiang,
Yuchen Xie, Xunliang Cai, and Ziqian Zeng, “DAMP: Decay-Aware Mixed-Precision
Recurrent-State Quantization,” [arXiv:2608.27513v2](https://arxiv.org/abs/2608.27513),
posted 2026-09-30. The [primary arXiv HTML](https://arxiv.org/html/2608.27513)
was inspected for Sections 3–6 and Appendices A–C.

## Mechanism

For one Gated DeltaNet (GDN) or Kimi Delta Attention (KDA) head, the paper
defines the state and readout as

\[
S_t=A_tS_{t-1}+\beta_t k_tv_t^{\mathsf T},\qquad
o_t=S_t^{\mathsf T}q_t,
\]

where

\[
A_t=(I-\beta_t k_tk_t^{\mathsf T})\Lambda_t.
\]

The matrix state stores key–value associations and is read by the current
query. DAMP estimates per-key-channel quantization error during offline
calibration, combines it with a finite-horizon product of the learned decay
factors, and stores the highest-scoring fixed number of channels in FP16.
It stores the other channels in INT8 with value-dimension scaling and
reordering. A fused CUDA kernel reconstructs, updates, and requantizes the
packed state. The method is a post-training engineering transformation; it
does not define a new sequence-learning objective or a Mercer kernel over
complete histories.

## Exact error propagation

Let \(S_t\) be the unquantized trajectory and let the stored-and-reconstructed
state be

\[
\widetilde S_t=Q(A_t\widetilde S_{t-1}+\beta_tk_tv_t^{\mathsf T}).
\]

Define the local quantization residual

\[
R_t=\widetilde S_t-(A_t\widetilde S_{t-1}+\beta_tk_tv_t^{\mathsf T}),
\qquad \Delta_t=\widetilde S_t-S_t.
\]

Subtracting the unquantized recurrence gives the exact identity

\[
\Delta_t=A_t\Delta_{t-1}+R_t
=R_t+\sum_{i=1}^{t-1}(A_tA_{t-1}\cdots A_{i+1})R_i,
\qquad \Delta_0=0.
\]

The DAMP score for channel \(u\) weights a sampled local squared error
\(e_{t,u}\) by the scalar retention estimate

\[
C_u=\mathbb E_{\mathrm{cal}}\!\left[
e_{t,u}\left(1+\sum_{j=1}^{H}\prod_{r=1}^{j}a_{t+r,u}^{2}\right)
\right].
\]

This is an empirical allocation score, not a bound on the exact error
recursion above. The full transition contains the key-dependent rank-one
factor \(I-\beta_tk_tk_t^{\mathsf T}\), which can couple channels. A scalar
product of diagonal decay values does not in general capture that coupling,
cross-channel error transfer, output projection, or errors beyond the chosen
calibration horizon. The paper presents the score as an estimate; this screen
does not recast it as a theorem.

Under the additional assumptions \(\|k_t\|_2=1\), \(0<\beta_t<1\), and
\(\|\Lambda_t\|_2\leq1\),

\[
\|A_t\|_2\leq
\|I-\beta_tk_tk_t^{\mathsf T}\|_2\|\Lambda_t\|_2\leq1.
\]

Submultiplicativity then gives the standard worst-case bound

\[
\|\Delta_t\|_F\leq\sum_{i=1}^{t}\|R_i\|_F.
\]

For normalized \(q_t\), the one-step readout error obeys
\(\|\widetilde S_t^{\mathsf T}q_t-S_t^{\mathsf T}q_t\|_2
\leq\|\Delta_t\|_F\). These are elementary norm consequences under the
stated contraction assumptions. They are not DAMP's score, do not imply
decay-aware channel ordering, and are not claimed as KSKBL contributions.

## Relevance to KSKBL

DAMP is direct component prior art for calibration-based mixed precision of
recurrent states and for using retention statistics when allocating state
bits. Its GDN/KDA recurrence explicitly stores key–value associations and
uses \(q_t\) to read them, so it fails the repository's project-specific
Keyless criterion. Its risk score cannot be transplanted as a KSKBL guarantee
without deriving the error products for the candidate's complete transition
operator and measuring output or task loss. The reported accuracy and speed
numbers are source-reported; no experiment or CUDA code was reproduced.

This source narrows future KSKBL engineering claims about recurrent-state
quantization. It does not establish equivalence to an unspecified KSKBL
core, and it does not open a candidate. Human review remains pending.
