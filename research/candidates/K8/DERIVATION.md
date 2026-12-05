# K8: Basis-transported kernel mean state

## Status and provenance

- Research date: 2026-12-05.
- Status: Rejected as a KSKBL core before implementation.
- Similarity classification: The statistic is the standard recursive empirical kernel mean. The proposed finite state adds projection into a supplied changing subspace and ordinary coordinate transport. Online adaptive RKHS subspace tracking is direct prior art in KAPS. The empirical mean is permutation invariant; the moment-based instantiation collides on order reversal, and K8 specifies no path-dependent basis update.
- Human review: Pending.
- Core PyTorch implementation and K8 test suite: None.
- Isolated diagnostic: `research/candidates/K8/projection_error_witness.py`
  ran with NumPy; it verifies finite-dimensional identities only.
- Research record: Added after the KAPS prior-art screen. The archival commit is recorded in `research/PROVENANCE.md`.

This is a rejected hypothesis, not an approved algorithm or an originality claim.

## Problem and hypothesis

An online kernel learner may change its finite-dimensional RKHS basis as observations arrive. Coordinates stored in an old basis do not retain their interpretation when the basis changes. The property considered here was coordinate consistency: a basis change should preserve a represented history statistic and its readout when the represented subspace is unchanged.

The hypothesis was to transport a bounded kernel-feature state into the new basis and then add the current feature. The intended properties were causal updates, a bounded coordinate state, a positive-semidefinite feature inner product for a fixed basis, and invariance to rotations of the same subspace. This hypothesis was screened against KAPS and recursive kernel mean embeddings before implementation.

### Motivation adequacy

No evidence was established that existing online kernel subspace methods
cannot preserve the meaning of a statistic across basis updates. KAPS
explicitly describes incremental kernel eigenspace and filter-coefficient
updates. In K8, the immediate issue is created by changing coordinates; the
transport formula is the canonical coordinate map once both bases are known.
No task-level capability gap, measurable failure of an existing method, or
resource-matched prediction was identified. U_t is an exogenous sequence of
bases: K8 gives no rule for constructing or updating it, no learning
objective for it, and no finite-cost or differentiation guarantee. Therefore,
the formula is a coordinate identity conditional on supplied bases rather
than a complete sequence-learning algorithm.

## Mathematical setup

Let X be a measurable input space, k a bounded positive-definite kernel on X, H its reproducing kernel Hilbert space, and phi: X -> H a feature map such that k(x, x') = <phi(x), phi(x')>_H. For an observed prefix x_1 through x_t, define the empirical kernel mean

~~~text
mu_t = (1 / t) * sum_{i=1}^t phi(x_i).
~~~

At each time t, let U_t: R^r -> H be an isometry whose columns span a rank-r subspace, and let P_t = U_t U_t* be the orthogonal projector onto that subspace. The adjoint of U_t is written U_t*. The exact-mean reference coordinates are

~~~text
z_oracle_t = U_t* mu_t.
~~~

These reference coordinates cannot in general be updated exactly from z_oracle_t alone, because the discarded residual (I - P_t) mu_t is unavailable. To define a recursive approximation, initialize z_1 = U_1* phi(x_1) and let mu_hat_t = U_t z_t be its reconstructed ambient state. The transport-and-add rule is

~~~text
z_(t+1) = U_(t+1)* [ (t / (t+1)) U_t z_t + (1 / (t+1)) phi(x_(t+1)) ].
~~~

Multiplying by U_(t+1) gives

~~~text
mu_hat_(t+1) = P_(t+1) [ (t / (t+1)) mu_hat_t
                         + (1 / (t+1)) phi(x_(t+1)) ].
~~~

The update is causal if U_(t+1) depends only on observations through time t+1. The coordinate vector has r entries, but this alone does not bound the bytes needed to represent U_t or the cost of evaluating its features.

## Derived properties

### Relation to recursive kernel means

The exact empirical mean obeys the standard recursion

~~~text
mu_(t+1) = (t / (t+1)) mu_t + (1 / (t+1)) phi(x_(t+1)).
~~~

Let e_t = mu_hat_t - mu_t be the ambient reconstruction error, and let rho_(t+1) = ||(I - P_(t+1)) mu_(t+1)||_H. Substituting the recursive update gives

~~~text
e_(t+1) = (t / (t+1)) P_(t+1) e_t - (I - P_(t+1)) mu_(t+1).
~~~

The two terms are orthogonal because they lie in the range of P_(t+1) and its orthogonal complement. Thus the following identity and inequality hold:

~~~text
||e_(t+1)||_H^2
  = (t / (t+1))^2 ||P_(t+1) e_t||_H^2 + rho_(t+1)^2
  <= (t / (t+1))^2 ||e_t||_H^2 + rho_(t+1)^2.
~~~

Since e_1 = -(I - P_1) mu_1, iteration yields the deterministic cumulative bound

~~~text
||e_n||_H^2
  <= (1 / n^2) ||e_1||_H^2
     + sum_{s=2}^n (s / n)^2 rho_s^2.
~~~

This bound depends on the residual sequence and does not imply that the error
is small. Without assumptions controlling rho_s, it gives no useful uniform
accuracy guarantee. The bound applies to the explicitly defined recursive
approximation, unlike the single-step oracle comparison below. It follows by
induction: multiplying the bound at time t by (t / (t+1))^2 gives the earlier
residual weights at time t+1, and adding rho_(t+1)^2 supplies the final term.

Its coordinate error relative to the oracle projection is

~~~text
z_(t+1) - z_oracle_(t+1) = (t / (t+1)) U_(t+1)* e_t.
~~~

If the input state at time t is reset to the oracle coordinate z_oracle_t, then e_t = -(I - P_t) mu_t and this reduces to the one-step truncation error

~~~text
z_(t+1) - z_oracle_(t+1)
  = -(t / (t+1)) U_(t+1)* (I - P_t) mu_t.
~~~

That formula is not the general error after a recursive rollout; the rollout error includes all preceding projection residuals through e_t.

If the old and new bases span the same subspace, then R = U_(t+1)* U_t is orthogonal. Before adding a new feature, the coordinates transform as z_(t+1) = R z_t. For a linear readout w_t^T z_t, setting w_(t+1) = R w_t preserves its value because (R w_t)^T (R z_t) = w_t^T z_t. This is ordinary orthogonal coordinate invariance, not a new learning rule. If the subspaces differ, R is not generally orthogonal, and exact readout preservation is not guaranteed.

### Kernel and order behavior

For a fixed common basis, the feature inner product between two represented histories is positive semidefinite on any finite set: its Gram matrix has the form Z Z^T. A data-dependent basis that changes over time instead gives a time-indexed feature map. Comparing states expressed in different bases requires a transport convention; this update alone does not define a single fixed sequence kernel across all basis times.

If U_t is determined from permutation-invariant empirical moments, the state is permutation invariant. For distinct tokens a and b, histories (a, b) and (b, a) have the same empirical kernel mean and the same empirical covariance-derived subspace. Thus z_2(a, b) = z_2(b, a). This is a concrete collision on an order-sensitive sequence task. Making U_t path-dependent to avoid the collision would introduce a separate state-update mechanism that this hypothesis neither defines nor audits.

### Learning rule and resource limits

A standard online least-mean-squares readout could use

~~~text
e_t = w_t^T z_t - y_t
w_(t+1) = w_t - eta_t * e_t * z_t.
~~~

This is a familiar linear online learner on explicit features. It supplies no new learning objective or sequence-specific estimator. At fixed rank r, the coordinate state uses O(r) scalars. The basis may require a sample dictionary and feature coefficients; each update also requires feature evaluation and a subspace update. No uniform compute or memory bound follows from rank r alone. This record does not claim linear-time end-to-end complexity, differentiability through basis updates, or hardware performance.

## Finite-dimensional diagnostic

The isolated NumPy script `projection_error_witness.py` checks the
recursive error identity, orthogonal decomposition, coordinate error,
oracle-reset local error, residual-weighted cumulative bound, and a two-token
moment collision. It uses 24 unit-norm feature vectors in R^7, rank-3
orthonormal frames, and the linear kernel restricted to the unit sphere.
The seed is 20261205.

The run used Python 3.14.7 and NumPy 2.5.5 on CPU. All assertions passed. The
maximum recursive-identity error was 1.25e-16, the maximum coordinate-identity
error was 8.78e-17, and the maximum cumulative-bound violation was zero.
This single finite-dimensional diagnostic verifies algebraic identities for
the selected inputs. It is not a KSKBL implementation, a learning experiment,
a performance benchmark, or evidence of originality.

## Adversarial prior-art comparison

1. **Recursive kernel mean embedding.** Tamás and Csáji (2024), Section 2.4, give the recursive empirical kernel mean update and develop recursive conditional mean embeddings. The ambient statistic in K8 is exactly that empirical mean. Expressing it in a time-varying basis applies the standard coordinate map U_t*; it does not create a new estimator.
2. **Adaptive RKHS principal subspace.** Li and Príncipe's 2026 article record describes KAPS, which tracks dominant kernel-operator eigenfunctions online, incrementally updates the basis, proposes filter-coefficient transport, and uses a novelty-selected dictionary. Their related 2025 arXiv v1 paper was reviewed equation by equation. Its zero-padding and nearest-neighbor transfer options fail exact function preservation in the linear-kernel example in KAPS_TRANSFER_AUDIT.md. This is direct component prior art for adaptive kernel subspaces, not a claim that KAPS is a causal sequence architecture or that the 2026 journal version retains the 2025 paper's transfer equations.
3. **Sequence semantics.** The empirical mean and any moment-derived projector discard order. The two-token collision above shows that this instantiation fails a necessary property for general causal sequence learning. A path-dependent basis might encode order, but K8 supplies no update rule for one. Adding positional weights or a noncommutative recurrence would change the candidate and require a fresh prior-art audit; K8 does not claim such a repair.
4. **Kernel and learning requirements.** The feature inner product is positive semidefinite for a fixed basis, but a changing basis produces a time-indexed feature map. The LMS readout is established, and no KSKBL-specific learning objective or capability is established.

## Decision and unresolved questions

**Decision: Rejected as a KSKBL core.** The state update follows from the standard recursive kernel mean plus projection into a supplied moving basis, and its coordinate transport is ordinary linear algebra. The empirical-mean statistic is permutation invariant; with the stated moment-derived basis, the resulting state cannot distinguish a two-token reversal. A path-dependent basis could encode order, but K8 specifies no such basis update. KAPS independently occupies adaptive kernel subspaces for online filtering. K8 also failed to establish that the coordinate-change inconvenience corresponds to an unmet sequence-learning need. These findings reject the specific K8 hypothesis, not every sequence layer that uses an evolving RKHS representation.

The failure leaves a design constraint for later work: a sequence state must encode order through a justified causal mechanism, preserve its semantics under any changing representation, and specify one consistent kernel and learning objective. Merely adapting an RKHS basis or transporting a readout does not meet those requirements.

## References

- Ambrus Tamás and Balázs Csanád Csáji. 2024. [Recursive Estimation of Conditional Kernel Mean Embeddings](https://www.jmlr.org/papers/v25/23-0168.html). *Journal of Machine Learning Research* 25(264):1–35.
- Kan Li and José C. Príncipe. 2026. [Online filtering in kernel adaptive principal subspace](https://doi.org/10.1016/j.sigpro.2026.110552). *Signal Processing* 245, article 110552.
