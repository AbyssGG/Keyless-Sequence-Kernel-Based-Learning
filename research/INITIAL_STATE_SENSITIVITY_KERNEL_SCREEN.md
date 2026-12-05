# Initial-state sensitivity as a sequence kernel

## Status and scope

- **Screen date:** 2026-12-05.
- **Disposition:** Direction rejected before candidate registration; no K19.
- **Scope:** A sequence feature made from the Jacobian of a causal state
  transition with respect to its initial state. This is a mathematical screen,
  not a complete KSKBL model or an originality determination.
- **Implementation:** No code, tests, benchmarks, or learning experiments.

The question is whether the sensitivity of a recurrent state to its initial
condition can provide a compact, order-aware sequence representation and a
useful kernel for causal learning. The first objective is to establish what the
construction guarantees and what it fails to encode before proposing any
learner.

## Definition and positive-definiteness

Let \(u=(x_1,\ldots,x_N)\) be an ordered input sequence, let

\[
F_u = f_{x_N}\circ\cdots\circ f_{x_1}:\mathbb{R}^H\to\mathbb{R}^H,
\]

and choose a common reference state \(s_\star\). If \(F_u\) is differentiable
at \(s_\star\), define the initial-state sensitivity feature

\[
J_u = D F_u(s_\star)\in\mathbb{R}^{H\times H},
\qquad
K_J(u,v)=\langle J_u,J_v\rangle_F
=\operatorname{tr}(J_u^\top J_v).
\]

For any finite set \(u_1,\ldots,u_m\) and coefficients
\(a_1,\ldots,a_m\),

\[
\sum_{i,j=1}^m a_i a_j K_J(u_i,u_j)
=\left\|\sum_{i=1}^m a_iJ_{u_i}\right\|_F^2\geq 0.
\]

Therefore \(K_J\) is a positive-semidefinite kernel on the chosen sequence
domain wherever the feature is defined. This is the standard feature-map Gram
identity. It proves kernel validity only; it does not establish that the
feature identifies sequence content, that it drives causal inference, or that
the construction is novel.

## Exact linear time-invariant counterexample

Consider the additive linear recurrence

\[
s_t=As_{t-1}+Bx_t+c,
\]

where \(A,B,c\) are fixed and shared across time. For a sequence of length
\(N\),

\[
F_u(s_0)=A^Ns_0+
\sum_{i=1}^{N}A^{N-i}(Bx_i+c),
\qquad
J_u=D_{s_0}F_u=A^N.
\]

Thus \(J_u\) is independent of all token values. For sequences \(u,v\) of
lengths \(N,M\), respectively,

\[
K_J(u,v)=\operatorname{tr}((A^N)^\top A^M).
\]

For any two sequences of the same length, this kernel returns the same value
\(\|A^N\|_F^2\). It cannot distinguish their content or order. The full
input Jacobian also fails to encode the realized values in this LTI class:

\[
D_{(x_1,\ldots,x_N)}F_u
=[A^{N-1}B\; A^{N-2}B\;\cdots\;B],
\]

which depends on the length and system parameters, but not on the input
values. These conclusions apply only to additive LTI recurrences; they are
not an impossibility result for nonlinear or input-dependent transitions.

## Nonlinear case and computational boundary

For a nonlinear transition, the chain rule gives

\[
J_u=A_NA_{N-1}\cdots A_1,
\qquad
A_t=D_s f_{x_t}(s_{t-1}),
\]

so the feature can depend on the observed sequence through the intermediate
states. This does not by itself show that it preserves predictive information.
Distinct histories may have the same sensitivity, and a zero or rank-deficient
product can discard directions. Establishing useful discrimination would
require a specified transition class, task distribution, and a lower-bound or
separation result for the resulting feature.

An exact dense \(H\times H\) sensitivity matrix requires \(H^2\) feature
coordinates. Propagating the full matrix through a dense local Jacobian uses
matrix-matrix products and can cost \(O(NH^3)\) in the direct implementation;
kernel evaluation between two such features costs \(O(H^2)\). These are
straightforward dense-operation counts, not optimized lower bounds. The
feature update is not established as a cheaper replacement for the base
recurrence, and no learning rule, state readout, bounded-memory estimator, or
parallel algorithm has been specified here.

## Prior-art comparison

Tino (2020) explicitly treats recurrent state representations as temporal
feature spaces and their readouts as kernel machines. Its analyzed feature is
the recurrent state, not the initial-state Jacobian defined above. It is direct
prior art for state-induced temporal kernels, but not equation-level
equivalence to this sensitivity feature.

Alemohammad et al. (ICLR 2021) define the recurrent neural tangent kernel as
an inner product of parameter gradients of recurrent network outputs on
sequence inputs. That kernel compares sequences, including different lengths,
and describes training dynamics in an infinite-width regime. Its Jacobian is
with respect to model parameters, whereas \(J_u\) differentiates the terminal
state with respect to a chosen initial state. The two features are not
identified here. The RNTK is adjacent prior art for Jacobian-Gram sequence
kernels, not a proof of exact equivalence.

Graves (2012, Section 3.2.5) defines a “sequential Jacobian” of recurrent
outputs with respect to inputs at specified sequence times and uses it to
inspect how a recurrent neural network (RNN) uses context. The text also
cautions that sensitivity does not directly measure contextual importance.
This is prior art for sequence-indexed derivatives as RNN diagnostics, not a
pairwise sequence kernel or a causal state update.

The project's working definition already requires an operative sequence
kernel or constrained feature map to determine or materially alter causal
state formation, transition, or prediction readout. A PSD Gram kernel added
after an arbitrary recurrence does not pass that gate. The sensitivity
feature as defined above has no learner or inference-time operator attached,
so it fails the gate before originality adjudication. See
`FOUNDATIONS.md`, `KERNEL_OPERATIONALITY_GATE.md`, P147, and P179.

## Conclusion and next constraint

The PSD claim is proved by an elementary feature-map identity. The LTI
content-blindness result is proved under the stated additive, time-invariant
assumptions. No claim is made that all nonlinear sensitivity kernels are
uninformative or equivalent to RNTK. The screened direction is rejected
because its proposed feature has an exact content-blind subfamily and, outside
that subfamily, lacks a derived learning operator or a demonstrated benefit
under the project's compute and memory constraints. This is not a rejection of
every possible Jacobian-derived sequence mechanism, and it is not a global
novelty finding.

No source code, data, figures, or reported experimental results were copied
or reproduced. Human review remains pending.

## References

- Peter Tino. “Dynamical Systems as Temporal Feature Spaces.” *Journal of
  Machine Learning Research*, 21(44):1–42, 2020.
  <https://jmlr.org/papers/v21/19-589.html>.
- Sina Alemohammad, Zichao Wang, Randall Balestriero, and Richard G.
  Baraniuk. “The Recurrent Neural Tangent Kernel.” ICLR 2021.
  <https://openreview.net/forum?id=3T9iFICe0Y9>.
- Alex Graves. *Supervised Sequence Labelling with Recurrent Neural
  Networks*. Studies in Computational Intelligence, vol. 385. Springer,
  2012, Section 3.2.5.
  <https://doi.org/10.1007/978-3-642-24797-2>.
  Author-hosted full text: <https://www.cs.toronto.edu/~graves/preprint.pdf>.
