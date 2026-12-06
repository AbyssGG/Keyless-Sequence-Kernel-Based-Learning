# RunningTensor higher-order memory prior-art screen

## Status and scope

- **Review date:** 2026-12-06.
- **Source:** Luca Herranz-Celotti, Ermal Rrapaj, and Vincent Guigue,
  “RunningTensor: Generalizing Linear Attention to Higher-Order Recurrent
  States,” arXiv:2609.12814v1 (2026-09-11). The official arXiv PDF and HTML
  were inspected. The PDF title page lists all three authors; the arXiv
  abstract page lists only Herranz-Celotti and Guigue. This discrepancy is
  recorded in P204.
- **Classification:** direct prior art for higher-order recurrent tensor
  memory, multi-axis query reads, rank-one tensor writes, and a third-order
  DeltaNet-style update.
- **KSKBL disposition:** not a candidate. The core read explicitly uses
  query vectors against key/address vectors to retrieve past values, so it
  fails the project's strict Keyless criterion. No complete-model
  equivalence to K0–K18 is claimed.
- **Human review:** pending. The source's results and implementation were
  not reproduced.

The related Triadic Linear Attention paper contains an additive order-three
state/read operator that is exactly equivalent under tensor-mode
permutation. Its separate screen records the equation-level mapping and the
distinctions between the full systems. See P205 and
`TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md`.

## Operator reviewed

For an order-three head, let \(v_t\in\mathbb{R}^{d_v}\),
\(k_t\in\mathbb{R}^{d_k}\), and \(r_t\in\mathbb{R}^{d_r}\) be value,
key, and second address vectors. The additive version stores

\[
S_t=S_{t-1}+v_t\otimes k_t\otimes r_t,
\qquad
o_t=\langle S_t,q_t,u_t\rangle.
\]

Expanding the state gives

\[
o_t=\sum_{i\le t}v_i(k_i^\top q_t)(r_i^\top u_t).
\]

The two address axes therefore create a multiplicative query-to-history
score. Order two recovers causal linear attention when the second address
dimension is one and its read/write vectors are fixed to one. The full model
adds a data-dependent retention factor, query-skip gates, a third-order
DeltaNet-style residual write, shared-channel projection/mixing, and output
gating. The source gives the update

\[
S_t=\alpha_tS_{t-1}+\beta_t
\bigl(v_t-\langle\alpha_tS_{t-1},\hat k_t,\hat r_t\rangle\bigr)
\otimes\hat k_t\otimes\hat r_t,
\qquad
o_t=\langle S_t,\hat q_t,\hat u_t\rangle.
\]

Its parallel expression uses the causal mask and cumulative decay ratios;
training uses the source's chunk-parallel UT/WY implementation, while
inference applies the recurrence step by step.

## Kernel and Keyless analysis

If query and stored-feature maps are tied, the multiplicative score has a
tensor-product feature interpretation:

\[
\psi(k,r)=k\otimes r,\qquad
\langle\psi(k,r),\psi(q,u)\rangle
=(k^\top q)(r^\top u).
\]

This is a positive-definite kernel on paired token features under that tied
feature-map condition. In the full model, queries and stored address vectors
are distinct learned roles, so the cross-score is not automatically
symmetric or positive definite on raw inputs. The paper does not define a
Mercer kernel on complete ordered prefixes, and its causal mask and
path-dependent decay are not a symmetric sequence Gram matrix. The product
of dot products is therefore a kernel component under specified feature
maps, not by itself a KSKBL sequence-kernel operator.

The Keyless failure is independent of that kernel classification. The
current queries \((q_t,u_t)\) score historical key/address pairs
\((k_i,r_i)\), and those scores weight the stored values \(v_i\). This is
query-addressed retrieval from the active stream. Query-skip gates can
attenuate or omit an axis in some configurations; they do not change the
full architecture's read/write semantics into a Keyless mechanism.

## Resource and evidence boundary

The persistent tensor contains \(d_vd_kd_r\) scalars per head. With all
three widths equal to \(W\), state storage and a dense per-token update/read
scale as \(O(W^3)\); the paper's linear-in-\(T\) statement holds with widths
fixed and does not imply constant cost in width. State dimension alone is
not a task-level memory-capacity theorem. The architecture also uses
projections, convolutions, gates, and output mixing, so tensor-state counts
are not total layer costs.

The arXiv v1 reports three-seed multi-query associative-recall results for
sequence lengths 1,024, 2,048, and 4,096, and reports per-layer parameter
counts and forward latency. Those are source-reported measurements, not
KSKBL experiments and not reproduced here. The paper's language-model
training description is not treated as evidence of KSKBL learning ability.

## Adversarial conclusion

Higher-order recurrent state, tensor-product query/key interactions,
multiple address axes, and rank-one higher-order memory writes are occupied
prior-art directions. A KSKBL candidate cannot claim these broad mechanisms
as new, and removing or renaming the query/key/address projections would not
be an independent derivation. A possible KSKBL contribution would have to
derive a materially different, genuinely Keyless operator, define an
operative positive-definite kernel on ordered prefixes or an explicit causal
history representation, and establish useful properties under matched
state and computation budgets.

This is a scoped prior-art screen, not a judgment about RunningTensor's own
originality. It does not prove complete-model equivalence to an unspecified
KSKBL candidate. No candidate, code, test, or experiment was added. No
third-party source code, data, figures, or reported results were copied or
reproduced.

## Primary source

Luca Herranz-Celotti, Ermal Rrapaj, and Vincent Guigue, “RunningTensor:
Generalizing Linear Attention to Higher-Order Recurrent States,”
arXiv:2609.12814v1 (2026-09-11). [Official arXiv PDF](https://arxiv.org/pdf/2609.12814),
[official arXiv HTML](https://arxiv.org/html/2609.12814), and
[abstract/metadata page](https://arxiv.org/abs/2609.12814). The PDF title page
and Sections 1–4 were inspected for authorship, equations, query-skip and
Delta updates, chunk training, and reported evaluation setup.
