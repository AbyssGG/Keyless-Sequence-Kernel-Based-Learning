# Finite-rank prefix states and Hankel rank

## Status

- **Date:** 2026-12-05.
- **Scope:** Exact scalar functions of histories over an arbitrary token set,
  with token-indexed affine state updates and linear readouts.
- **Disposition:** Classical realization boundary; no KSKBL candidate.
- **Originality:** No novelty claim. Human review remains pending.
- **Evidence limit:** The finite-alphabet theorem is established prior art.
  The arbitrary-token extension below is derived directly from the Hankel
  row space. It does not imply equivalence for nonlinear state transitions,
  nonlinear readouts, approximate finite-horizon models, or a specified
  kernel-learning objective.

## Question

Does the finite-rank prefix-feature closure condition recorded in
KERNEL_FEATURE_CLOSURE_CONSTRAINT.md describe a new sequence computation, or
does it reduce to a classical finite-state realization?

## Definitions

Let \(\mathcal{X}\) be any token set and \(\mathcal{X}^*\) its finite strings,
including the empty string \(\epsilon\). For a scalar function
\(f:\mathcal{X}^*\to\mathbb{R}\), define its Hankel matrix by
\[
H_f(p,s)=f(ps),\qquad p,s\in\mathcal{X}^*.
\]
The rank of this infinite matrix is the supremum of the ranks of its finite
submatrices.

Consider a row state \(z(p)\in\mathbb{R}^H\) with affine append updates and a
linear readout:
\[
z(px)=z(p)A_x+b_x,\qquad f(p)=z(p)c+d,
\]
where \(A_x\) and \(b_x\) are assigned to each token \(x\in\mathcal{X}\),
and \(c\) and \(d\) are fixed readout parameters.
Define \(\bar z(p)=[z(p),1]\),
\[
M_x =
\begin{bmatrix}
A_x & 0\\
b_x & 1
\end{bmatrix},
\qquad
w =
\begin{bmatrix}
c\\
d
\end{bmatrix}.
\]
Then \(\bar z(px)=\bar z(p)M_x\) and \(f(p)=\bar z(p)w\). For
\(s=x_1\cdots x_m\), let \(M_s=M_{x_1}\cdots M_{x_m}\), with
\(M_\epsilon=I\). The Hankel matrix factors as
\[
H_f(p,s)=\bar z(p)M_s w.
\]
Therefore \(\operatorname{rank}(H_f)\leq H+1\). If the update and output
are linear without affine offsets, the bound is \(H\).

## Arbitrary-token realization proof

For each prefix \(p\in\mathcal{X}^*\), define the residual function
\(g_p(s)=f(ps)\). Let \(\mathcal{R}\) be the linear span of all \(g_p\).
Its dimension is the algebraic rank of \(H_f\). For each token \(x\), define
\[
(T_x g)(s)=g(xs),\qquad g\in\mathcal{R}.
\]
This maps \(\mathcal{R}\) into itself because \(T_x g_p=g_{px}\). It is
well-defined on linear combinations: if \(\sum_i a_i g_{p_i}=0\) as a
function, then for every \(s\),
\(\sum_i a_i g_{p_i}(xs)=0\). Choose a basis of \(\mathcal{R}\). Each
\(T_x\) then has a finite matrix \(A_x\), the empty-prefix residual supplies
an initial row, and evaluation at \(\epsilon\) supplies a fixed output
column. Their product realizes \(f\) exactly. Thus any finite-rank Hankel
function on an arbitrary token set has a finite-dimensional linear
representation with one transition operator per token; conversely every
such representation bounds the Hankel rank by its state dimension.

This algebraic argument does not require a finite or countable token set.
It does not ensure that \(x\mapsto A_x\) is continuous, measurable, or
efficiently parameterized. Those are additional model-class constraints.

## Classical equivalence and implication

Carlyle and Paz (1971) and Fliess (1974) establish the finite-rank
characterization for finite alphabets: the Hankel rank of a string function
equals the smallest WFA state dimension. The residual-function proof above
extends the same algebraic realization argument to arbitrary token sets.
An affine state can be homogenized as above, so it is a finite-dimensional
linear realization with at most one extra coordinate. Conversely, such a
realization is an exact causal fixed-state computation.

This links the finite-rank prefix-feature closure criterion to established
linear realization theory. The closure criterion answers whether each symbol
append operation is well-defined on the reachable feature span. The Hankel
rank theorem characterizes the minimal dimension needed to realize a scalar
prefix function. Neither result supplies a learning objective or makes the
computation kernel-based by itself.

If the WFA state is used as a feature map, its state inner product defines a
finite-rank positive-semidefinite kernel. That fact alone is post-hoc: the
realization theorem does not require a Mercer kernel, kernel evaluations, or
kernel-dependent training. A KSKBL candidate would still have to show how a
specified positive-definite kernel materially determines its causal update
or readout and how it participates in learning.

## Novelty boundary

Petreczky, Tóth, and Mercère (2017) give related control-theoretic prior art
for LPV state-space models whose matrices depend affinely and statically on
continuous scheduling variables. Their Hankel-rank condition characterizes
minimal realization under the paper's impulse-response and model assumptions.
This is not a general neural sequence learner or a kernel-learning method,
but it rules out claiming affine input-conditioned state matrices or
Hankel-rank minimality alone as a new mathematical mechanism.

The following properties alone are not candidate contributions:

- finite-dimensional affine append closure over an arbitrary token set when
  each token selects a fixed transition and the scalar output is linear;
- exact fixed-state streaming of a scalar prefix function;
- the minimal dimension being the Hankel rank;
- a state-induced Gram kernel defined after constructing the state;
- a basis change or equivalent transition-matrix factorization.

This classification is a mechanism-family boundary, not a complete-model
equivalence claim against an unspecified KSKBL architecture. Nonlinear
updates, nonlinear readouts, approximate realization, additional regularity
or parameterization constraints on token-conditioned matrices, and
task-specific training objectives require separate comparisons.

## Sources

- J. W. Carlyle and A. Paz. 1971. “Realizations by Stochastic Finite
  Automata.” *Journal of Computer and System Sciences* 5(1), 26–40.
  [DOI: 10.1016/S0022-0000(71)80005-3](https://doi.org/10.1016/S0022-0000(71)80005-3).
  The publisher record and abstract were inspected; the full-text equation
  details were not available in the browser review.
- Michel Fliess. 1974. “Sur divers produits de séries formelles.”
  *Bulletin de la Société Mathématique de France* 102, 181–191.
  [DOI: 10.24033/bsmf.1777](https://doi.org/10.24033/bsmf.1777).
  Bibliographic metadata and the archived article record were inspected.
- Clara Lacroce, Borja Balle, Prakash Panangaden, and Guillaume Rabusseau.
  2024. “Optimal Approximate Minimization of One-Letter Weighted Finite
  Automata.” *Mathematical Structures in Computer Science* 34(8), 807–833.
  The full paper states the Carlyle–Paz/Fliess finite-rank theorem and
  minimum-state consequence.
  [DOI: 10.1017/S0960129524000276](https://doi.org/10.1017/S0960129524000276).
- Mihály Petreczky, Roland Tóth, and Guillaume Mercère. 2017. “Realization
  Theory for LPV State-Space Representations with Affine Dependence.”
  *IEEE Transactions on Automatic Control* 62(9), 4667–4674.
  [DOI: 10.1109/TAC.2016.2629989](https://doi.org/10.1109/TAC.2016.2629989).
  The author manuscript was inspected for its affine scheduling model,
  impulse-response requirement, Hankel-rank realization condition, and
  minimal state result.

The sources above support the stated classical realization boundary. Their
reported experiments were not reproduced. This is a targeted mathematical
screen, not a complete literature or patent search.
