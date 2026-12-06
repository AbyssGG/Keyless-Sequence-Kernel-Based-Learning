# Triadic linear attention prior-art screen

## Status and scope

- **Review date:** 2026-12-06.
- **Source:** Oliver Sieberling, Bharat Runwal, David Jin, Ryan Chin,
  Rameswar Panda, and Yoon Kim, “Triadic Linear Attention:
  Three-Dimensional Recurrent States for Long-Context Sequence Modeling,”
  arXiv:2609.36529v1 (2026-09-29). The official arXiv PDF and HTML were
  inspected.
- **Classification:** direct prior art. Its basic triadic state operator is
  exactly equivalent, up to a tensor-mode permutation, to the order-three
  additive RunningTensor operator. Its slice-wise forgetting and joint-key
  delta update are further structured variants of that core.
- **KSKBL disposition:** not a candidate. Both keys are read by current
  queries to retrieve historical values, so the mechanism fails the strict
  Keyless criterion. The source does not define a Mercer kernel on complete
  ordered prefixes.
- **Human review:** pending. The reported experiments and code were not
  reproduced or audited.

## Operator and equation-level comparison

For Triadic Linear Attention (TLA), let (k_t\in\mathbb{R}^{d}),
\(k'_t\in\mathbb{R}^{E}\), and (v_t\in\mathbb{R}^{d}\). The basic
operator is

\[
T_t=T_{t-1}+k_t\otimes k'_t\otimes v_t,
\qquad
y_t=\sum_{i\leq t}v_i(q_t^\top k_i)(q_t'^\top k'_i).
\]

RunningTensor (RT) writes (v_t\otimes k_t\otimes r_t) and reads it with
\(q_t,u_t\), yielding

\[
S_t=S_{t-1}+v_t\otimes k_t\otimes r_t,
\qquad
o_t=\sum_{i\leq t}v_i(k_i^\top q_t)(r_i^\top u_t).
\]

Set (d_v=d_k=d), (d_r=E), (k'_t=r_t), (q'_t=u_t), and define
the invertible mode permutation
\[
T_t[a,e,b]=S_t[b,a,e].
\]
Then (T_t=T_{t-1}+k_t\otimes k'_t\otimes v_t) and
\(y_t=o_t\) for every input sequence and every step. This is exact
equivalence of the additive core recurrence/read, not merely an analogy.
Both recover ordinary causal linear attention when the second address
dimension is one and its write/read feature is fixed to one.

The update variants also intersect exactly under stated restrictions. TLA
combines its joint-key delta update with a state decay before the erase. When
the decay is scalar across every tensor slice, mapping the modes above gives
the same residual write as RT's third-order delta update. TLA's per-slice
decay along the second-key axis is a more general decay pattern than RT's
scalar per-head factor. This equation-level relationship does not establish
equivalence of the full model implementations.

The full systems differ. TLA applies the tensor operator inside Gated
DeltaNet and scalar-gated linear-attention mixers, adds a learned second key
and query, supports channel-wise slice forgetting, and provides tiled
chunkwise GPU kernels. RT uses a different block construction, including
query-skip gates, expanded normalized query/key features, ConcOnlyC channel
mixing, and output gating. These differences matter for full-model
comparison, but they do not make the shared rank-one triadic state/read
primitive a new KSKBL mechanism.

The TLA paper also places its mechanism in the established tensor-product
representation family. It cites Smolensky's 1990 account of outer-product
binding, additive superposition, and contraction-based unbinding, and
identifies Schlag and Schmidhuber's 2018 NeurIPS model as the closest prior
third-order recurrent tensor-product system. That RNN stores
source-entity/relation/target-entity bindings and performs multiple
unbindings for graph traversal. This is direct component/family prior art
for third-order tensor memory inside a recurrent model. The graph-traversal
operations and objective differ from TLA's second-key state-capacity
extension; no complete-model equivalence between those systems is asserted.
The Smolensky full text was not inspected in this pass; the relationship
above is recorded from TLA's explicit related-work discussion.

## Keyless and kernel analysis

The expanded read multiplies each historical value by
\((q_t^\top k_i)(q_t'^\top k'_i)\). The current token therefore addresses
past key pairs to retrieve their associated values. Higher tensor order,
absence of a materialized key-value table, and linear-in-sequence-length
execution do not remove this query-addressed retrieval; the operator fails
the project's strict Keyless gate.

If query and stored-key maps are tied, the product score has a tensor-product
feature interpretation with \(\psi(x)=k(x)\otimes k'(x)\). In the model,
queries and keys are separately projected roles, and the read is causal.
The source does not establish symmetry and positive semidefiniteness on
complete ordered prefixes. The score component is not, by itself, the
operative KSKBL sequence kernel required by the repository definition.

## Resource and evidence boundary

The state contains (d^2E) scalars per head. A dense state update and
two-axis read scale with this state size; setting (E=d) gives cubic width
cost. TLA's chunked kernels tile the state and avoid holding the complete
head state on one streaming multiprocessor, but tiling does not change the
logical state size. Any resource comparison must include projections,
state traffic, and kernels, not just parameter count or sequence-length
scaling.

The paper reports synthetic recall, language-modeling, state-matched, and
hybrid-model experiments. Those are source-reported results and were not
reproduced here; they are not evidence about KSKBL.

## Adversarial conclusion

P203 records RT; this screen records the closely related TLA formulation.
Their additive third-order state/read operators are mathematically
equivalent under a mode permutation. Their scalar-decay delta variants also
coincide under the stated parameter restriction, while TLA's second-key
slice decay and each paper's surrounding layer design distinguish the
broader implementations. No plagiarism or priority conclusion about the
authors' relationship is inferred from mathematical overlap.

This finding strengthens the prior-art boundary: tensorizing recurrent
linear-attention memory, adding a second key/query axis, and extending the
linear-attention delta update cannot be claimed as a KSKBL contribution.
No KSKBL candidate or implementation was opened. Phase 3 remains open;
Phases 4–6 remain gated. The screen does not prove global novelty or
non-novelty of an unspecified future mechanism.

## Primary sources

- Oliver Sieberling, Bharat Runwal, David Jin, Ryan Chin, Rameswar Panda,
  and Yoon Kim. “Triadic Linear Attention: Three-Dimensional Recurrent
  States for Long-Context Sequence Modeling.” arXiv:2609.36529v1
  (2026-09-29). [Official arXiv PDF](https://arxiv.org/pdf/2609.36529),
  [official arXiv HTML](https://arxiv.org/html/2609.36529), and
  [abstract/metadata page](https://arxiv.org/abs/2609.36529). Equations
  (2)–(5), Section 2.5, and the related-work discussion were inspected.
- Luca Herranz-Celotti, Ermal Rrapaj, and Vincent Guigue. “RunningTensor:
  Generalizing Linear Attention to Higher-Order Recurrent States.”
  arXiv:2609.12814v1 (2026-09-11). [Official arXiv PDF](https://arxiv.org/pdf/2609.12814)
  and [official arXiv HTML](https://arxiv.org/html/2609.12814). Sections
  2.2–2.3 and the tensor delta update were inspected. Its author metadata
  discrepancy is recorded in P204.
- Imanol Schlag and Jürgen Schmidhuber. “Learning to Reason with Third-Order
  Tensor Products.” NeurIPS 2018. [Official proceedings page](https://proceedings.neurips.cc/paper_files/paper/2018/hash/a274315e1abede44d63005826249d1df-Abstract.html)
  and [official paper PDF](https://proceedings.neurips.cc/paper_files/paper/2018/file/a274315e1abede44d63005826249d1df-Paper.pdf).
  The paper's tensor-product equations, recurrent storage, graph operations,
  and readout were inspected.
- Paul Smolensky. “Tensor product variable binding and the representation
  of symbolic structures in connectionist systems.” *Artificial
  Intelligence* 46(1–2), 159–216 (1990).
  [DOI](https://doi.org/10.1016/0004-3702(90)90007-M). Its role as a
  mathematical antecedent is reported as cited by TLA; the original full
  text was not inspected in this pass.
