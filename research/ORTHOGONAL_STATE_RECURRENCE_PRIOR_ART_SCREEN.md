# Orthogonal State Recurrence prior-art screen

## Scope and source

This screen examines Karami, Pascanu, and Mirrokni, *Lattice: Learning to
Efficiently Compress the Memory*, arXiv:2504.05646, version 2 (submitted
2025-04-08; revised 2025-12-30). The arXiv HTML full text was inspected on
2026-12-05. The source is a preprint; this record does not assert a peer-reviewed
publication venue. See the [versioned paper](https://arxiv.org/html/2504.05646v2)
and [arXiv record](https://arxiv.org/abs/2504.05646).

## Mechanism reconstructed from the paper

Let $S=[s_1,\ldots,s_m]\in\mathbb{R}^{d\times m}$ be a fixed-slot state,
and let each state column be normalized by
\(\phi(s_i)=s_i/\|s_i\|\). The paper forms a latent code
\(k_t=W_k x_t\), a target/value representation $v_t$, and a reconstruction
\(\hat v_t=\Phi(S_{t-1})k_t\), where
\(\Phi(S)=[\phi(s_1),\ldots,\phi(s_m)]\). For squared reconstruction loss,
\(e_t=\Phi(S_{t-1})k_t-v_t\), and
\[
J_\phi(s_i)=\frac{1}{\|s_i\|}
\left(I-\frac{s_i s_i^\top}{\|s_i\|^2}\right).
\]
The update is a one-step online gradient update. Its per-column gradient is
\[
\nabla_{s_i}\mathcal{L}_t
 = \frac{2k_{t,i}}{\|s_i\|}
   \left(I-\frac{s_i s_i^\top}{\|s_i\|^2}\right)e_t.
\]
The paper's main-text gradient display omits the conventional factor 2 for a
squared Euclidean loss; its appendix includes that factor. The difference is
absorbed into the scalar step size and does not change the update direction.
The paper calls the unified form Orthogonal State Recurrence (OSR), and also
normalizes updated columns in a variant. Its sequence read uses a query or
retrieval vector, for example $y_t=S_tq_t$; the paper's overall motivation
and state are explicitly compression of key-value cache information. In the
linear decoder case, its appendix relates the update to the Delta rule.

These equations follow from differentiating the normalized-column decoder;
they are not a KSKBL derivation. The orthogonal projector is a standard
Euclidean tangent-space projector and the update is online gradient descent
for the stated reconstruction objective.

## Mathematical distinction and limits

For each column, write
$P_i=I-s_i s_i^\top/\|s_i\|^2$. Then $P_i^\top=P_i$,
$P_i^2=P_i$, and $s_i^\top P_i h=0$. This establishes orthogonality of
the instantaneous update direction to that same column. It does not establish
orthogonality to the span of all slots: for $j\ne i$,
\[
s_j^\top P_i h
=s_j^\top h-
  \frac{s_j^\top s_i}{\|s_i\|^2}s_i^\top h,
\]
which is generally nonzero. Nor is the updated slot generally orthogonal to
its previous value after the retraction. Thus claims about non-redundancy must
be scoped to the individual slot's tangent direction; the displayed projector
alone does not prove globally interference-free memory.

The full mechanism is not a clear KSKBL fit under the repository definition:
it creates a projected latent key $k_t$, uses a query/retrieval vector to
read the memory, and is presented as compressing key-value memory. The paper
does not define a positive-definite kernel over sequence histories as a
load-bearing inference operator. Therefore this is not complete-model
equivalence to KSKBL. It is direct prior art against any future claim that
per-slot orthogonal residual updates, state-conditioned fixed-slot compression,
or an online reconstruction-gradient memory update are themselves new.

## Consequences for KSKBL research

- Do not reuse OSR's projected residual update as a KSKBL core or describe it
  as independently derived novelty.
- Do not claim that per-slot tangent orthogonality alone eliminates
  cross-slot interference or ensures globally nonredundant storage.
- A future mechanism must define its sequence kernel on a precise domain and
  show how that kernel changes inference, while meeting the repository's
  strict Keyless condition without query-to-token-address retrieval.
- Compare any learned fixed-slot memory against OSR's objective, state,
  update, query path, and chunkwise approximation. A difference in notation,
  normalization, or token projection is not sufficient.

## Review disposition

This is a targeted prior-art screen, not a new candidate and not a global
novelty search. It adds a concrete mechanism-family exclusion for orthogonal
state updates while preserving the distinction between adjacent prior art and
full-model equivalence. No KSKBL candidate was opened, no implementation or
experiment was created, and no originality certification is made. Human
review remains pending.
