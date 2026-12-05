# Finite-rank prefix-kernel closure constraint

## Status

- **Date:** 2026-12-05.
- **Phase:** 2 mathematical design constraint.
- **Candidate:** None. No K14 was opened.
- **Disposition:** The condition below is an elementary finite-dimensional
  realization criterion. It is not claimed as a new theorem or algorithm.
- **Scope:** Finite-rank positive-definite kernels represented by finite
  feature vectors, with an exact affine update on appending a symbol.
- **Human review:** Pending.

This note asks when a prefix feature that induces a genuine positive-
definite kernel can itself be carried as an exact, fixed-width, keyless
streaming state. It does not establish that such a state is sufficient for a
prediction task or that its learning rule is new.

## Problem and assumptions

Let \(\Sigma\) be a finite alphabet, let \(\mathcal{P}=\Sigma^*\) include
the empty prefix \(\epsilon\), and write \(pa\) for the prefix formed by
appending \(a\in\Sigma\) to \(p\in\mathcal{P}\). Let
\(\phi:\mathcal{P}\to\mathbb{R}^d\) be a finite-dimensional feature map and
define

\[
k(p,q)=\langle\phi(p),\phi(q)\rangle.
\]

For any finite prefixes \(p_1,\ldots,p_m\), the Gram matrix is
\(K=\Phi^\top\Phi\), where the columns of \(\Phi\) are
\(\phi(p_i)\). Thus \(c^\top Kc=\|\Phi c\|_2^2\geq 0\), so \(k\) is
positive definite and has rank at most \(d\). The finite feature
representation is an assumption; the result does not imply that an
infinite-rank RKHS kernel has an exact finite-state realization.

The question is whether there are symbol-specific matrices and offsets
\(A_a\) and \(b_a\) such that

\[
\phi(pa)=A_a\phi(p)+b_a
\quad\text{for every }p\in\mathcal{P},\ a\in\Sigma.
\]

This update reads only the current feature and appended symbol. It does not
retrieve token-indexed past contents. The state has fixed width \(d\); the
condition says nothing about whether the feature preserves useful history.

## Exact affine-closure criterion

Lift each feature with a constant coordinate:

\[
z(p)=\begin{bmatrix}\phi(p)\\1\end{bmatrix}\in\mathbb{R}^{d+1},
\qquad V=\operatorname{span}\{z(p):p\in\mathcal{P}\}.
\]

For a fixed symbol \(a\), an exact affine append update exists on the
reachable feature set if and only if every finite linear dependency among
the lifted current features remains a dependency after appending \(a\):

\[
\sum_{i=1}^m\alpha_i z(p_i)=0
\quad\Longrightarrow\quad
\sum_{i=1}^m\alpha_i z(p_i a)=0
\quad\text{for all finite }(p_i,\alpha_i).
\tag{1}
\]

The condition must hold for every \(a\in\Sigma\).

### Proof

If an affine update exists, set

\[
T_a=\begin{bmatrix}A_a&b_a\\0&1\end{bmatrix}.
\]

Then \(z(pa)=T_a z(p)\). Multiplying any zero linear combination of
current lifted features by \(T_a\) gives the zero combination of the
appended lifted features, proving (1).

Conversely, assume (1). On generators of \(V\), prescribe
\(T_a z(p)=z(pa)\), and extend linearly. If a vector in \(V\) has two
representations as finite linear combinations of generators, their
difference is a dependency. Condition (1) makes the two proposed images
equal, so \(T_a:V\to V\) is well-defined. Extend this linear map to
\(\mathbb{R}^{d+1}\) by choosing any basis completion. Its first \(d\)
coordinates, evaluated on \((\phi(p),1)\), give matrices \(A_a\) and
offsets \(b_a\) with \(\phi(pa)=A_a\phi(p)+b_a\). The last coordinate
is one on every reachable \(z(pa)\); the arbitrary extension outside \(V\)
has no effect on reachable states. This proves sufficiency.

This proof is a well-definedness argument for a linear map on a quotient
space. It is not a new realization theorem. If the feature representation
contains redundant coordinates, the test applies to its reachable span;
minimal feature coordinates can be used without changing the represented
kernel.

## Set-valued nonlinear boundary

For a prescribed feature map, some deterministic nonlinear map
\(F_a\) on its image satisfying \(F_a(\phi(p))=\phi(pa)\) exists exactly
when

\[
\phi(p)=\phi(q)\Longrightarrow\phi(pa)=\phi(qa).
\]

This collision condition only makes the map well-defined on the image. It
does not imply a continuous, smooth, stable, efficiently computable, or
learnable extension to an ambient state space. The affine criterion above
is stronger and fully specified; neither condition covers arbitrary
nonlinear latent state encoders that need not equal the kernel feature.

## Counterexample: valid finite-state kernel with no order information

Take \(\Sigma=\{A,B\}\) and let

\[
\phi(p)=\bigl(n_A(p),n_B(p)\bigr),\qquad
k(p,q)=n_A(p)n_A(q)+n_B(p)n_B(q),
\]

where \(n_A,n_B\) count symbols in a prefix. This is a positive-definite
kernel of rank at most two. The exact append rules are
\(\phi(pA)=\phi(p)+(1,0)\) and
\(\phi(pB)=\phi(p)+(0,1)\). The state is fixed-width, streamable, and
keyless by the project definition, but it is invariant to permutations:
\(\phi(AB)=\phi(BA)=(1,1)\).

Consider a deterministic next-symbol task whose required outputs at these
two histories are \(A\) after \(AB\) and \(B\) after \(BA\). Any readout
that depends only on \(\phi(p)\) receives the same state for both histories
and must produce the same output. Therefore it cannot solve this task.
This counterexample proves that PSD, finite rank, exact affine closure, and
keyless streaming do not imply order-sensitive prediction or a useful
learning mechanism. It is a design constraint, not a candidate.

## Relation to established mechanisms

On a finite alphabet, the lifted transitions \(T_a\), initial vector
\(z(\epsilon)\), and coordinate readouts form a finite-dimensional linear
representation of each feature coordinate over strings. More explicitly, if
\(p=a_1\cdots a_n\) and \(z_0=z(\epsilon)\), then
\(z(p)=T_{a_n}\cdots T_{a_1}z_0\), so coordinate \(j\) is
\(z_0^\top T_{a_1}^\top\cdots T_{a_n}^\top e_j\). This is precisely a
finite-dimensional weighted-automaton linear representation. The relation
is a direct structural overlap: weighted automata are already represented
by linear transitions, and Hankel rank characterizes the dimension in
standard spectral-learning treatments. Arrivault et al. describe weighted
automata as linear representations and explain Hankel rank factorization and
transition construction in Sp2Learn
([PMLR paper](https://proceedings.mlr.press/v57/arrivault16.html); see also
the [PDF](https://proceedings.mlr.press/v57/arrivault16.pdf)). K5 already
records why a finite-rank Hankel realization is not a new KSKBL mechanism.

The present condition is not asserted to be exactly equivalent to K5's
probability-Hankel construction: here the object is a prescribed finite-rank
PSD prefix feature map, and the question is whether each append operator
preserves its feature dependencies. The weighted-automata sequence-kernel
papers by Bellaouar et al. provide additional prior art for automata-based
sequence-kernel evaluation, but their full equations remain unavailable in
this audit; see `WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md`.

Ralaivola and d'Alché-Buc's Kernel Dynamical Modeling separately provides a
direct predecessor for affine dynamics in an RKHS observation feature space,
with finite-sample subspace coordinates and a learned preimage readout. Its
state is a feature of the current vector or fixed-delay embedding, rather
than the finite-rank feature map of every growing prefix considered here.
This is material family-level overlap, not exact equivalence to the closure
criterion; see `KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md`.

There is also a structural analogy to the nullspace-invariance condition in
the discrete-history-operator audit: discarded directions must remain
irrelevant after transport. The domains and operators differ. DHO studies
prescribed linear history analyses under history transport; this note studies
append actions on a finite feature representation of prefixes. No exact
equivalence between those results is claimed; see
`DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md`.

## What this establishes and what it does not

Established by the argument:

- An exact affine append realization exists precisely when condition (1)
  holds for every input symbol.
- Such a finite feature map induces a PSD prefix kernel by the Gram identity.
- The mechanism uses no token-addressed retrieval under the project's
  operational Keyless definition.
- These properties alone do not ensure order sensitivity or task sufficiency.

Not established:

- A new KSKBL algorithm, learning objective, or original sequence kernel.
- A finite realization for an arbitrary infinite-rank kernel.
- A predictive sufficiency, approximation, generalization, or stability bound.
- Efficient training parallelism or an empirical speed/memory advantage.
- A distinction from the broad weighted-automata, linear-representation, and
  recurrent-kernel families.

For dense \((d+1)\times(d+1)\) symbol transitions, direct per-token update
cost is \(O(d^2)\), state storage is \(O(d)\), and transition parameters
are \(O(|\Sigma|d^2)\). These are standard realization costs, not a
performance result. Structured transitions may change costs but require a
separate derivation and prior-art review.

## Research disposition

The closure criterion is retained as a Phase 2 admission check for future
finite-feature kernel proposals. It does not satisfy the project's
kernel-mechanism, learning, task-value, or originality gates by itself.
No K14 was opened. K0–K13 remain rejected as KSKBL cores; Phase 1–3 remain
open/in progress, and Phases 4–6 remain incomplete. No implementation, test,
training run, or performance experiment was produced from this constraint.

## Sources reviewed

- Denis Arrivault, Dominique Benielli, François Denis, and Rémi Eyraud.
  2017 (PMLR record; the PDF copyright line states 2016). [Sp2Learn: A
  Toolbox for the Spectral Learning of Weighted
  Automata](https://proceedings.mlr.press/v57/arrivault16.html). PMLR 57,
  105–119. The article's linear-representation and Hankel-rank discussion
  was inspected through the official publisher PDF.
- Slimane Bellaouar, Hadda Cherroun, Attia Nehar, and Djelloul Ziadi. 2017.
  [Weighted Automata Sequence
  Kernel](https://doi.org/10.1145/3055635.3056637). ICMLC 2017, 48–55.
  Publisher record and abstract only; full equations were unavailable.
- Slimane Bellaouar, Hadda Cherroun, Attia Nehar, and Djelloul Ziadi. 2021.
  [Weighted automata sequence kernel: Unification and
  generalization](https://doi.org/10.1016/j.knosys.2020.106654).
  *Knowledge-Based Systems* 212, article 106654. Publisher record and
  abstract only; full equations were unavailable.
- Bin Zhou, Rong Gao, and Zhao-Yan Li. 2026. [Discrete History Operators:
  Exact State-Space Realization for Sequence
  Memory](https://arxiv.org/abs/2611.07396). Compared for the scoped
  nullspace-invariance analogy; no equivalence is claimed.

This was a targeted mathematical and literature screen, not an exhaustive
literature or patent search. Human review remains necessary.
