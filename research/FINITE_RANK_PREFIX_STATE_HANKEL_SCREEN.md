# Finite-rank prefix states and Hankel rank

## Status

- **Date:** 2026-12-05.
- **Scope:** Exact scalar functions of finite-alphabet prefixes with affine,
  symbol-indexed state updates and linear readouts.
- **Disposition:** Classical realization boundary; no KSKBL candidate.
- **Originality:** No novelty claim. Human review remains pending.
- **Evidence limit:** The theorem is established prior art. It does not imply
  equivalence for nonlinear state transitions, nonlinear readouts, continuous
  alphabets, approximate finite-horizon models, or a specified kernel-learning
  objective.

## Question

Does the finite-rank prefix-feature closure condition recorded in
KERNEL_FEATURE_CLOSURE_CONSTRAINT.md describe a new sequence computation, or
does it reduce to a classical finite-state realization?

## Definitions

Let \(\Sigma\) be a finite alphabet and \(\Sigma^*\) its finite strings,
including the empty string \(\epsilon\). For a scalar function
\(f:\Sigma^*\to\mathbb{R}\), define its Hankel matrix by
\[
H_f(p,s)=f(ps),\qquad p,s\in\Sigma^*.
\]
The rank of this infinite matrix is the supremum of the ranks of its finite
submatrices.

Consider a row state \(z(p)\in\mathbb{R}^H\) with affine append updates and a
linear readout:
\[
z(pa)=z(p)A_a+b_a,\qquad f(p)=z(p)c+d,
\]
where \(A_a\), \(b_a\), \(c\), and \(d\) are fixed for each symbol \(a\).
Define \(\bar z(p)=[z(p),1]\),
\[
M_a =
\begin{bmatrix}
A_a & 0\\
b_a & 1
\end{bmatrix},
\qquad
w =
\begin{bmatrix}
c\\
d
\end{bmatrix}.
\]
Then \(\bar z(pa)=\bar z(p)M_a\) and \(f(p)=\bar z(p)w\). For
\(s=a_1\cdots a_m\), let \(M_s=M_{a_1}\cdots M_{a_m}\), with
\(M_\epsilon=I\). The Hankel matrix factors as
\[
H_f(p,s)=\bar z(p)M_s w.
\]
Therefore \(\operatorname{rank}(H_f)\leq H+1\). If the update and output
are linear without affine offsets, the bound is \(H\).

## Classical equivalence and implication

Carlyle and Paz (1971) and Fliess (1974) establish the finite-rank
characterization: a real-valued function on finite strings has a finite
weighted-automaton (WFA) realization if and only if its Hankel matrix has
finite rank. Its rank equals the smallest WFA state dimension. An affine
state can be homogenized as above, so it is a WFA realization with at most
one extra coordinate. Conversely, a WFA is an exact causal fixed-state
computation with a symbol-specific linear transition and a linear output.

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

The following properties alone are not candidate contributions:

- finite-dimensional affine append closure on a finite alphabet;
- exact fixed-state streaming of a scalar prefix function;
- the minimal dimension being the Hankel rank;
- a state-induced Gram kernel defined after constructing the state;
- a basis change or equivalent transition-matrix factorization.

This classification is a mechanism-family boundary, not a complete-model
equivalence claim against an unspecified KSKBL architecture. Nonlinear
updates, nonlinear readouts, continuous input spaces, approximate realization,
and task-specific training objectives require separate comparisons. A
finite-rank closure proof must not be generalized beyond its stated domain.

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

The sources above support the stated classical realization boundary. Their
reported experiments were not reproduced. This is a targeted mathematical
screen, not a complete literature or patent search.
