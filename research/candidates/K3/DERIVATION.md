# K3: ordered pair state investigation

## Status and provenance

- Date: 2026-12-05. Human review: Pending.
- Originality status: Rejected as a core contribution; ordered second-order
  features are established sequence-kernel machinery.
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
second-order response to swapping distinct inputs; deterministic causal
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

## Cost and numerical limits

For one layer, batch B, length N and feature dimension d, the sequential
reference update costs O(B N d^2) arithmetic and O(B d^2) inference state;
the sum takes O(B d). Naive reverse-mode through the reference loop may
retain O(B N d^2) intermediates; exact allocations depend on implementation.
Feature projections and network layers add their own cost. No parallel scan,
latency, mixed-precision, or device performance has been established.
Without normalization, for ||x_t||<=R, ||s_t||<=tR and
||A_t||_F<=t(t-1)R^2; long sequences can overflow or lose precision.

## Adversarial prior-art audit

The ordered tensor T is a degree-two ordered subsequence feature. The map
T -> T-T^T is a fixed linear projection of that feature, and K uses the
inner product after that projection. Thus the core construction is a
restricted linear readout/projection of established ordered tensor features,
not evidence for a new sequence-learning mechanism. Kiraly and Oberhauser,
[Kernels for Sequentially Ordered Data](https://www.jmlr.org/papers/v20/16-314.html),
JMLR 20(31), 2019, define sequentialized kernel feature maps as ordered
cross-moments and discuss tensor costs. The antisymmetric projection is a
specific restriction; this audit does not assert that the whole candidate
equals their complete kernel or training procedure. Lodhi et al.,
[Text Classification using String Kernels](https://www.jmlr.org/papers/v2/lodhi02a.html),
JMLR 2, 2002, provide earlier ordered subsequence features for strings;
they are related precedent, not a proof of identical continuous-input code.

Decision: **Rejected** as an original core. The order example demonstrates
only separation from sum-only state, an insufficient comparison to the closest
prior art. The diagnostic tests recurrence against direct pair enumeration;
they do not establish novelty, practical efficiency, or model quality.
Future exploration must specify a process and budget where a genuinely
different update gives a provable advantage over ordered tensor features,
and must account for recursive closure, finite precision and numerical growth.
