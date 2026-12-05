# Nonstationary kernel adaptation prior-art screen

## Scope

This screen reviews online kernel and reproducing kernel Hilbert space
(RKHS) methods that constrain a natural attempt to extend the stationary
Functional Wiener Filter (FWF): fit a causal finite-history kernel predictor
with fading memory under distribution or target drift. It is not an
exhaustive survey, candidate, or global novelty determination. It is used in
the adversarial review of K18; see `candidates/K18/DERIVATION.md` and P183.

## Primary sources

1. Steven Van Vaerenbergh, Miguel Lázaro-Gredilla, and Ignacio Santamaría,
   [“Kernel Recursive Least-Squares Tracker for Time-Varying Regression”]
   [krls-t], *IEEE Transactions on Neural
   Networks and Learning Systems*, 23(8), 1313–1326 (2012). The full paper
   was inspected in an author-hosted PDF copy; its DOI was cross-checked in
   the University Carlos III institutional publication record. Equations
   16–18 and Algorithm 1 were reviewed.
2. Amrit Singh Bedi, Alec Koppel, Ketan Rajawat, and Brian M. Sadler,
   [“Nonstationary Nonparametric Online Learning: Balancing Dynamic Regret
   and Model Parsimony”](https://arxiv.org/abs/1909.05442), arXiv:1909.05442
   (2019). The primary arXiv HTML was inspected for the functional online
   gradient update, KOMP projection, model-order bound, and dynamic-regret
   theorems. No code or experiment was reproduced.
3. Xiwei Zhang and Tao Li, [“Convergence Conditions of Online Regularized
   Statistical Learning in Reproducing Kernel Hilbert Space With Non-Stationary
   Data”](https://arxiv.org/abs/2404.03211), arXiv:2404.03211v4 (2024). The
   primary arXiv HTML was inspected for the update equation, assumptions, and
   stated mean-square convergence results. No code or experiment was
   reproduced.

[krls-t]: https://doi.org/10.1109/TNNLS.2012.2200500

## Mechanisms and relation to KSKBL

### KRLS tracker with forgetting

Van Vaerenbergh et al. derive a Bayesian kernel recursive least-squares
tracker. Its forgetting step updates a posterior over a kernel dictionary;
the uncertainty-injection rule scales the posterior covariance by
\(1/\lambda\), while retaining its mean. Algorithm 1 evaluates the new
input's kernel against each basis, updates the posterior, and prunes to a
specified dictionary budget \(M\). The paper states fixed memory and
computation per time step. It also states that the uncertainty-injection
version reduces exactly to exponentially weighted RLS with a linear kernel.

This is direct prior art for kernel adaptive filtering under nonstationarity,
forgetting, and fixed dictionary budgets. Its usual prediction reads through
current-input-to-support kernel comparisons, so that implementation is not
automatically Keyless under the project's operational definition. The
finite explicit-feature RLS specialization is relevant to K18's update
algebra; this is a restricted feature-space relation, not full-model
equivalence between KRLS-T and a KSKBL architecture.

### Dynamic parsimonious online learning with kernels

Bedi et al.'s DynaPOLK uses a functional online gradient step and projects
each iterate into a sparse kernel subspace with kernel orthogonal matching
pursuit (KOMP), under a feature-space approximation budget \(\epsilon\).
The paper bounds model order in terms of the optimization and compression
parameters and proves dynamic-regret bounds that depend on loss variation
and function-space path length. Its representer read evaluates the current
input against dictionary supports. This occupies nonstationary,
memory-controlled online RKHS learning and dynamic-regret analysis. It is
adjacent rather than a Keyless sequence-state mechanism, and no complete
model equivalence to K18 is asserted.

### Recursive regularized RKHS learning with nonstationary data

Zhang and Li define an online stochastic-gradient update

\[
f_{k+1}=f_k-a_k\big((f_k(x_k)-y_k)K_{x_k}+\lambda_kf_k\big),
\]

where \(K_{x_k}=K(x_k,\cdot)\). They study dependent, nonstationary data,
random time-varying Tikhonov regularization paths, and an RKHS persistence-
of-excitation condition. Under the stated slow-drift and excitation
conditions, they prove mean-square convergence/tracking results. The update
is standard RKHS stochastic gradient learning in kernel-section coordinates;
the paper does not establish a bounded explicit sequence-kernel state in
the inspected text. It is prior art for the online nonstationary RKHS
learning family, not full-model equivalence to K18.

## Algebraic consequence for K18

For a fixed finite history feature \(q_t=\Psi(h_t)\), discounted squared
loss yields the normal equations

\[
G_t=\lambda G_{t-1}+q_tq_t^\top,
\qquad b_t=\lambda b_{t-1}+y_tq_t,
\qquad w_t=G_t^{-1}b_t,
\]

when the ridge prior is discounted along with the data. These are
exponentially weighted RLS equations in the explicit coordinates \(q_t\).
With a fixed ridge term, the matrix update receives an additional
\((1-\lambda)\alpha I\), but the estimator remains the exact solution of a
standard discounted least-squares objective. K18 does not derive a new
online-learning principle by expressing this update in RKHS feature
coordinates.

The sources collectively constrain the proposed direction but do not prove
that every possible nonstationary, keyless sequence-kernel learner is known.
K18 is rejected because its specified core is a standard discounted
least-squares specialization and no distinct capability or guarantee was
established, not because the surveyed systems are asserted to be complete
architectural equivalents. Literature coverage is targeted and human review
remains pending.
