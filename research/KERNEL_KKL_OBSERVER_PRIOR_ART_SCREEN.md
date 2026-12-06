# Kernel KKL observers as causal sequence-kernel prior art

## Status and scope

- **Screen date:** 2026-12-05.
- **Candidate status:** K0–K18 remain rejected. No new KSKBL candidate was
  opened.
- **Source:** Wentao Tang, “Data-Driven State Observers for
  Measure-Preserving Systems,” arXiv:2509.20596v2 (submitted 2025-09-24;
  revised 2026-08-12). The arXiv record says the work was submitted to IEEE
  Transactions on Cybernetics; this screen does not verify acceptance or
  publication. The arXiv HTML full text was inspected.
- **Finding:** This is strong broad-category prior art for a fixed-size,
  causal observer state whose learned readout uses an operative
  positive-semidefinite (PSD) kernel. The state-space kernel pulls back
  through the causal state map to a PSD kernel on observed prefixes. That
  pullback is an equation-level inference in this audit. The paper does not
  call its model a sequence-kernel learner or formulate a general
  sequence-prediction task.
- **Human review:** Pending. The search is focused and does not establish
  global novelty or exhaustive coverage.

## Source mechanism

The paper studies an autonomous discrete-time physical system and measured
output:

\[
x_{t+1}=f(x_t),\qquad y_t=h(x_t).
\]

Its Kazantzis–Kravaris–Luenberger (KKL) observer has a fixed-dimensional
linear recurrence

\[
z_{t+1}=A_\beta z_t+b_\beta y_t.
\]

For observer order \(m\), the paper specifies the stable lower-bidiagonal
matrix and input vector. Applying this sparse recurrence takes \(O(m)\) work
per scalar observation, with \(O(m)\) online state storage; these are counts
from the matrix structure, not measured latencies.

\[
A_\beta=
\begin{bmatrix}
\beta & 0 & \cdots & 0 \\
1-\beta & \beta & \ddots & \vdots \\
\vdots & \ddots & \ddots & 0 \\
0 & \cdots & 1-\beta & \beta
\end{bmatrix},
\qquad
b_\beta=(1-\beta)e_1,
\qquad 0<\beta<1.
\]

The state is a causal finite-dimensional linear summary of the observation
history. Reindexing the paper's update by one step, for a zero initial state
and a prefix \(u=(y_1,\ldots,y_\ell)\), its exact lift is

\[
\Psi(u)=\sum_{j=1}^{\ell}A_\beta^{\ell-j}b_\beta y_j\in\mathbb{R}^{m}.
\]

For order \(m=1\), the observer update is
\(z_{t+1}=\beta z_t+(1-\beta)y_t\). The invertible rescaling
\(s_t=z_t/(1-\beta)\) gives
\(s_{t+1}=\beta s_t+y_t\), exactly K0's scalar update with
\(\lambda=\beta\) and \(x_t=y_t\). This is an update-level restricted
special case only: K0 uses an identity readout, while Tang's observer learns
a system-specific inverse-state readout with KRR. It is not complete-model
equivalence. See `candidates/K0/DERIVATION.md`.

Under invertibility and uniform backward-distinguishability assumptions,
Theorem 1 proves injectivity of the KKL state map on the system's state
domain. The paper relates its injection to the Koopman operator on a
Sobolev-type reproducing-kernel Hilbert space (RKHS).

For data-driven synthesis, the paper estimates the inverse state map with
kernel ridge regression (KRR). Given training support states
\(\tilde z^{(i)}\) and corresponding physical states \(x^{(i)}\), it
constructs

\[
\widehat{\zeta^\dagger}(z)
=\sum_{i=1}^{n}c_i\,\kappa(\tilde z^{(i)},z),
\qquad
\hat x_t=\widehat{\zeta^\dagger}(z_t),
\]

with coefficients found by a regularized squared-error objective. The kernel
is a Mercer kernel on the observer-state space and is evaluated at inference
time. It therefore affects the learned state-estimation readout rather than
appearing only as a training regularizer.

## Sequence-kernel pullback and Keyless boundary

For any finite set of observed prefixes \(u_1,\ldots,u_r\), define

\[
K(u_i,u_j)=\kappa(\Psi(u_i),\Psi(u_j)).
\]

Because \(\kappa\) is positive semidefinite, the Gram matrix of these
pullback evaluations is positive semidefinite: it is the kernel Gram matrix
of the points \(\Psi(u_i)\) in \(\mathbb{R}^{m}\). Thus the causal KKL
state map plus the operative state-space kernel induces a sequence-prefix
kernel. The source defines the state-space KRR construction; it does not
name or separately analyze this pullback as a sequence kernel.

The map from arbitrary finite prefixes to an order-\(m\) state is not thereby
injective. The paper's Theorem 1 concerns the theoretical injection from the
physical-state domain under its system assumptions; it is not an injectivity
theorem for all finite observed strings.

The online recurrence does not store one address vector per current-stream
token or use a query to retrieve that stream's past token contents. Its KRR
read does compare the current observer state against a dataset-level set of
training support states and combines their physical-state targets. Under the
repository's current operational definition, that is compatible with
Keyless sequence-history storage, but it is not a support-free readout. The
support set is separate learned-data memory: storing \(n\) support
states and targets costs \(O(n(m+d_x))\). A dense training Gram matrix
costs \(O(n^2)\) storage and typically \(O(n^2m)\) kernel work for common
distance-based kernels; a dense KRR solve typically costs \(O(n^3)\) time.
A naive query against all supports costs \(O(nm)\) kernel work for such
kernels. The recurrent observer state itself costs \(O(m)\) per stream.
Thus the stream state is fixed-size, but the full learned estimator is not
support-independent in memory.
These asymptotic counts follow from the displayed construction; they are not
reported timing results.

## Relation to KSKBL and disposition

This paper establishes meaningful prior art for the broad combination of:

1. causal fixed-size sequence-history encoding;
2. a kernel that is operational in the inference-time readout; and
3. learning the readout from data without token-addressed retrieval of the
   current stream's past token values.

Consequently, KSKBL must not claim this broad combination, or “keyless
kernel-based causal state estimation,” as a new core mechanism. A candidate
must add and justify a narrower, substantive contribution beyond the
established KKL observer and KRR readout. This screen does not imply that
Tang's model solves generic next-token prediction or supports arbitrary
stochastic sequences. This screen makes no individual equation-level
equivalence finding for a K0–K18 candidate. The standard KKL observer
lineage predates this paper; Kazantzis and Kravaris (1998) give the
nonlinear-observer construction in the [publisher record](https://www.sciencedirect.com/science/article/pii/S0167691198000176).

The work is classified as **Potential Overlap / broad mechanism-family prior
art**, not as a finding of complete-model equivalence. The three data regimes
and Lorenz results are described by the source but were not reproduced. No
code, data, figures, or experimental results were copied. No candidate,
implementation,
test, or experiment was produced in this screen.

## Sources

- Tang, W. (2025/2026). [Data-Driven State Observers for Measure-Preserving
  Systems](https://arxiv.org/abs/2509.20596), arXiv:2509.20596v2. The arXiv
  HTML was inspected for the observer definition, injectivity theorem,
  Koopman/RKHS connection, KRR objective, three data regimes, error bounds,
  and numerical-study description.
- Kazantzis, N., and Kravaris, C. (1998). [Nonlinear observer design using
  Lyapunov's auxiliary theorem](https://doi.org/10.1016/S0167-6911(98)00017-6).
  *Systems & Control Letters*, 34(5), 241–247. The publisher record and
  abstract were checked as historical context; its full text was not part of
  this screen.
