# K3: ordered pair state investigation

## Status and provenance

- Date: 2026-12-05. Human review: Pending.
- Originality status: Rejected as a core contribution; ordered second-order
  features are established sequence-kernel machinery.
- Baseline derivation commit: `f5f3a7b83da02593d81a5fc64f917e09b96bf909`.
  The signature-projection recheck in this working-tree revision is not yet
  represented by a commit.
- Implementation: isolated PyTorch diagnostic `ordered_pair_witness.py`.
  It is not part of the KSKBL core. No third-party code was copied.

## Research problem and assumptions

K2 bounds the number of states needed to represent separated predictive
laws but does not construct an update. Ask whether a causal fixed-shape
state can distinguish order when ordinary feature sums cannot, while retaining
a positive-semidefinite kernel interpretation. Let x_t be a vector in R^d,
with fixed d, and phi(x_t) = x_t. This is a linear token feature map. The
task is prefix classification with a learned linear readout; no claim is made
that these features suffice for arbitrary prediction. Count O(d^2) state
scalars; finite-bit capacity requires a separate precision assumption.

The desired properties are: invariance of the first-order sum to permutation;
second-order response to swapping some distinct inputs; deterministic causal
updates; and an explicitly positive-semidefinite sequence kernel. A sum
alone cannot meet the second property. Requiring a bilinear, additive
contribution from every ordered pair i < j gives the ordered tensor
T_t = sum_(i<j<=t) x_i x_j^T. Its antisymmetric part discards the symmetric
component and isolates the change under pair reversal:

    s_0 = 0, A_0 = 0
    A_t = A_(t-1) + s_(t-1) x_t^T - x_t s_(t-1)^T
    s_t = s_(t-1) + x_t.

These equations follow by splitting pairs according to whether j=t. By
induction A_t = T_t - T_t^T and A_t^T = -A_t. They are not derived from a
loss or claimed to be the only rules satisfying the desired properties.

### Exact relation to a projected degree-two signature

Treat each token x_i as the increment of a piecewise-linear path starting at
zero. Its first two signature levels are

    S_1(X) = sum_i x_i = s_X
    S_2(X) = 1/2 sum_i x_i x_i^T + sum_(i<j) x_i x_j^T
           = 1/2 sum_i x_i x_i^T + T_X.

Each self-term x_i x_i^T is symmetric, so

    S_2(X) - S_2(X)^T = T_X - T_X^T = A_X.

Consequently, the complete K3 feature map is exactly a fixed linear image
of the truncated signature (S_1, S_2):

    Psi(X) = (s_X, vec(A_X))
           = P(S_1(X), S_2(X)),
    P(u, v) = (u, vec(v - v^T)).

For a,b >= 0, the K3 kernel is the corresponding weighted projected-feature
kernel, with P_(a,b)(u,v) = (sqrt(a) u, sqrt(b) vec(v-v^T)). Thus K3 is
exactly a restricted, projected degree-two signature construction under
this increment convention. It is not the full degree-two signature kernel,
because the symmetric part of S_2 is discarded. That distinction limits the
scope of the equivalence; it does not establish a new sequence feature.

The chunk rule is inherited as well. Chen's concatenation identity at level
two is

    S_1(XY) = S_1(X) + S_1(Y)
    S_2(XY) = S_2(X) + S_1(X) S_1(Y)^T + S_2(Y).

Applying P gives the recorded K3 chunk formula. Its associativity and exact
chunk closure are therefore consequences of signature concatenation, not a
separate K3 invariant or a new parallel algorithm.

## Kernel and distinguishing example

Define Psi(x_1:t) = (s_t, vec(A_t)). For nonnegative weights a,b, define
K(X,Y) = a <s_X,s_Y> + b <A_X,A_Y>_F. For any coefficients c_i,
sum_ij c_i c_j K(X_i,X_j) is the sum of two squared norms and is nonnegative.
Thus K is symmetric positive semidefinite for this fixed feature map; it is
not asserted to be characteristic. A learned readout w can use
w dot Psi(X), trained with an ordinary differentiable supervised loss. No
training or learning-capability experiment has been performed.

For d=2, X=(e1,e2), Y=(e2,e1), both sums equal e1+e2, while
A_X=[[0,1],[-1,0]] and A_Y=-A_X. Hence a linear readout of A distinguishes
these two histories and every function of the sum alone gives equal outputs.
This compares specific representations at the same input dimension, not all
recurrent models at equal budget. In d=1, A is identically zero. Even for
d>=2, distinct sequences can share both states; they are not sufficient for
arbitrary future laws or recursively sufficient predictive states.

Distinct inputs do not guarantee separation. For two tokens u and v, swapping
them changes A by 2(uv^T-vu^T), which is zero when they are linearly
dependent. For example, (e1, 2e1) and (2e1, e1) have identical s and A.
Even when d>=2, the state is not injective: (e1,-e1) and (2e1,-2e1) both
have s=0 and A=0. Consequently the associated kernel is not characteristic
on all finite sequences: the point masses at these distinct sequences have
the same feature embedding.

For a concrete predictive counterexample, assign probability 1/2 to each
history (e1,-e1) and (2e1,-2e1), then let the next token be e1 after the
first history and -e1 after the second. Their next-token laws are distinct
point masses at TV distance 1, but the two states coincide. Any shared
decoder has worst-case TV error at least 1/2 by the triangle inequality.

## Closure and chunk composition

For sequences X and Y with states (s_X,A_X), (s_Y,A_Y), splitting ordered
pairs into pairs within X, within Y, and across chunks gives

    s_XY = s_X + s_Y
    A_XY = A_X + A_Y + s_X s_Y^T - s_Y s_X^T.

This operation is associative: expanding either parenthesization gives all
three within-chunk terms and one antisymmetric cross term for each ordered
pair of chunks. The zero state is its identity. It gives exact chunk-state
composition in real arithmetic and a theoretical associative scan. The
reference diagnostic implements a sequential loop, not a scan; floating-point
reassociation can change results. No efficient parallel implementation or
benchmark has been established. This closure describes the chosen feature
computation, not predictive sufficiency for an arbitrary stochastic process.

## Cost and numerical limits

For one layer, batch B, length N and feature dimension d, the sequential
reference update costs O(B N d^2) arithmetic and O(B d^2) inference state;
the sum takes O(B d). The diagnostic accepts one [N,d] sequence; B denotes
conceptual independent copies, not implemented batch support. O(B N d^2)
is a conservative bound for storing full per-step states, not a measured
activation cost of PyTorch autograd, which may retain different tensors.
Feature projections and network layers add their own cost. No parallel scan
implementation, latency, mixed-precision, or device performance has been
established.
Without normalization, for ||x_t||<=R, ||s_t||<=tR and
||A_t||_F<=t(t-1)R^2; long sequences can overflow or lose precision.

## Adversarial prior-art audit

The ordered tensor T is a degree-two ordered subsequence feature. The map
T -> T-T^T is twice the standard antisymmetric projection (T-T^T)/2, and K
uses the inner product after that linear transformation. Thus the core is a
restricted linear readout of established ordered tensor features,
not evidence for a new sequence-learning mechanism. Kiraly and Oberhauser,
[Kernels for Sequentially Ordered Data](https://www.jmlr.org/papers/v20/16-314.html),
JMLR 20(31), 2019, define sequentialized kernel feature maps as ordered
cross-moments and discuss tensor costs. The antisymmetric projection is a
specific restriction; this audit does not assert that the whole candidate
equals their complete kernel or training procedure. Lodhi et al.,
[Text Classification using String Kernels](https://www.jmlr.org/papers/v2/lodhi02a.html),
JMLR 2, 2002, provide earlier ordered subsequence features for strings;
they are related precedent, not a proof of identical continuous-input code.

More precisely, Remark 4.10(i) of Kiraly and Oberhauser permits omitting
first differences; with k(u,v)=u dot v, its order-two strict-index feature is
T(X)=sum_(i<j) x_i tensor x_j. K3's A is exactly T-T^T. The resulting scalar
kernel satisfies <A_X,A_Y> = 2(<T_X,T_Y>-<T_X,T_Y^T>); it is the
scaled antisymmetric feature kernel, not generally the paper's full scalar
kernel.
Alternatively, treat the tokens as increments of a piecewise linear path.
Its second signature level is S2=T+1/2 sum_i x_i x_i^T, so A=S2-S2^T;
the convention using (S2-S2^T)/2 calls this half the antisymmetric matrix
the signed area. This is an exact feature-level relation, subject to the
stated path and normalization conventions.

The reference accepts rank-two floating tensors, including empty inputs. For
an empty input, it returns allocated zeros detached from the input graph; it
does not provide an input gradient. For nonempty floating inputs it uses
ordinary differentiable PyTorch operations. It returns only the final state,
not the complete prefix sequence, and does not implement a learned readout.

Decision: **Rejected** as an original core. The order example demonstrates
only separation from sum-only state, an insufficient comparison to the closest
prior art. The diagnostic tests recurrence against direct pair enumeration;
they do not establish novelty, practical efficiency, or model quality.
Future exploration must specify a process and budget where a genuinely
different update gives a provable advantage over ordered tensor features,
and must account for recursive closure, finite precision and numerical growth.

## Component-level innovation assessment: 2026-12-05

| Component | Mathematical relationship | Assessment |
| --- | --- | --- |
| Ordered tensor T and causal update | T is the degree-two strict-subsequence feature in Remark 4.10(i) of Kiraly and Oberhauser for a linear token kernel. The incremental update follows by splitting the ordered pairs at the last token. | Established feature and immediate recurrence; no new core mechanism established. |
| Antisymmetric state A | A=T-T^T is twice the antisymmetric projection of T. For the piecewise-linear path with token increments, A=S2-S2^T, twice signed area under the half-area convention. | Exact feature-level relation to existing signature/area mathematics. This does not assert that the whole model or scalar kernel is identical. |
| Sequence kernel | K is a weighted inner product of first-order and antisymmetric second-order features. Its positive semidefiniteness follows by the standard feature-map argument. | A specific restricted feature kernel; no new kernel theory or substantive novelty established. |
| Chunk combination | The stated formula follows from concatenating first and second signature levels and taking the antisymmetric part. | A specialized form of Chen's concatenation identity, not a new parallel algorithm. No scan implementation is provided. |
| Reversal and collision examples | Direct finite examples separate one pair from sum-only state, and another process shows failure of predictive sufficiency. | Concrete local diagnostic and explanation; their independence from all prior examples has not been established. They are not evidence of a new algorithm or theorem. |
| PyTorch diagnostic | Locally implemented reference with focused tests. | Engineering artifact for reproducibility; no claimed algorithmic originality or demonstrated performance advantage. |

The closest defensible project-specific result is the explicit combination of
the above assumptions, formulas, counterexamples, and executable diagnostic
for KSKBL review. It is useful as a local research record, but is not a
verified original scientific contribution. No component currently meets the
threshold for a positive originality claim. A distinct KSKBL result would
require a new mechanism or nontrivial theorem with a precise comparison to
these closest features and a separate adversarial literature audit.

Sources: Kiraly and Oberhauser, [Kernels for Sequentially Ordered
Data](https://www.jmlr.org/papers/v20/16-314.html), Remark 4.10(i); Chevyrev
and Kormilitzin, [A Primer on the Signature Method in Machine
Learning](https://arxiv.org/abs/1603.03788), sections on signed area and
Chen's identity. The latter was checked through its publisher chapter and
preprint record; this search is targeted, not exhaustive.

## Additional polynomial-recurrence prior art

Qiu et al. (AISTATS 2021, Eq. 3) parameterize degree-two recurrent
transitions over the current input and previous state. K3's \((s,A)\) update
is a restricted quadratic map of those variables after adding a constant
coordinate; the same linear readout is contained in the tensor-power
function class. The source does not define K3's induced PSD feature kernel
as a kernel-learning method, and this finding does not change K3's rejected
status, already based on its exact projected-signature relation.
