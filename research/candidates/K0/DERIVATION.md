# K0: constant-decay accumulation

## Status

Rejected as a KSKBL core because it is exactly a diagonal first-order
linear time-invariant state-space recurrence. The code is retained only as a
diagnostic baseline. Human review is pending.

## Problem and constraints

Given causal inputs x_1, ..., x_N, produce a per-token output using a state
whose size does not grow with sequence length. The update should require only
element-wise operations and should accept a prior state so callers can process
streaming chunks.

This is a diagnostic derivation, not an assertion that the resulting operator
is original or adequate for general sequence modeling.

## Definitions

Let B be batch size, N sequence length, D input/output width, H state width,
and L the number of stacked diagnostic layers. Inputs and outputs are in
R^(B x N x D), and the carried state is in R^(B x H). This candidate has no
input or output projection, so H = D. Let λ be a learned vector in (0, 1)^H,
parameterized by an unconstrained vector ρ:

    λ = sigmoid(ρ).

The initial state is zero unless a caller passes a state from a preceding
chunk.

## Update and output

For each t = 1, ..., N:

    s_t = λ ⊙ s_(t-1) + x_t
    y_t = s_t

Here ⊙ is element-wise multiplication. Because the input is added directly,
the update requires H = D. The causal lag response for a zero initial state is

    y_t = Σ_(j=1)^t diag(λ)^(t-j) x_j.

This is the impulse response of a diagonal LTI state-space model. Setting
A = diag(λ), B = I, C = I, and D = 0 in

    s_t = A s_(t-1) + B x_t
    y_t = C s_t + D x_t

recovers K0 exactly. This equivalence is the reason for rejection.

Here “lag response” means the causal impulse-response coefficients, not a
Mercer kernel on pairs of sequence histories. The asymmetric causal function
\(K(t,s)=\mathbf{1}\{t>s\}\lambda^{t-s-1}\) is not symmetric and therefore
is not a real positive-definite kernel. Sutskever and Hinton's TKRNN also
uses exponential temporal weights and recursively computed leaky traces;
this is component-level prior art for temporal filtering, not complete-model
equivalence to K0 or a Mercer sequence kernel. See
`../../TKRNN_PRIOR_ART_SCREEN.md`.

### Direct sequence-kernel neural-network precedent

Lei et al. (2017) derive a recurrent String Kernel NN with first-order state

    c_1[t] = λ c_1[t-1] + W^(1) x_t

and post-activation output h[t] = σ(c_n[t]). In the n = 1 case, choose
W^(1) = I and identity activation. The resulting recurrence exactly matches
K0, including its learned channelwise decay vector. The paper's full String
Kernel NN supports higher-order n-gram states and is not claimed to be
identical to K0.

Reference: Tao Lei, Wengong Jin, Regina Barzilay, and Tommi Jaakkola. 2017.
[Deriving Neural Architectures from Sequence and Graph
Kernels](https://proceedings.mlr.press/v70/lei17a.html).

Liang et al. (2019, Eq. 9) also give a linear-kernel memory update with a
static forget coefficient. If the input term has no recurrent feedback and
its input map is the identity, tying K0's channel decays to that coefficient
recovers the same scalar-decay recurrence. Their full recurrent kernel
machine is not identical to K0, but this subcase means fixed-decay kernel
memory is not an independent K0 contribution.

Reference: Kevin Liang, Guoyin Wang, Yitong Li, Ricardo Henao, and Lawrence
Carin. 2019. [Kernel-Based Approaches for Sequence Modeling: Connections to
Neural Methods](https://papers.nips.cc/paper_files/paper/2019/file/7e9e346dc5fd268b49bf418523af8679-Paper.pdf).

The one-coordinate Meixner realization in Zhou, Gao, and Li (2026,
Proposition 5.6) gives \(p_{t+1}=\sigma p_t+(1-\sigma)u_{t+1}\). With
\(p_t=(1-\sigma)s_t\), this is K0's scalar update
\(s_{t+1}=\sigma s_t+u_{t+1}\). This is another restricted state-update
overlap up to an invertible output scaling; it is not complete-model
equivalence and does not change K0's rejected disposition. See
`../../DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md`.

## Causality and boundaries

The output y_t depends only on x_1, ..., x_t and s_0. Inputs after t cannot
affect y_t. A zero-length chunk returns an empty output and the unchanged
initial state. Resetting the state to zero begins an independent sequence.
Chunking is exact when the final state of one chunk initializes the next.

The strict sigmoid parameterization gives 0 < λ_d < 1 in real arithmetic.
Floating-point saturation can approach either boundary. No normalization is
applied, so magnitude depends on input scale and effective history length.
The recurrence is stable for fixed λ in (0, 1), but its learned timescale can
make gradients weak across long distances.

## Differentiation

For a scalar loss L, reverse-mode differentiation through the recurrence gives
the exact finite-sequence gradient. The reference implementation relies on
PyTorch autograd and stores per-step activations during training. Gradient
checks are required; no custom backward is defined.

## Parallel composition

Each step is an affine map f_t(s) = a_t ⊙ s + b_t, where a_t = λ and b_t = x_t.
Composing maps is associative:

    (a_2, b_2) after (a_1, b_1)
      = (a_2 ⊙ a_1, a_2 ⊙ b_1 + b_2).

An associative scan can produce all prefixes with O(N) work and O(log N)
parallel depth, subject to the scan implementation and hardware. The provided
PyTorch reference uses a serial loop and does not implement or benchmark that
parallel algorithm.

## Complexity

For L layers without input/output projections and with element-wise decay:

| Quantity | Cost |
| --- | --- |
| Forward sequence interaction | O(LBNH), equal to O(LBND) because H = D |
| Backward sequence interaction | O(LBNH), equal to O(LBND) because H = D |
| Training forward plus backward | O(LBNH) |
| Full-sequence inference (prefill) | O(LBNH) |
| One-token inference | O(LBH) |
| Recurrent inference state | O(BLH) |
| Learnable decay parameters | O(LH) |
| Full-sequence output | O(BND) |
| Eager training activations | O(LBN(H + D)) |

These costs separate the recurrent interaction from projections. If a design
adds dense D-to-H input and H-to-D output projections, those operations add
O(LBNDH + LBNHD) work and O(LDH + LHD) parameters; K0 has no such projections.
The expressions describe arithmetic and tensor sizes, not measured latency.

## Name fit and limitation

K0 does not define a distinct kernel-learning objective and does not establish
the meaning of “Keyless Sequence Kernel-Based Learning.” It is not an accepted
KSKBL algorithm. A different candidate needs an independent problem statement,
derivation, prior-art analysis, and empirical justification.
