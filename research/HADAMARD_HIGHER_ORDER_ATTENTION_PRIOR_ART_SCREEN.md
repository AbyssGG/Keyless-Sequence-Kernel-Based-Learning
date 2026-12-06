# Hadamard higher-order attention prior-art screen

## Status and scope

- **Review date:** 2026-12-06.
- **Sources:** the official arXiv HTML for Ackermann et al.,
  arXiv:2602.12128v1 and v2, plus the official arXiv HTML for Based,
  TaylorShift, and PolySketchFormer. Version-specific titles, equations, and
  chronology are recorded below.
- **Classification:** direct mechanism-family prior art for factorized
  higher-order query–key scores, Kronecker-lifted features, and finite
  recurrent linear-attention states. HLA v1 (2026-02-12) already gives an
  F-factor shared-query score and an additive lifted context state. Its
  two-factor operator is a tied-query subfamily of TLA's two-query operator
  when feature maps, dimensions, and normalization are aligned. HOLA v2
  (2026-11-25) gives a later factor-untied formulation. These relations do
  not imply equivalence of complete model stacks.
- **KSKBL disposition:** not a candidate. The read uses current query features
  to address stored key features and retrieve token-indexed historical
  values. It fails the repository's strict Keyless gate. These papers do not
  define the required positive-definite kernel on complete ordered prefixes.
- **Audit status:** Pending Review. This is a scoped prior-art screen, not a
  global novelty certification. Source-reported experiments were not
  reproduced.

## Factorized score and lifted-state identity

For two factors, let \(q_i^{(1)}, k_j^{(1)} \in \mathbb{R}^{d_1}\),
\(q_i^{(2)}, k_j^{(2)} \in \mathbb{R}^{d_2}\), and
\(v_j \in \mathbb{R}^{d_v}\). The factorized score is

\[
A_{ij}=\left((q_i^{(1)})^\top k_j^{(1)}\right)
        \left((q_i^{(2)})^\top k_j^{(2)}\right).
\]

Define lifted features

\[
\tilde q_i=q_i^{(1)}\otimes q_i^{(2)},\qquad
\tilde k_j=k_j^{(1)}\otimes k_j^{(2)}.
\]

The tensor-product inner-product identity gives

\[
A_{ij}=\tilde q_i^\top\tilde k_j.
\]

For causal unnormalized reads, the history state and output are

\[
S_t=\sum_{j\le t}\tilde k_jv_j^\top,\qquad
y_t=\tilde q_t^\top S_t
    =\sum_{j\le t}v_jA_{tj}.
\]

Reshaping \(S_t\) as a three-way tensor is an index-layout change, not a new
operator. In particular, choosing the two key factors as TLA's two key axes
and permuting the value mode yields its additive rank-one tensor write and
two-factor contraction. The same core is equivalent to RunningTensor under
the mode permutation recorded in `TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md`.
For row-normalized attention, the denominator can be accumulated in
\(z_t=\sum_{j\le t}\tilde k_j\) and read as \(\tilde q_t^\top z_t\), provided
the score domain and normalization convention are shared. Nonnegative
features are one sufficient way to keep the denominator nonnegative; they do
not change the query-address semantics.

Ackermann et al.'s current HOLA formulation allows a distinct query and key
feature map at each factor and evaluates the lifted state with the usual
linear-attention reassociation. Its F=2 unnormalized numerator is therefore
exactly the factorized operator above for matching feature maps. HOLA's
normalized read is also represented by the same state plus its normalizer
when the feature domain and denominator rule match. This is exact
equivalence of the specified score/read operator under those conditions, not
of all projections, gates, residual paths, training recipes, or full
architectures.

HOLA defines its feature maps to have nonnegative outputs. A literal shared
instance therefore requires TLA's factor features to lie in that domain.
The tensor-product identity remains valid for signed vectors, but that
algebraic fact does not expand HOLA's stated feature domain. The unnormalized
identity compares the score numerator; matching the full normalized read
also requires the same denominator convention.

HOLA's tied-query rank result is a separate mathematical claim. With a shared
query map across F factors, the lifted queries lie in the symmetric tensor
subspace of dimension \(\binom{d_\phi+F-1}{F}\); distinct query maps remove
that particular symmetry restriction, with the general upper bound
\(\min(N,d_\phi^F)\). The proof is a score-matrix rank bound. It is not a
result about Keyless sequence learning, and it does not make the key-query
read a sequence-history Mercer kernel.

The HOLA discussion also distinguishes query/key-map tying from
factor-to-factor tying. PolySketchFormer uses different query and key maps,
but repeats the same query map across the Hadamard factors; under HOLA's
rank argument, changing only key maps does not remove the symmetric-subspace
ceiling. A comparison that records only “tied” or “untied” without naming
which maps are shared is underspecified.

## HLA v1 relation to TLA

The v1 manuscript is titled *HLA: Hadamard Linear Attention* and is dated
2026-02-12. It defines an F-factor Hadamard product of separable score
matrices. Each factor uses the same query feature map \(\phi_q\), but can use
a different key feature map \(\phi_{k_f}\). For F=2, its score is

\[
A_{ij}=\bigl(\phi_q(q_i)^\top\phi_{k_1}(k_j)\bigr)
       \bigl(\phi_q(q_i)^\top\phi_{k_2}(k_j)\bigr).
\]

Writing
\(\tilde q_i=\phi_q(q_i)\otimes\phi_q(q_i)\) and
\(\tilde k_j=\phi_{k_1}(k_j)\otimes\phi_{k_2}(k_j)\), the tensor identity is
\[
A_{ij}=\tilde q_i^\top\tilde k_j,\qquad
C_t=C_{t-1}+\tilde k_t\otimes v_t,\qquad
o_t=\tilde q_t^\top C_t
    =\sum_{j\le t}v_jA_{tj}.
\]
The v1 sequential form therefore accumulates the outer product of the two
key features and the value. Contracting that state with two copies of the
query feature gives the same unnormalized numerator as the factorized
identity above. This tied-query operator predates TLA v1's 2026-09-29
two-query tensor form. More precisely, HLA v1 covers the tied-query case
\(q'_i=q_i\) of that two-factor operator; it does not disclose TLA's general
independent-query setting merely by virtue of this overlap. Matching the
complete normalized output additionally requires the same feature domain,
causal mask, and row-normalization rule. HLA's v1 state update is additive;
the equation-level match does not cover TLA's full delta-write variants or
the surrounding layer designs.

HOLA v2 changes the title and permits factor-untied query and key maps. Its
broader formulation must be attributed to v2 unless the specific claim is
independently present in v1. Equation-level overlap establishes neither
copying nor a relationship between the author groups.

## Relation to earlier polynomial attention

Based (Arora et al., 2024) and TaylorShift (Nauen et al., 2024) precede the
reviewed HOLA v2 and are direct prior art for efficient degree-two
query–key interactions. PolySketchFormer (Kacham et al., 2024; first arXiv
submission 2023) is prior art for higher-degree polynomial-kernel attention
with sketch-based feature approximations and causal block handling.

Scope matters. The full second-order Taylor score in Based and TaylorShift is
\(1+x+x^2/2\), with \(x=q^\top k\). Its quadratic monomial has the exact
Kronecker factorization

\[
x^2=(q\otimes q)^\top(k\otimes k),
\]

but this monomial alone is not the complete Taylor score or normalized
attention operator. The constant, linear, and quadratic terms together can
be represented by a concatenated polynomial feature map; they are not
equivalent to the isolated F=2 product without adding the lower-order
components. HOLA describes the earlier work as using an F=2 tied Hadamard
construction and identifies the degree-two factorization. This screen
therefore records component-level overlap and does not infer complete
operator equivalence from that description. PolySketchFormer targets higher
polynomial degrees with randomized/sketched features, which is related
polynomial-attention prior art but is not the same exact finite rank-one
tensor recurrence as the TLA/HOLA F=2 identity.

All of these attention mechanisms use query-to-key scores to weight stored
values. A positive-definite token-pair feature kernel, when the feature maps
are tied to one common domain, does not by itself constitute a kernel on
complete ordered prefixes. Separate learned query and key maps need not
induce a symmetric positive-semidefinite kernel. Consequently, the
“polynomial kernel” label in PolySketchFormer and the feature-kernel view of
linear attention do not satisfy the project's Keyless and sequence-kernel
requirements by themselves.

## Version chronology and evidence limits

The arXiv record reports HLA v1 on 2026-02-12 and HOLA v2 on 2026-11-25.
The v1 full HTML was inspected and contains the shared-query F-factor score
and additive lifted state described above. It does not contain the v2
factor-untied query formulation documented in the current HTML. TLA v1 was
posted on 2026-09-29. The tied-query two-factor score and its additive
lifted-state form are present in the earlier HLA v1 source; the factor-untied
HOLA v2 formulation is later than TLA v1. The arXiv abstract metadata still
displays the v1 title and abstract while the v2 HTML body uses the HOLA title.
No priority, copying, or author-relationship claim is inferred beyond the
dated, inspected equations.

## Resource and evidence boundary

For factor widths \(d_1,d_2\), value width \(d_v\), and sequence length
N, the uncompressed lifted state contains \(d_1d_2d_v\) scalars per head.
Dense update/read work is linear in N for fixed widths but scales with the
lifted width product; with all widths equal to \(d\), the state and per-token
dense interaction work scale cubically in d. For F factors of width
\(d_\phi\), the lifted state contains \(d_\phi^F d_v\) values. This is not a
width-free or automatically minimal computation. Projection, tensor
construction, state traffic, normalizer updates, and parallel-training
activations must also be counted.

Reported HLA/HOLA, Based, TaylorShift, and PolySketchFormer experiments are
source-reported results only. They were not reproduced in this screen. No
code, data, figures, or reported metrics were copied.

The isolated NumPy diagnostic
`diagnostics/test_factorized_attention_identity.py` compares direct
causal scores, a Kronecker-lifted state, and a reshaped third-order tensor
state. It ran with seed 11 at N=7, d1=3, d2=4, and dv=5; both state-based
outputs had maximum absolute error 3.552713678800501e-15 from the direct sum.
The reproducible unittest passed at absolute and relative tolerance 1e-12.
This verifies only the algebraic reindexing identity;
it is not a model, learning, performance, or originality experiment. The
diagnostic uses NumPy and is not part of the PyTorch core. Pyink is not
installed in the active Python environment; the diagnostic's 80-character
line limit was checked manually.

## Adversarial conclusion

The product of two query–key inner products, its Kronecker feature lift, its
linear-attention state reassociation, and its rank-one three-way tensor
storage are not distinct mechanisms from one another when the dimensions and
maps are aligned. TLA and RunningTensor occupy this exact additive
state/read family. HLA v1 predates TLA and discloses the tied-query F-factor
score and additive lifted-state form; TLA's independent-query and delta-write
variants require separate comparison. HOLA v2 provides a later factor-untied
formulation and tied-query rank analysis. Based and TaylorShift establish
earlier degree-two polynomial attention components, while PolySketchFormer
extends polynomial-attention computation with sketching. Full systems and
their training/inference implementations remain distinct where noted above.

These mechanisms fail KSKBL's strict Keyless criterion and do not establish
an operative Mercer kernel over ordered histories. They occupy a substantial
part of the factorized higher-order attention design space, but they do not
prove that every possible Keyless sequence-kernel mechanism is already
known. No KSKBL candidate, core implementation, or learning experiment was
opened. One isolated algebraic diagnostic passed; it does not advance
originality or learning verification. Phase 3 remains open; Phases 4–6
remain gated.

## Primary sources

- Hanno Ackermann, Hong Cai, Mohsen Ghafoorian, and Amirhossein Habibian.
  “HLA: Hadamard Linear Attention.” arXiv:2602.12128v1 (2026-02-12).
  [Official v1 HTML](https://arxiv.org/html/2602.12128v1). Equations (5),
  (11)–(17), factor count, shared-query form, causal state, and decay option
  inspected.
- Hanno Ackermann, Hong Cai, Mohsen Ghafoorian, and Amirhossein Habibian.
  “HOLA: Hadamard Higher-Order Attention.” arXiv:2602.12128v2 (2026-11-25).
  [Official v2 HTML](https://arxiv.org/html/2602.12128v2),
  [abstract and version history](https://arxiv.org/abs/2602.12128). Current
  HTML equations (5), (7)–(9), related work, and v2 date inspected.
- Simran Arora et al. “Simple Linear Attention Language Models Balance the
  Recall–Throughput Tradeoff.” arXiv:2402.18668v2 (2025-03-07).
  [Official arXiv HTML](https://arxiv.org/html/2402.18668). The causal
  recurrence and feature-map equations for the second-order Taylor score
  were inspected.
- Tobias Christian Nauen, Sebastian Palacio, and Andreas Dengel.
  “TaylorShift: Shifting the Complexity of Self-Attention from Squared to
  Linear (and Back) using Taylor-Softmax.” arXiv:2403.02920v2 (2024-07-17).
  [Official arXiv HTML](https://arxiv.org/html/2403.02920). Equations for
  the complete degree-two Taylor score and its efficient factorization were
  inspected.
- Praneeth Kacham, Vahab Mirrokni, and Peilin Zhong. “PolySketchFormer: Fast
  Transformers via Sketching Polynomial Kernels.” arXiv:2310.01655v3
  (2024-03-17); ICML 2024, PMLR 235, 22748–22770.
  [Official arXiv HTML](https://arxiv.org/html/2310.01655),
  [PMLR proceedings page](https://proceedings.mlr.press/v235/kacham24a.html).
  Polynomial-kernel attention and the sketching/causal-mask scope were
  inspected.
- Oliver Sieberling et al. “Triadic Linear Attention: Three-Dimensional
  Recurrent States for Long-Context Sequence Modeling.” arXiv:2609.36529v1
  (2026-09-29). [Official arXiv HTML](https://arxiv.org/html/2609.36529).
  Its relation to the lifted-state equation is recorded in
  `TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md`.
