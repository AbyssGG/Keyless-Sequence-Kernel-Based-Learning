# K13: Truncated path-signature state

## Status and provenance

- **Disposition:** Rejected as a KSKBL core.
- **Originality status:** Substantially Equivalent at the sequence-feature and
  core-state levels to established signature-kernel constructions.
- **Human review:** Pending.
- **Date:** 2026-12-05.
- **Implementation:** None. This candidate was stopped at the mathematical
  and prior-art gate.
- **Source record:** The candidate was independently written from the
  requirements below. No third-party source code was copied or run.

This is a rejection of the stated operator as a new KSKBL mechanism. It is
not a claim that every learning system using signatures is the same complete
algorithm, or that no different KSKBL mechanism can use path algebra.

## Research question

Can a causal sequence model retain ordered interactions through a fixed
maximum order, update that state exactly as chunks are concatenated, and
produce a positive-definite sequence kernel without storing token-addressed
history or reading token contents by a query?

The proposed target is a deterministic next-step predictor on a fixed
observation space. It does not claim a universal predictor for arbitrary
stochastic processes.

## Assumptions and requirements

Let each input \(x_t\in\mathbb{R}^d\) be interpreted as the increment of a
piecewise-linear path. This interpretation is part of the candidate; raw
categorical tokens require a separately specified lift into an increment
space. Fix a truncation order \(m\geq 1\).

The state must satisfy:

1. **Causality:** the state at \(t\) depends only on \(x_{1:t}\).
2. **Order sensitivity:** the feature map can distinguish some permutations
   of the same increments.
3. **Exact chunk closure:** processing two concatenated chunks must equal
   combining their states by a fixed associative operation.
4. **Finite state:** for fixed \(d,m\), the state dimension is independent
   of sequence length.
5. **Kernel validity:** the induced similarity between paths must be a
   positive-definite kernel.
6. **Keyless operation:** no past token is stored as an address for
   query-conditioned retrieval.

These properties motivate a path-signature state, but they do not uniquely
imply one. The path signature is selected as a canonical known construction,
not as a newly derived unique solution.

## Mathematical construction

Define the truncated tensor algebra

\[
T^{\leq m}(\mathbb{R}^d)=\bigoplus_{k=0}^{m}(\mathbb{R}^d)^{\otimes k},
\qquad (\mathbb{R}^d)^{\otimes 0}=\mathbb{R}.
\]

For \(a,b\in T^{\leq m}\), use truncated tensor multiplication

\[
(a\otimes_m b)^{(k)}=\sum_{j=0}^{k}a^{(j)}\otimes b^{(k-j)},
\qquad 0\leq k\leq m.
\]

Its identity is \(e=(1,0,\ldots,0)\). For an increment \(x_t\), define

\[
E_m(x_t)=\left(1,x_t,\frac{x_t^{\otimes 2}}{2!},\ldots,
\frac{x_t^{\otimes m}}{m!}\right).
\]

The candidate state is

\[
S_0=e,
\qquad S_t=S_{t-1}\otimes_m E_m(x_t).
\]

By level, this gives the explicit update

\[
S_t^{(k)}=\sum_{j=0}^{k}S_{t-1}^{(k-j)}\otimes
\frac{x_t^{\otimes j}}{j!},
\qquad 0\leq k\leq m,
\]

with \(x_t^{\otimes 0}=1\). The state has

\[
H_m=\sum_{k=0}^{m}d^k
\]

scalar coordinates. For two paths \(X,Y\), define

\[
k_m(X,Y)=\langle S_m(X),S_m(Y)\rangle
=\sum_{k=0}^{m}\left\langle S_m^{(k)}(X),S_m^{(k)}(Y)\right\rangle,
\]

using the Euclidean tensor-product inner product at each level. This is the
truncated signature feature kernel. A simple learned sequence predictor is

\[
\hat y_{t+1}=W\,\operatorname{vec}(S_t)+b,
\qquad
\mathcal{L}(W,b)=\sum_t\ell(\hat y_{t+1},y_{t+1}).
\]

The explicit feature readout avoids support-vector lookup over stored
training histories. It is a standard linear learner on the stated kernel
features, not a new learning rule.

## Derived properties

### Positive definiteness

For any paths (X_1,\ldots,X_n) and coefficients (c_1,\ldots,c_n\),

\[
\sum_{i,j=1}^{n}c_i c_j k_m(X_i,X_j)
=\left\|\sum_{i=1}^{n}c_iS_m(X_i)\right\|_2^2\geq 0.
\]

Thus \(k_m\) is positive semidefinite by its explicit feature map. Whether
it is strictly positive definite on a chosen path domain is a separate
question and is not claimed here.

### Causality and chunk composition

The recurrence uses only \(S_{t-1}\) and \(x_t\), so it is causal. Truncated
tensor multiplication is associative. Consequently, for chunks \(A,B\),

\[
S_m(A\mathbin{\|}B)=S_m(A)\otimes_m S_m(B).
\]

This is the truncated form of Chen's concatenation identity. A work-efficient
parallel scan is possible when this fixed-size associative combine is used;
it does not remove the cost of representing the tensor levels.

### Expressivity and limits

The map records ordered iterated interactions up to degree \(m\). It is
therefore more expressive than a first-order sum, but paths whose truncated
signatures agree remain indistinguishable to this state. Increasing \(m\)
increases the feature dimension exponentially in \(m\) for fixed \(d>1\).
No universal approximation claim for arbitrary sequence predictors follows
from a fixed truncation.

## Complexity

Let \(B\) be batch size, \(N\) sequence length, \(d\) increment dimension,
and \(q\) output dimension. A dense level-by-level update performs at most

\[
O\!\left(\sum_{k=0}^{m}(k+1)d^k\right)=O(mH_m)
\]

scalar operations per token, up to tensor-product constants and implementation
layout. The resulting accounting is:

| Quantity | Dense bound for one layer |
| --- | --- |
| Forward sequence update | \(O(BNmH_m+B N qH_m)\) |
| Backward | Same order as forward for ordinary reverse-mode autodiff; constants depend on the backend. |
| Training activations | \(O(BNmH_m)\) for a naïve materialized reverse-mode graph; exact storage depends on tensor reuse, graph construction, and backend fusion. |
| Parameters | \(O(qH_m)\) for the linear readout, excluding an optional input lift. |
| Recurrent state | \(O(BH_m)\) scalars. |
| Per-token update temporary | \(O(BH_m)\) to \(O(BmH_m)\), depending on fused versus materialized level products. |

These are conservative bounds for this explicit dense construction, not
measured PyTorch costs. Checkpointing or recomputation can trade memory for
work; backend fusion may reduce materialized intermediates. Neither behavior
was implemented or measured. The bounds do not establish minimal computation
or competitive latency.

## Adversarial prior-art review

1. Király and Oberhauser (2019) give a general sequence-kernel
   sequentialization that preserves positive definiteness and has ordered
   tensor-moment features. Their signature/path-kernel construction directly
   covers the feature family used here. A fixed truncation is a standard
   finite feature restriction, not a new state principle.
2. Salvi et al. (2021) characterize the signature kernel through a Goursat
   partial differential equation and provide its numerical treatment. This
   independently establishes the full path-kernel object beyond the finite
   truncation used here.
3. Tóth et al. (2025) develop recurrent random Fourier signature features
   with decayed signature levels and Bayesian forecasting. Their complete
   Bayesian model is not equivalent to K13, but their recurrence makes the
   broader claim “a keyless recurrent signature feature state with a learned
   readout” unavailable as a new core direction.
4. Tóth, Oberhauser, and Szabó (2025) develop Random Fourier Signature
   Features and diagonal or tensor-random-projected variants. Their
   RFSF-TRP sequence feature admits a fixed-size online recurrence derived
   from their Eq. 38; see RFSF_STREAMING_AUDIT.md. Random projection of a
   signature feature state therefore does not by itself escape the prior-art
   boundary. The same paper's RFSF-DP branch has a tensor recurrence with
   state exponential in truncation order (Eq. 31). These are component
   overlaps, not complete-model equivalence.
5. K3 is the degree-two antisymmetric projection of ordered tensor/path
   signature features. K13 extends the truncation order but does not change
   the underlying algebraic state mechanism. It therefore cannot rehabilitate
   K3 or establish a distinct core.

The exact overlap is at the signature feature/state mechanism. This review
does not claim full-algorithm equivalence to the sequential-kernel framework,
the signature-kernel PDE solver, or RS\(^3\)GP.

### Follow-up prior-art screen: EWS and Volterra signature

The 2026 EWS paper adds direct mechanism-family prior art for causal,
learnable, memory-weighted ordered signature features, finite tensor
truncations, and associative scan. The 2026 Volterra-signature paper adds
kernel-weighted ordered path interactions and a path-kernel integral
equation. These sources reinforce K13's existing rejection: its fixed
truncated signature state is an established path-kernel feature, and a
learned temporal weighting or scan would still require a separate
contribution. No complete-model equivalence is claimed. Exact distinctions
and source access are recorded in
`research/EWS_PRIOR_ART_SCREEN.md` and
`research/VOLTERRA_SIGNATURE_PRIOR_ART_SCREEN.md`.

## Disposition

Reject K13 before implementation. It meets the stated keyless, causal,
finite-state-for-fixed-\(d,m\), kernel, and chunk-closure requirements, but
those properties arise from an established truncated path-signature
construction. The candidate supplies no distinct learning objective,
resource guarantee, or task-level capability. Its exponential feature growth
also weakens the minimal-computation objective. The next candidate must not
be a higher truncation or ordinary reparameterization of the signature
feature state; it must identify a process family and a falsifiable capability
not already covered by signature kernels, predictive-state filtering, or
recurrent kernel filters.

## References

- Király, Franz J., and Harald Oberhauser. 2019. “Kernels for Sequentially
  Ordered Data.” *Journal of Machine Learning Research* 20(31): 1–45.
  https://www.jmlr.org/papers/v20/16-314.html
- Salvi, Cristopher, Thomas Cass, James Foster, Terry Lyons, and Weixin Yang.
  2021. “The Signature Kernel Is the Solution of a Goursat PDE.” *SIAM Journal
  on Mathematics of Data Science* 3(3): 873–899.
  https://doi.org/10.1137/20M1366794
- Tóth, Csaba, Masaki Adachi, Michael A. Osborne, and Harald Oberhauser.
  2025. “Learning to Forget: Bayesian Time Series Forecasting using Recurrent
  Sparse Spectrum Signature Gaussian Processes.” AISTATS, PMLR 258: 4654–4662.
  https://proceedings.mlr.press/v258/toth25b.html

## Additional polynomial-recurrence prior art

Qiu et al. (AISTATS 2021, Eq. 3) parameterize degree-two recurrent
transitions over the current input and previous state. K13's order-two
truncated-signature update is a restricted quadratic map of those variables
after adding a constant coordinate; the same linear readout is contained in
the tensor-power function class. The source does not define K13's induced
signature kernel as a kernel-learning method or equate its training
algorithm. This finding is consistent with, and does not change, K13's
existing rejection as a restricted signature-kernel construction.

## 2026-12-06 scope update: attributed baseline implementation

The research lead clarified that KSKBL work may use established methods as
attributed foundations and does not require every implementation to contain
a wholly original algorithm. This does not reverse K13's rejection as a
distinct KSKBL core. The truncated-signature recurrence is now implemented
as a research baseline in kskbl/core.py and kskbl/model.py. Its equations
remain attributed to signature-kernel and path-signature prior art; no
novelty is claimed for the recurrence, feature kernel, or chunk product.

The baseline passed focused correctness tests and a single-seed synthetic
order-recognition learning check. Those results validate only the tested
implementation and tiny task. They do not establish a distinct contribution,
competitive performance, or generalization. The implementation and its
scope are documented in docs/SIGNATURE_BASELINE.md. Future work must
identify a testable KSKBL-specific extension beyond this baseline and the
screened EWS, RFDSF, Volterra-signature, and signature-kernel methods.
