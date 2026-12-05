# Random Fourier Signature Feature streaming audit

## Scope and disposition

This note audits the Random Fourier Signature Features (RFSF) construction by
Tóth, Oberhauser, and Szabó, including its Diagonally Projected (RFSF-DP) and
Tensor Random Projected (RFSF-TRP) variants. The audit independently derives
fixed-state recurrences from both feature definitions and checks them against
the nested-sum definitions with a NumPy diagnostic.

RFSF-DP and RFSF-TRP are direct prior art for causal sequence feature maps
without query-key lookup, whose inner products are positive-semidefinite
kernel approximations. Their feature updates are not new KSKBL mechanisms. The
paper's reported learner is an SVM over sequence features, not an
autoregressive neural sequence layer. No complete-model equivalence to a
general KSKBL architecture is claimed.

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

## RFSF-DP recurrence and state tradeoff

For each diagonal sample \(q\in\{1,\ldots,r\}\) and level
\(m\in\{1,\ldots,M\}\), let
\(\hat\phi_{m,q}:\mathbb{R}^{d}\to\mathbb{R}^{2}\) be the independently
sampled one-frequency Fourier feature. Define the level-\(m\) tensor feature
for a prefix with increments \(1,\ldots,t\) by
\[
v_{m,q,t}=
\sum_{1\le i_1<\cdots<i_m\le t}
\delta\hat\phi_{1,q,i_1}\otimes\cdots\otimes
\delta\hat\phi_{m,q,i_m}\in\mathbb{R}^{2^m}.
\]
The degree-zero feature is \(v_{0,q,t}=1\). Splitting the tuples according
to whether they contain the newest index gives
\[
v_{m,q,t}=v_{m,q,t-1}+
v_{m-1,q,t-1}\otimes\delta\hat\phi_{m,q,t},
\quad m=M,\ldots,1.
\]
The descending update preserves \(v_{m-1,q,t-1}\), so an increment cannot be
selected twice. This is the same partition proof as for TRP, with a tensor
product instead of coordinate-wise multiplication.

The direct-sum feature dimension is
\[
r\sum_{m=0}^{M}2^m=r(2^{M+1}-1).
\]
Including the previous raw input, the recurrent storage is
\(O(r2^M+d)\), and each token costs
\(O(r(Md+2^M))\). This agrees with the paper's dataset construction
complexity \(O(N\ell r(Md+2^M))\). RFSF-DP is therefore fixed-state for fixed
\(M,r,d\), but its state and tensor-update cost grow exponentially in the
truncation order \(M\). Its random-feature maps and the projected levels for
all \(q\) must be retained as fixed model parameters or regenerated from a
stored seed.

## Kernel and resource properties

For fixed sampled frequencies and projections, either finite sequence feature
\(\Phi(x)\) defines
\[
\widetilde{k}(x,y)=\langle\Phi(x),\Phi(y)\rangle.
\]
Every finite Gram matrix of either realized feature kernel is positive
semidefinite. The paper establishes unbiasedness of the RFSF-DP and RFSF-TRP
kernel estimators under their sampling constructions. Its concentration
results retain their stated regularity and moment assumptions. The base
RFSF uniform approximation theorem assumes a continuous, bounded,
translation-invariant kernel, a compact convex input domain, controlled
spectral-measure moments, and a bound on sequence \(1\)-variation; the DP and
TRP variants also have separate concentration results.

For each token after the first, computing \(M\) RFF increments costs
\(O(Mdr)\). Applying the \(M\) projection factors costs \(O(Mr^2)\), and
updating the feature state costs \(O(Mr)\). The resulting per-token bound is
\[
O\!\left(Mr(d+r)\right).
\]
This matches the paper's \(O(MN\ell r(d+r))\) dataset-feature cost after
accounting for \(N\) sequences of maximum length \(\ell\). The recurrent
feature storage is \(O(Mr+d)\); the fixed sampled parameters require
\(O(Mdr+Mr^2)\) storage.

This is linear in sequence length for fixed \(M,d,r\), but the projection
cost is quadratic in \(r\). It is not a measured latency claim. The source
uses SVM classification with fixed random features; the paper's experiments
were not reproduced here.

## Mathematical diagnostic

The independently written script
research/diagnostics/rfsf_trp_streaming_identity.py enumerates the
increasing-index sums directly and compares them with both recurrences for
every prefix of fixed seeded random sequences. It also checks that each
realized feature Gram matrix is positive semidefinite up to floating-point
tolerance.

Observed run:

| Variant | Prefixes | Maximum absolute difference | Minimum Gram eigenvalue |
| --- | ---: | ---: | ---: |
| RFSF-TRP | 8 | \(1.776\times10^{-15}\) | \(6.419\times10^{-1}\) |
| RFSF-DP | 8 | \(8.882\times10^{-16}\) | \(9.017\times10^{-2}\) |

The first DP comparison used different block orderings for the explicit and
streaming concatenations. Aligning both with the paper's degree-major direct
sum removed that coordinate-permutation mismatch; it did not change the
recurrence. Pitfall P81 records this audit issue. These finite diagnostics
validate the identities for one deterministic random instance each. They do
not verify the paper's concentration theorems, unbiasedness over random
draws, reported experiments, predictive learning quality, or hardware
performance.

## Comparison with KSKBL candidates

K13 is the exact truncated classical path-signature feature for
piecewise-linear increments. RFSF uses a discrete non-geometric signature
construction over independent random Fourier lifts. Its DP variant keeps
diagonal sample blocks with state exponential in truncation order; its TRP
variant uses tensor random projection to reduce each level to fixed width.
These are related signature-kernel mechanisms, not identical complete
sequence learners. Together they establish that the generic combination
“keyless ordered sequence features + a positive-semidefinite kernel +
randomized finite feature construction + causal fixed state” is prior art.

The audit does not reject every possible learnable kernel sequence operator.
It means a future candidate cannot claim this feature/state principle,
randomly projected signature approximation, or linear-in-length streaming
alone as its contribution. Any claimed distinction must specify a different
task-level objective or operator and establish a falsifiable property beyond
both RFSF dimensionality-reduction variants, recurrent decayed signature
features, predictive-state models, and recurrent kernel machines.

No KSKBL candidate was opened or admitted. K0–K13 dispositions are
unchanged. No core code or test suite was modified.

## References

- Csaba Tóth, Harald Oberhauser, and Zoltán Szabó. 2025. [Random Fourier
  Signature Features](https://doi.org/10.1137/23M1620478). *SIAM Journal on
  Mathematics of Data Science*, 7(1):329–354. The full arXiv v2 HTML
  (arXiv:2311.12214) was reviewed, including Eqs. 17–42, Theorems 3, 6, and 9,
  Remarks 4, 7, and 10, and Algorithms 1–3. The publisher page confirms
  metadata and abstract; its full article requires access.
