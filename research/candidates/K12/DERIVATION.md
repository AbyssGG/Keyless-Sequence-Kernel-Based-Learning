# K12 screening record: group-product state with a kernel readout

## Status

**Rejected as a KSKBL core candidate before implementation.** The group-product
state solves a known finite-group sequence-composition task, and the proposed
kernel readout is a standard positive-definite kernel pullback. This record
does not claim that a complete KSKBL architecture is equivalent to the cited
neural networks or to a group-kernel method. No implementation, test, training
run, or benchmark was produced. Human review is pending.

## Research question

Can a causal, fixed-state sequence map preserve noncommutative order through a
keyless update, then use a valid kernel on the resulting state for learning?

The motivating constraint is that a commutative additive state loses order,
while storing token-addressed keys and values is disallowed by the project
definition. This is only a computational constraint; it does not itself
establish a task-level gap or originality.

## Hypothesis and definitions

Let \(G\) be a finite, non-Abelian group and let each input token be a group
element \(x_t\in G\). Define the prefix product

\[
g_0=e,\qquad g_t=g_{t-1}x_t.
\]

For a finite sequence \(w=(x_1,\ldots,x_n)\), write
\(\Pi(w)=x_1\cdots x_n\). Given any feature map \(\psi:G\to\mathcal H\) into a
real Hilbert space, define

\[
k_G(g,h)=\langle\psi(g),\psi(h)\rangle_{\mathcal H},\qquad
K(w,v)=k_G(\Pi(w),\Pi(v)).
\]

The proposed online computation updates \(g_t\) by group multiplication and
evaluates a kernel or kernel readout on \(g_t\). It stores no token-indexed
key/value table and performs no query-to-token-address comparison. Its
project-specific Keyless classification is conditional on the exact readout
implementation; a support-vector readout would still retain training examples
and must report that separate storage.

## Derivation and proved properties

The candidate follows from the requirements that (1) the state update depend
only on the previous state and current token, (2) chunk summaries compose
without losing order, and (3) the state similarity be positive semidefinite.
The group operation supplies a closed associative update. For any finite
histories \(w_1,\ldots,w_m\) and real coefficients \(c_1,\ldots,c_m\),

\[
\sum_{i,j=1}^{m}c_i c_j K(w_i,w_j)
=\left\|\sum_{i=1}^{m}c_i\psi(\Pi(w_i))\right\|_{\mathcal H}^{2}\geq 0.
\]

Thus \(K\) is positive semidefinite. This is the standard pullback of a
positive-semidefinite kernel through the sequence map \(\Pi\), not a new kernel
construction. Group-translation-invariant positive-definite kernels of the
form \(\phi(h^{-1}g)\) and their harmonic-analysis conditions are established
prior art (Fukumizu et al., NeurIPS 2008; see `PRIOR_ART.md`).

The recurrence is causal because \(g_t\) depends only on \(x_1,\ldots,x_t\).
It is order-sensitive for a non-Abelian group when the corresponding factors
do not commute. For \(S_3\), let \(a=(12)\) and \(b=(23)\); then
\(ab=(123)\ne(132)=ba\). Chunk summaries \(p\) and \(q\) compose as \(pq\), so
the composition is associative and can be evaluated by a balanced tree. These
properties are mathematically valid but are also the defining structure of
the established sequential group-composition task and its recurrent/parallel
solutions (Marchetti et al., ICML 2026). The full text makes the overlap more
specific than the abstract alone: its Eqs. 19–21 construct a quadratic Elman
RNN for which the decoded output at each step equals the encoding of the
corresponding prefix product. The constructed width is independent of sequence
length. This is functional overlap in the task and prefix computation, not an
identity between that paper's nonlinear hidden representation and K12's direct
group-element state.

## Equivalence and adversarial review

1. **State update:** \(g_t=g_{t-1}x_t\) directly computes the cumulative group
   product. Marchetti et al. define this sequence task and report recurrent
   composition in \(n\) steps and adjacent-pair composition in \(\log n\)
   layers. This is direct prior art for the proposed state mechanism,
   order-sensitive behavior, and associativity-based parallelization.
2. **Kernel:** \(K=k_G\circ(\Pi,\Pi)\) is a kernel pullback. The PSD proof above
   is exact, but kernel validity alone supplies no distinct state evolution,
   learning objective, or task capability. Fukumizu et al. establish group
   positive-definite/characteristic-kernel theory; recurrent sequence kernels
   and learned kernel readouts are also independently recorded in
   `PRIOR_ART.md`.
3. **Restricted task:** On the cumulative-product label task, the group state
   itself is the sufficient statistic and the candidate adds no demonstrated
   advantage over the known group-composition mechanisms. No matched-budget
   theorem or experiment distinguishes a kernel readout.
4. **Failure outside that task:** \(K\) factors through \(\Pi\). Therefore,
   if \(\Pi(w)=\Pi(v)\), every feature and deterministic readout defined only
   from this state is identical on \(w\) and \(v\). For example,
   \((a,b)\) and \((ab,e)\) have the same product but different final tokens
   when \(G=S_3\). A next-token task whose target is the final input token
   separates these histories, so this state cannot represent that target.
   The candidate consequently does not define a general causal sequence
   learner.
5. **Learning and differentiability:** The proposal defines neither a
   trainable map from general input vectors into \(G\), nor an objective or a
   differentiable group-constrained parameterization. If tokens are already
   exact group elements, the central transition is prescribed algebra rather
   than a learned mechanism. Adding a standard kernel regressor does not fix
   this missing distinction.

The literature comparison supports **Substantially Equivalent** for the
cumulative-group-product sequence computation and its prefix-product semantics.
The cited paper's constructed RNN has a different hidden-state parameterization;
the comparison is about the computed group composition, not equality of internal
state tensors or all model equations. The result is constructive and does not
prove that gradient-based training finds the solution. It does not prove
complete-model equivalence for every possible kernel readout. The combined K12 proposal is
**Rejected** because its only specified sequence operator is already the
known group-composition mechanism, while the kernel layer is a standard
pullback and no independent task-level contribution is established.

## Resource and complexity accounting

Let \(B\) be batch size, \(N\) sequence length, \(S\) the stored state size,
\(C_G\) the cost of one group multiplication in the chosen representation,
and \(C_k\) the cost of one kernel evaluation. A left-to-right pass that
emits a kernel readout at every position costs
\(O(BN(C_G+C_k))\) arithmetic under those operation-cost abstractions and
stores \(O(BS)\) recurrent inference state. A training implementation that
retains all recurrent states for ordinary reverse-mode autodiff may use
\(O(BNS)\) activation memory; recomputation/checkpointing changes that cost.
Associative chunk composition has \(O(BN C_G)\) work and \(O(\log N)\) tree
depth, but the work/depth tradeoff and group operation are representation
dependent.

For a direct finite-group state ID, the information-theoretic state needs
\(\lceil\log_2|G|\rceil\) bits, but this does not describe a differentiable
PyTorch tensor implementation. A one-hot state uses \(|G|\) entries; an
\(r\)-dimensional dense matrix representation uses \(r^2\) entries and a
generic dense multiplication costs \(O(r^3)\). Kernel support-set storage and
training costs depend on the unspecified learner. These are conditional
accounting statements, not measured performance claims.

## Disposition and next constraints

- Do not claim noncommutative accumulation, group-product recurrence, or
  associativity-based chunking as a KSKBL contribution.
- Do not treat a PSD pullback kernel as a new sequence kernel or learning rule.
- A state map must retain distinctions required by the declared target; state
  quotient collisions must be tested against explicit continuation targets.
- For non-discrete input sequences, specify a learnable, differentiable input
  map and a training objective before implementation.
- A future candidate needs a task-level property not already provided by the
  group-composition model, recurrent sequence kernels, or group-kernel theory.

No code or experiment was warranted after the originality gate failed. The
official ICML 2026 proceedings record, authors' arXiv v2 full HTML (including
Eqs. 19–26), and NeurIPS 2008 full paper were inspected. The ICML-linked PDF
itself was not opened; the available full-text source was the authors' arXiv
HTML. Reported experiments and software were not reproduced or run. This is a
scoped prior-art screen, not a global novelty certification; owner review
remains pending.
