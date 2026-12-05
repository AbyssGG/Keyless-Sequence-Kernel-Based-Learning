# K17: RKHS projection transition

## Status

**Rejected as a KSKBL core before implementation.** The independent derivation produces
an input-conditioned rank-one contraction in a reproducing kernel Hilbert space (RKHS).
For finite feature maps, this is the generalized Householder transition family used by
DeltaProduct and the tracking channel of Streaming Recurrent Memory (SRM). The candidate
identifies no distinct sequence-learning task or capability. In an exact
infinite-dimensional RKHS, the explicit state generally needs a growing kernel-section
expansion, so it does not meet the fixed-size streaming-state objective. The search is
targeted and non-exhaustive; human review remains pending. No implementation, tests, or
experiments were made.

## Research question and assumptions

Can input-dependent transformations of a bounded state preserve order information
without storing token-addressed values? Let the token domain be \(\mathcal X\), and let
\(k:\mathcal X\times\mathcal X\to\mathbb R\) be symmetric positive semidefinite with
\(k(x,x)>0\). In its RKHS \(\mathcal H_k\), define the canonical section
\(\phi(x)=k(x,\cdot)\), the unit section \(u_x=\phi(x)/\sqrt{k(x,x)}\), and the
orthogonal projector

\[
P_x f=\langle f,u_x\rangle_{\mathcal H_k}u_x.
\]

For a prefix \(x_{1:t}\), initialize with nonzero \(f_0\in\mathcal H_k\) and choose
\(\beta_t=\beta(x_t)\in[0,2]\):

\[
f_t=(I-\beta_tP_{x_t})f_{t-1}.
\]

A zero initial state stays zero, so nonzero initialization is necessary. A provisional
vector-valued linear readout is \(z_t=W^*f_t+b\), where the columns of \(W\) lie in
\(\mathcal H_k\). A categorical task could train this readout and \(\beta\) with
next-token cross-entropy. This supplies only a conventional possible objective; it is
not a distinct learning rule.

## Derivation and properties

By the reproducing property, \(\langle f,\phi(x)\rangle=f(x)\), so

\[
P_x f=\frac{f(x)}{k(x,x)}\phi(x),\qquad
f_t=f_{t-1}-\beta_t\frac{f_{t-1}(x_t)}{k(x_t,x_t)}k(x_t,\cdot).
\]

The kernel section determines the transition direction, so changing \(k\) can change
inference. The identity is a direct RKHS projection calculation, not a new theorem.

Because \(P_x=P_x^*=P_x^2\), the transition has eigenvalue \(1-\beta_t\) on the section
direction and eigenvalue 1 on its orthogonal complement. Therefore

\[
\|f_t\|^2=\|f_{t-1}\|^2-
\beta_t(2-\beta_t)|\langle f_{t-1},u_{x_t}\rangle|^2
\le \|f_{t-1}\|^2.
\]

At \(\beta=2\) it is a reflection; at \(\beta=1\) it removes the section component. For
unit sections \(u,v\), the projectors \(P_u=uu^*\) and \(P_v=vv^*\) do not commute when
\(0<|\langle u,v\rangle|<1\). Their ordered product can thus be order-sensitive. These
are standard projection and Householder facts.

## State and resource analysis

The proposed sequence interface accepts inputs shaped \([B,N,D]\), carries one state
vector shaped \([B,H]\) per layer, and emits logits shaped \([B,N,V]\). Reset restores
the nonzero initial state; a step or chunk call applies the same recurrence in token
order. Padding and reset masks would need explicit semantics in an implementation. These
are interface specifications only; K17 was not implemented.

For a finite feature map \(\psi:\mathcal X\to\mathbb R^H\), set
\(k(x,y)=\langle\psi(x),\psi(y)\rangle\) and \(u_t=\psi(x_t)/\|\psi(x_t)\|\). Then

\[
h_t=(I-\beta_tu_tu_t^\top)h_{t-1}.
\]

For batch size \(B\), length \(N\), input dimension \(D\), state dimension \(H\),
vocabulary size \(V\), and depth \(L\), a learned dense \(D\)-to-\(H\) feature map plus
the state transition costs \(O(BLNDH)\) forward work; the rank-one transition itself
costs \(O(BLNH)\). A linear readout at every position adds \(O(BLNHV)\). The
corresponding reverse-mode backward cost has the same asymptotic order, so training work
is \(O(BLN(DH+HV+H))\), up to constant factors. For affine strength maps, parameters are
\(O(L(DH+D+HV+H+V))\), including feature, strength, readout, bias, and initial-state
terms. Inference state is \(O(BLH)\); explicit training activations require
\(O(BLNH+BLNV)\), excluding framework workspaces. These are arithmetic-order estimates,
not measured costs. The recurrence has no demonstrated efficient parallel-training
algorithm in this candidate record; associativity of matrix composition alone does not
establish a low-cost scan.

In an exact infinite-dimensional RKHS, an update may add a new section \(k(x_t,\cdot)\).
For a strictly positive-definite kernel and distinct inputs, finite sets of sections are
linearly independent. An explicit exact support expansion can therefore grow with \(t\).
Evaluating \(f_{t-1}(x_t)\) from that expansion costs \(O(t)\) kernel evaluations in the
generic case, giving \(O(N^2)\) sequence work and \(O(N)\) support storage. This does
not prove that every nonlinear compressed realization is impossible.

The finite-feature version has fixed state but reduces to an input-conditioned rank-one
linear recurrence. In the exact expansion, each new input is compared with historical
sections to update the function state. This does not retrieve stored token values, but
the function-level Keyless classification needs review under the project's strict gate.

## Adversarial prior-art comparison

- **DeltaProduct** (Siems et al., NeurIPS 2025) updates recurrent state with factors
  \(I-\beta_{i,j}k_{i,j}k_{i,j}^{\top}\). For one factor, one value column, zero
  additive write, and a matching normalized finite feature map, its transition is
  exactly K17. DeltaProduct's full multi-factor model is more general; this is not
  full-model equivalence.

- **Streaming Recurrent Memory** (Elsayed et al., arXiv:2610.34833v1, 2026) uses
  \(z_t=(I-\beta_tu_tu_t^\top)z_{t-1}\) on a separate tracking vector. With matching
  finite feature-axis and strength maps, this equation is identical. SRM's full model
  also has a query-addressed associative memory, so it is not classified as a Keyless
  KSKBL equivalent.

- **Orthogonal recurrent networks** (Mhammedi et al., ICML 2017) use Householder
  products to parameterize orthogonal recurrent transitions. Their standard transition
  is not per-token kernel-conditioned; this is family-level geometric prior art, not
  full-operator equivalence.

- **Recurrent signature-RKHS models** and recurrent kernel machines establish broad
  RKHS interpretations and kernel-based sequence learning. A generic RKHS
  reinterpretation is not itself a contribution.

- **Dynamic Compression in Recurrent Networks** (Pari et al., arXiv:2608.17896v1,
  2026) retains the raw prefix and selectively reprocesses earlier tokens. It is a
  separate compute–memory tradeoff, but its total persistent history grows with sequence
  length and so does not meet KSKBL's fixed total-history-memory objective.

The strongest finding is restricted transition-family identity in finite features and
equation identity with SRM's tracking channel under matched maps. No complete-model
equivalence is claimed. The infinite-dimensional version is a direct Hilbert-space lift
of the same projection operator and has no demonstrated fixed-size exact realization.

## KSKBL admission review

| Criterion | Finding |
| --- | --- |
| Keyless | The finite state applies a current-input transition without a token-address/value table. The exact RKHS expansion scores the current input against historical sections; strict function-level classification is unresolved. |
| Sequence | The recurrence is causal and can be order-sensitive. |
| Kernel-Based | A token-domain PSD kernel changes transition axes, but no independent sequence-history kernel or kernel-specific learning objective was established; the induced state kernel is post hoc. |
| Learning | A conventional readout loss can be attached, but no distinct estimator, objective, or learning guarantee was derived. |
| Fixed-size state | Finite explicit features give fixed state within the established Householder family. The generic exact RKHS expansion can grow with sequence length. |
| Research value | No task-level or operator-level contribution beyond the known transition family was established. |

## Decision and next constraint

K17 is **Rejected** before implementation. This does not assert that every Mercer-kernel
recurrent transition is equivalent to DeltaProduct or SRM. It records that this
candidate has no demonstrated distinction after the finite-state overlap and
infinite-state resource audit. Do not retry by changing \(\beta\), renaming the feature
direction, or adding an RKHS interpretation.

A future candidate must identify a concrete failure of the closest input-dependent
Householder and recurrent-kernel methods, derive a kernel-dependent causal operator with
a falsifiable property, and give exact state/read equations plus a resource-matched
distinction. Its kernel domain must be justified as more than token geometry, and its
fixed-state realization must be derived.

## Provenance and review

- Independent derivation and targeted prior-art review: 2026-12-05.

- Sources inspected: DeltaProduct arXiv v7 full text and NeurIPS 2025 record; SRM
  arXiv v1 full text; Dynamic Compression arXiv v1 full text; Mhammedi et al. official
  PMLR record; local admission rules and research indexes.

- Literature scope: targeted and non-exhaustive; no global originality claim.

- Code, data, diagrams, and experiments copied: none.

- Human originality review: pending.

- Related archival commit: recorded in `research/PROVENANCE.md` after commit creation.
