# Q-Delta prior-art screen

## Status and scope

- **Review date:** 2026-12-06.
- **Sources:** Park, Kim, and Park, “Q-Delta: Beyond Key–Value Associative
  State Evolution,” arXiv:2606.08804v1 (2026-06-07), and its ICML 2026
  proceedings record in PMLR 306. The arXiv full HTML was inspected through
  the state update, readout expansion, stability claims, chunkwise form, and
  relevant ablations.
- **Classification:** direct prior art for query-conditioned feedback in a
  key-value delta-state update, including a mixed key/query prediction error
  and chunkwise-parallel execution.
- **KSKBL disposition:** not a candidate. Its state is written along the
  current key direction, and its query read expands to query matching against
  time-evolved historical keys. It does not define the required Mercer kernel
  on complete ordered prefixes.
- **Evidence boundary:** the paper's training results and custom Triton code
  were not reproduced. This screen is not an originality review of Q-Delta
  itself and does not claim full-model equivalence to any KSKBL candidate.

## Research question

Does query feedback in a recurrent state write create a Keyless sequence
mechanism, and what part of that update should a future KSKBL candidate
already treat as prior art?

## Primary-source equations

The paper uses a matrix state (S_t\in\mathbb{R}^{d_v\times d_k}),
projected keys (k_t\in\mathbb{R}^{d_k}), queries
(q_t\in\mathbb{R}^{d_k}), and values (v_t\in\mathbb{R}^{d_v}). Its
gated Q-Delta recurrence is

\[
S_t=\alpha_tS_{t-1}
  \left(I-\beta_t(k_tk_t^\top+\lambda_tq_tk_t^\top)\right)
  +\beta_tv_tk_t^\top,
\]

where \(\alpha_t\) is a state-decay gate, \(\beta_t\) is the update
strength, and \(\lambda_t\) controls query feedback. The appendix
parameterizes \(\lambda_t\) as a learned head-wise sigmoid of the hidden
representation. Define the mixed direction

\[
x_t=k_t+\lambda_tq_t.
\]

Then the same recurrence is

\[
S_t=\alpha_tS_{t-1}
  +\beta_t\left(v_t-\alpha_tS_{t-1}x_t\right)k_t^\top.
\]

This exposes the exact operation: the query changes the residual used to
compute the update, while the update remains an outer-product write along
the key. The output is read from the key-value state by
\(o_t=S_tq_t\). For \(\lambda_t=0\), the recurrence reduces to the
corresponding gated delta update; with \(\alpha_t=1\), this is the ordinary
DeltaNet form. These restrictions do not turn the full Q-Delta model into
those baselines.

## Why the read remains query-addressed

For a linear recurrence (S_t=S_{t-1}P_t+\eta_tv_tk_t^\top\), the paper
expands the prior-state query read as

\[
S_{t-1}q_t
 =\sum_{\tau<t}v_\tau\,\eta_\tau
   q_t^\top\left(\prod_{j=\tau+1}^{t-1}P_j^\top\right)k_\tau.
\]

The transformed past key
\(\tilde{k}_{\tau,t}=(\prod_{j=\tau+1}^{t-1}P_j^\top)k_\tau\)
shows that the read weights past values by a current-query-to-evolved-key
inner product. A fixed-size matrix state does not remove this function-level
addressing. The Q-Delta update also preserves explicit key projections and
key-directed writes. It therefore fails the repository's strict Keyless
criterion even though the full key history is not stored as an explicit
token table.

The inner products in this read are not, by themselves, a Mercer kernel on
complete ordered prefixes. The paper's kernel-independent learning rule is a
query/key associative memory update; it specifies no positive-definite
sequence kernel used to form the recurrent state or the predictor.

## Stability result and independent algebra check

For the non-decayed recurrence in Lemma 3.1, let
\(x_t=k_t+\lambda_tq_t\),
\(\tilde e_t=v_t-S_{t-1}x_t\), and
\(a_t=k_t^\top x_t\). Substituting the state update gives

\[
v_t-S_tx_t=(1-\beta_ta_t)\tilde e_t.
\]

Thus the claimed one-step contraction follows under the stated sufficient
condition \(\beta_ta_t\in(0,2)\), with contraction factor
\(|1-\beta_ta_t|<1\). This condition is data-dependent; it is not an
unconditional stability guarantee for arbitrary queries and keys. The
paper's global tracking bound further assumes a uniform contraction factor
and bounded residual drift. The update identity and the scalar contraction
factor were checked directly from the displayed recurrence. No numerical
reproduction of the paper's training diagnostics or model experiments was
performed.

## Relationship to KSKBL and candidate gate

Q-Delta establishes prior art for using a query-derived prediction error to
change a recurrent key-value memory write. It is not a KSKBL core because:

- its persistent matrix maps key directions to value vectors;
- the current query reads that matrix and, when expanded, weights historical
  values by their evolved-key similarities;
- its query/key inner products do not define a complete-prefix Mercer kernel;
- its update is a delta-rule memory correction, not a kernel learning rule.

This is not equivalent to an unspecified KSKBL model. A future candidate must
derive a distinct causal read/write operator that does not retrieve
token-indexed values through query-key matching and must define how a
positive-definite sequence kernel materially participates in that operator.
Adding query feedback to a key-directed delta write, renaming the mixed
direction, or changing its scalar gate is not a distinct KSKBL contribution.

## Resources and experiment scope

The recurrent state contains (d_vd_k) coefficients per head, and the
source gives an (O(d_vd_k))-scale update/read for fixed head widths and
linear dependence on sequence length. Chunkwise training uses an explicit
parallel formulation and a custom Triton kernel. The reported throughput,
quality, and recall comparisons are source-reported only. This audit did not
reproduce them or certify their generality.

No K19 candidate was opened. K0–K18 remain rejected, Phase 3 has no admitted
candidate, and Phases 4–6 remain gated. Human review remains pending.

## References

- Sumin Park, Seojin Kim, and Noseong Park. “Q-Delta: Beyond Key–Value
  Associative State Evolution.” *Proceedings of the 43rd International
  Conference on Machine Learning*, PMLR 306:96722–96739, 2026.
  [PMLR proceedings](https://proceedings.mlr.press/v306/park26f.html).
- Sumin Park, Seojin Kim, and Noseong Park. “Q-Delta: Beyond Key–Value
  Associative State Evolution.” arXiv:2606.08804v1 (2026-06-07).
  [Official arXiv full HTML](https://arxiv.org/html/2606.08804v1),
  [abstract and version history](https://arxiv.org/abs/2606.08804).
