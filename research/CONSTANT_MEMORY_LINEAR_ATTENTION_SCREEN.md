# Constant-memory linear attention screen

## Scope and source

This screen examines Zeyuan Liu, Haoxiang Du, and Jonas Eriksson,
“Achieving Constant Memory Complexity in Long Context Transformers Through
Linear Attention,” *Academic Journal of Applied Sciences* 1(3), 2026,
published 2026-05-19, [doi:10.54097/drkv6s13](https://doi.org/10.54097/drkv6s13).
The publisher page and full text were inspected on 2026-12-05. This is a
targeted equation-level screen. The reported experiments were not reproduced.

## Recurrent equations and exact query-key expansion

The paper describes the feature map as
\[
\phi(x)=\operatorname{LayerNorm}(\operatorname{softplus}(W_\phi x))
\]
and gives a decayed recurrent state of the form
\[
S_t=\gamma S_{t-1}+\phi(k_t)\otimes v_t,\qquad
z_t=\gamma z_{t-1}+\phi(k_t),
\]
with readout
\[
y_t=\frac{\phi(q_t)^\top S_t}
{\max(\phi(q_t)^\top z_t,\epsilon)}.
\]
For zero initial state, direct unrolling gives
\[
S_t=\sum_{j=1}^t\gamma^{t-j}\phi(k_j)v_j^\top,\qquad
z_t=\sum_{j=1}^t\gamma^{t-j}\phi(k_j).
\]
Therefore the numerator equals
\[
\phi(q_t)^\top S_t
=\sum_{j=1}^t\gamma^{t-j}
\underbrace{\langle\phi(q_t),\phi(k_j)\rangle}_{\kappa(q_t,k_j)}v_j.
\]
The recurrence has fixed storage with respect to sequence length, but its
read is exactly a query-to-historical-key kernel-weighted value retrieval.
The paper itself describes the state read as “soft content-addressed
retrieval.” Katharopoulos et al. had already derived the causal recurrent
feature statistics and query-state read in their [ICML 2020 paper](https://proceedings.mlr.press/v119/katharopoulos20a.html).
The displayed decayed form is a weighted extension of that state identity.
It is established linear-attention algebra and falls outside the
repository's strict function-level Keyless criterion. The source also uses
query, key, and value projections in its Transformer formulation. This is
not complete-model equivalence to an admitted KSKBL core; no such core exists.

The feature inner product is positive semidefinite by construction. That fact
does not imply that every pairwise score is nonnegative, and PSD alone does
not guarantee a positive normalization denominator.

## LayerNorm positivity counterexample

The paper says that softplus makes the feature coordinates strictly positive
and thereby guarantees a positive normalization denominator, while defining
the feature map with LayerNorm after softplus. Under the standard centered
LayerNorm without an affine shift, that implication is false.

Set \(W_\phi=I_2\) and choose inputs \(x=(0,1)\) and \(x'=(1,0)\).
Softplus maps the first input to
\((\log 2,\operatorname{softplus}(1))\), whose coordinates are unequal.
After centering and variance normalization, LayerNorm produces \((-a,a)\),
where
\[
a=\frac{\operatorname{softplus}(1)-\log 2}
{2\sqrt{(\operatorname{softplus}(1)-\log 2)^2/4+\epsilon}}>0.
\]
The reversed input produces \((a,-a)\). Their feature inner product is
\[
(-a,a)\cdot(a,-a)=-2a^2<0.
\]
Thus the final feature coordinates need not be positive, even though the
pre-softplus inputs in this counterexample are nonnegative. A trainable affine
LayerNorm scale and offset do not restore a general positivity guarantee.
The feature inner product can remain PSD while taking negative off-diagonal
values; these are separate properties.

The paper clamps the scalar normalizer with a maximum against epsilon. This
prevents a nonpositive scalar from being used as the denominator, but when
the unclamped value is nonpositive it no longer equals the stated sum of
nonnegative attention weights. The resulting ratio is not generally a
normalized convex combination. No claim is made here about the authors'
unseen implementation; the counterexample concerns the equations as
published and the standard centered LayerNorm definition.

## Numerical sanity check

A small NumPy 2.5.2 calculation on Python 3.14 evaluated the two inputs in
float64 with centered LayerNorm epsilon `1e-5` and no affine shift. It gave
feature rows approximately `[-0.999948, 0.999948]` and
`[0.999948, -0.999948]`, cross-score `-1.999792`, and Gram eigenvalues
`[0, 3.999584]`. This checks the arithmetic example only; it is not a model
experiment or a reproduction of the source's results.

## KSKBL comparison and disposition

- **Prior art:** fixed-size recurrent sufficient statistics for feature-map
  linear attention, causal parallel/recurrent equivalence, decayed key-value
  accumulation, and query-state reads.
- **Keyless result:** the fixed-size storage is real, but the read expands to
  token-indexed query-key retrieval. It therefore does not pass this
  project's strict Keyless criterion.
- **Kernel result:** the feature inner product is a valid PSD kernel. Its
  pointwise nonnegativity and the positivity of the normalizer are separate
  conditions; the displayed LayerNorm construction does not guarantee them.
- **Originality result:** no KSKBL candidate was opened. The mechanism is in
  the established linear-attention family already screened for K10 and in
  the design-space audit. No global novelty conclusion is made.
- **Evidence limits:** the article's performance numbers were not reproduced
  or used as KSKBL evidence. This screen does not validate its training or
  benchmark claims.

## Review status

This record adds a source-specific algebraic and normalization check to the
existing linear-attention boundary. The two-coordinate arithmetic was
checked with NumPy; no KSKBL code, test suite, dataset, or learning or
performance experiment was added. Phase 3 remains open; Phases 4–6 remain
incomplete. Human review is pending.
