# K18: discounted finite-history kernel regression

## Status

**Rejected as a KSKBL core before implementation.** The derivation is a
mathematically valid finite-history online predictor. Its discounted-ridge
objective is standard exponentially weighted least squares in explicit
sequence-kernel features. Under a discounted ridge prior, the inverse update
is exactly exponentially weighted recursive least squares (RLS); with a
fixed ridge coefficient, the statistic recurrence has an additional
isotropic correction, but the estimator remains the ordinary discounted
least-squares minimizer. Kernel adaptive filtering with forgetting and
fixed-budget nonstationary RKHS learning are established prior art. No
distinct sequence operator, learning property, or resource-constrained
guarantee was established. This is a rejection for lack of an independent
contribution, not a finding that one source reproduces the complete model.
No implementation, tests, or experiments were made. Human review remains
pending.

## Research question and assumptions

The Functional Wiener Filter (FWF) uses stationary input statistics to fit
a finite-lag nonlinear predictor. Can a finite-history kernel predictor
adapt to time-varying input-output relationships while keeping its persistent
state independent of the stream length?

Assume a scalar supervised causal stream. Before receiving target \(y_t\),
the predictor observes a history window

\[
h_t=(x_{t-r},\ldots,x_{t-1}) \in \mathcal{X}^{r}.
\]

Let \(K_H\) be a positive-definite kernel on this ordered, fixed-length
history domain. Use an exact finite feature map, or a finite-rank
positive-definite approximation, \(\Psi: \mathcal{X}^{r}\to\mathbb{R}^{R}\),
so that

\[
K_H(h,h')=\Psi(h)^\top\Psi(h'), \qquad q_t=\Psi(h_t).
\]

The history feature is causal and order-sensitive when its coordinates
preserve the lag positions. The candidate uses no token-indexed memory and
no query-to-address retrieval. It is a scalar online regression filter,
not a categorical language model or a general neural block.

## Objective and derivation

Use a fixed forgetting factor \(\lambda\in(0,1)\) and ridge coefficient
\(\alpha>0\). After observing the target \(y_t\), define the discounted
empirical risk

\[
J_t(w)=\sum_{i=1}^{t}\lambda^{t-i}
       (y_i-q_i^\top w)^2+\alpha\lVert w\rVert_2^2.
\]

Define

\[
G_t=\alpha I+\sum_{i=1}^{t}\lambda^{t-i}q_iq_i^\top,
\qquad
b_t=\sum_{i=1}^{t}\lambda^{t-i}y_iq_i.
\]

Expanding the square gives

\[
J_t(w)=w^\top G_tw-2b_t^\top w+
       \sum_{i=1}^{t}\lambda^{t-i}y_i^2.
\]

Since \(G_t\succeq\alpha I\), the objective has a unique minimizer. Setting
its gradient to zero yields

\[
w_t=G_t^{-1}b_t.
\]

The sufficient statistics obey

\[
G_t=\lambda G_{t-1}+q_tq_t^\top+(1-\lambda)\alpha I,
\qquad
b_t=\lambda b_{t-1}+y_tq_t,
\]

with \(G_0=\alpha I\), \(b_0=0\). The online protocol predicts
\(\hat y_t=q_t^\top w_{t-1}\) before observing \(y_t\), then updates the
statistics. Thus the current target does not leak into its own prediction.

If the ridge term is instead discounted as \(\lambda^t\alpha_0I\), then
\(G_t=\lambda G_{t-1}+q_tq_t^\top\). Maintaining \(P_t=G_t^{-1}\) gives
the standard exponentially weighted RLS rank-one update. This form has
\(O(R^2)\) update work but its prior regularization decays with time. With a
fixed \(\alpha\), the recurrence includes the isotropic correction
\((1-\lambda)\alpha I\); it is not the same rank-one inverse update, and a
fresh dense solve costs \(O(R^3)\). A faster stable fixed-ridge update would
need a separately specified and verified numerical method.

## Mathematical properties and resource costs

- **Positive-definite history kernel:** \(K_H\) is positive definite by its
  explicit feature map. If \(\Psi\) is truncated, the induced finite-feature
  kernel remains positive definite, but it is an approximation to the
  intended infinite-dimensional kernel.
- **Causality:** \(h_t\) contains only observations before \(y_t\), and
  prediction uses \(w_{t-1}\).
- **Kernel operationality:** \(q_t\) is used in both the prediction and the
  sufficient-statistic update. Changing \(K_H\) or \(\Psi\) can change the
  prediction rule.
- **Keyless behavior:** the model reads \(q_t^\top w_{t-1}\); it does not
  compare a current query with stored token addresses or retrieve historical
  token values.
- **Bounded persistent storage in stream length:** for fixed \(R,r\), the
  matrices and vectors \(G_t,b_t\), the fitted weights, and the raw window
  require \(O(R^2+r d_x)\) storage, where \(d_x\) is the input dimension.
  The filter retains a raw tap window; it
  does not learn a compressed recurrent state.
- **Arithmetic:** feature evaluation costs \(C_\Psi\), prediction costs
  \(O(R)\), and updating \(G_t,b_t\) costs \(O(R^2)\). Solving the
  fixed-ridge normal equations from scratch costs \(O(R^3)\) per update.
  The discounted-ridge RLS variant updates the inverse in \(O(R^2)\) per
  observation, for total work \(O(N(C_\Psi+R^2))\), excluding the distinct
  costs and stability limits of kernel feature construction.

The forgetting factor sets a recency scale but does not provide a guarantee
for arbitrary drift. Any dynamic-regret or tracking claim would need an
explicit source-variation assumption and a matched comparator. No such
guarantee is derived here.

## Adversarial originality review

The candidate passes the project's operational Keyless and kernel checks:
the kernel is defined on ordered history windows, changes the prediction,
and is not used for token-address retrieval. Passing those checks does not
establish originality.

The update is the normal-equation solution for discounted squared loss in a
finite feature space. With the discounted-ridge convention it is exactly
exponentially weighted RLS. Van Vaerenbergh, Lázaro-Gredilla, and Santamaría's
KRLS Tracker derives Bayesian kernel RLS with forgetting, a fixed dictionary
budget, and fixed memory/computation per step; the authors state that its
uncertainty-injection forgetting reduces exactly to exponentially weighted
RLS for a linear kernel. The K18 finite-feature update is therefore a
standard finite-dimensional restriction of an established learning rule,
not a new kernel-driven state transition.

The nonstationary RKHS literature further occupies the surrounding design
space. Bedi et al.'s Dynamic Parsimonious Online Learning with Kernels
(DynaPOLK) combines functional online gradient descent
with greedy kernel-subspace projection and gives dynamic-regret results in
terms of loss variation and function-space path length. Its support-based
read is not a KSKBL Keyless pass, but its nonstationary, memory-controlled
kernel-learning objective is prior art. Zhang and Li derive an online
regularized RKHS recursion for dependent, nonstationary streams and prove
mean-square tracking results under slow regularization-path drift and RKHS
persistence of excitation. These sources do not establish complete-model
equivalence to K18; they show that the proposed adaptation objective and
online RKHS update family are already established.

The FWF finite-lag feature representation is also prior art for the static
filter being adapted. K18 combines that representation with a standard
discounted least-squares learner. No distinct operator, estimator property,
or resource-constrained prediction guarantee was found. **Disposition:
Rejected.** This is a rejection for lack of a substantive independent
contribution, not a claim that one source reproduces the entire K18 model.

## Known limitations and next research constraint

- The learner is an adaptive scalar regression filter, not a general neural
  sequence architecture.
- Its fixed-window history loses dependencies older than \(r\) unless they
  are encoded by the input features.
- Its exact state is quadratic in the finite feature dimension when using
  RLS inverse statistics.
- Forgetting introduces a standard adaptation-variance tradeoff; no new
  stability or regret result is established.
- Any next candidate must distinguish its sequence kernel and causal state
  operator from finite-window RKHS filters, exponentially weighted RLS,
  KRLS-T, DynaPOLK, online RKHS gradient methods, and the project's existing
  recurrent-kernel screens. A new forgetting schedule or feature-map name is
  not a sufficient distinction.

No experiments were run, and none of the cited papers' results were
reproduced. The literature review is targeted and non-exhaustive; human
originality review remains pending.
