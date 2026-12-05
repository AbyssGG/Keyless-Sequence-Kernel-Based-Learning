# Random Fourier Signature Feature streaming audit

## Scope and disposition

This note audits the Random Fourier Signature Features (RFSF) construction by
Tóth, Oberhauser, and Szabó, with emphasis on its Tensor Random Projected
variant (RFSF-TRP). The audit derives an online recurrence from the paper's
feature equation and checks it against the nested-sum definition with an
independently written NumPy diagnostic.

RFSF-TRP is direct prior art for a fixed-dimensional, causal, keyless sequence
feature map whose inner product is a positive-semidefinite kernel
approximation. Its feature update is not a new KSKBL mechanism. The paper's
reported learner is an SVM over sequence features, not an autoregressive
neural sequence layer. No complete-model equivalence to a general KSKBL
architecture is claimed.

## Source construction

Let an input sequence be \(x_1,\ldots,x_\ell\in\mathbb{R}^d\). Fix signature
truncation level \(M\) and random-feature dimension \(r\). For each level
\(m\in\{1,\ldots,M\}\), the paper samples a separate random Fourier feature
map \(\widetilde{\phi}_m:\mathbb{R}^d\to\mathbb{R}^{2r}\) and a Gaussian
tensor-projection factor \(P^{(m)}\in\mathbb{R}^{2r\times r}\). Define
\[
\Delta\widetilde{\phi}_{m,t}
=\widetilde{\phi}_m(x_{t+1})-\widetilde{\phi}_m(x_t),\qquad
g_{m,t}=(P^{(m)})^\top\Delta\widetilde{\phi}_{m,t}\in\mathbb{R}^r
\]
for \(t=1,\ldots,\ell-1\).

The level-\(m\) feature in Eq. 38 of the paper is a sum over strictly
increasing increment indices:
\[
z_m(x_{1:\ell})=
\frac{1}{\sqrt r}
\sum_{1\leq i_1<\cdots<i_m\leq\ell-1}
g_{1,i_1}\odot\cdots\odot g_{m,i_m}\in\mathbb{R}^r.
\]
The full feature concatenates these levels with a degree-zero constant.
The paper's notation lists levels \(m=0,\ldots,M\) while also giving an
\(\mathbb{R}^{Mr}\) output dimension. For storage accounting, the constant
degree-zero feature can be represented once as the scalar \(1\); the
nonconstant levels use \(Mr\) coordinates.

## Derived fixed-state recurrence

Set \(u_{0,t}=\mathbf{1}\in\mathbb{R}^r\) for every prefix and
\(u_{m,0}=0\) for \(m\geq1\). For each new increment, update degrees in
descending order:
\[
u_{m,t}=u_{m,t-1}+u_{m-1,t-1}\odot g_{m,t},
\qquad m=M,M-1,\ldots,1.
\]
The output feature at prefix \(t+1\) is the scalar constant \(1\) followed
by \(u_{m,t}/\sqrt r\) for \(m=1,\ldots,M\).

To prove the formula, partition the strictly increasing index tuples for
degree \(m\) at prefix \(t\) into two disjoint sets. Tuples that omit \(t\)
sum to \(u_{m,t-1}\). Tuples that include \(t\) have the form
\((i_1,\ldots,i_{m-1},t)\); their contributions sum to
\(u_{m-1,t-1}\odot g_{m,t}\). This gives the recurrence by induction on the
prefix length. Descending updates preserve the old \(u_{m-1,t-1}\), so the
current increment cannot be selected more than once.

The recurrence depends only on the previous \(M\) projected sums and the new
increment. To form the increment, the implementation also retains the last
input \(x_t\), or equivalently its per-level RFF values. Thus the dynamic
state requires \(Mr+d\) scalars when it stores the previous raw input,
excluding fixed random parameters.

## Kernel and resource properties

For fixed sampled frequencies and projections, the finite sequence feature
\(\Phi(x)\) defines
\[
\widetilde{k}(x,y)=\langle\Phi(x),\Phi(y)\rangle.
\]
Every finite Gram matrix of this realized feature kernel is positive
semidefinite. RFSF-TRP is an unbiased randomized estimator of the truncated
signature kernel under the paper's sampling construction; its high-probability
approximation guarantees require the stated regularity and moment assumptions.
The main theorem assumes a continuous, bounded, translation-invariant base
kernel, a compact convex input domain, controlled spectral-measure moments,
and a bounded sequence \(1\)-variation.

For each token after the first, computing \(M\) RFF increments costs
\(O(Mdr)\). Applying the \(M\) projection factors costs \(O(Mr^2)\), and
updating the feature state costs \(O(Mr)\). The resulting per-token bound is
\[
O\!\left(Mr(d+r)\right).
\]
This matches the paper's \(O(MN\ell r(d+r))\) dataset-feature cost after
accounting for \(N\) sequences of maximum length \(\ell\). The recurrent
feature storage is \(O(Mr+d)\); the fixed sampled parameters require
\(O(Mdr+Mr^2)\) storage. The paper's RFSF-DP alternative has different
dimension and complexity and is not analyzed by this recurrence.

This is linear in sequence length for fixed \(M,d,r\), but the projection
cost is quadratic in \(r\). It is not a measured latency claim. The source
uses SVM classification with fixed random features; the paper's experiments
were not reproduced here.

## Mathematical diagnostic

The independently written script
research/diagnostics/rfsf_trp_streaming_identity.py enumerates the
increasing-index sums directly and compares them with the recurrence for
every prefix of a fixed seeded random sequence. It also checks that the
realized feature Gram matrix is positive semidefinite up to floating-point
tolerance.

Observed run:

- Prefixes checked: 8.
- Maximum absolute explicit-sum versus recurrence difference:
  \(1.776\times10^{-15}\).
- Minimum eigenvalue of the realized feature Gram matrix:
  \(6.419\times10^{-1}\).

This finite diagnostic validates the derived recurrence for one deterministic
random instance. It does not verify the paper's concentration theorem,
unbiasedness over random draws, reported experiments, predictive learning
quality, or hardware performance.

## Comparison with KSKBL candidates

K13 is the exact truncated classical path-signature feature for
piecewise-linear increments. RFSF uses a discrete non-geometric signature
construction over independent random Fourier lifts, followed by either
diagonal projection or tensor random projection. These are related
signature-kernel mechanisms, not identical complete sequence learners.
RFSF-TRP nevertheless establishes that the generic combination
“keyless ordered sequence features + a positive-semidefinite kernel +
fixed-dimensional random tensor projection” is prior art.

The audit does not reject every possible learnable kernel sequence operator.
It means a future candidate cannot claim this feature/state principle,
randomly projected signature approximation, or linear-in-length streaming
alone as its contribution. Any claimed distinction must specify a different
task-level objective or operator and establish a falsifiable property beyond
RFSF, recurrent decayed signature features, predictive-state models, and
recurrent kernel machines.

No KSKBL candidate was opened or admitted. K0–K13 dispositions are
unchanged. No core code or test suite was modified.

## References

- Csaba Tóth, Harald Oberhauser, and Zoltán Szabó. 2025. [Random Fourier
  Signature Features](https://doi.org/10.1137/23M1620478). *SIAM Journal on
  Mathematics of Data Science*, 7(1):329–354. The full arXiv v2 HTML
  (arXiv:2311.12214) was reviewed, including Eqs. 17–42, Theorems 3, 6, and 9,
  Remarks 4, 7, and 10, and Algorithms 1–3. The publisher page confirms
  metadata and abstract; its full article requires access.
