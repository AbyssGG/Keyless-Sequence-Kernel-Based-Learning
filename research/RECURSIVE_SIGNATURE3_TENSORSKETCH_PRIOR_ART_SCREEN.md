# Prior-art screen: recursive third-level signature TensorSketch

## Scope

This targeted review covers the E4 prototype, which maintains exact
signature levels zero through two and a fixed TensorSketch of level three.
It checks whether the compressed third-level state can be updated
recursively, and separates that inherited recurrence from the project's
level-allocation experiment. It is not an exhaustive review of signature
compression or randomized sequential features.

## Directly relevant primary source

Tóth, Csaba; Dela Cruz, Danilo Jr; and Oberhauser, Harald. “A User's Guide to
KSig: GPU-Accelerated Computation of the Signature Kernel.” arXiv:2501.07145,
2025. The official full text was inspected at
https://arxiv.org/abs/2501.07145.

Section 3.5, equations 31–33, defines CountSketch and TensorSketch. It states
that circular convolution of independent component CountSketches produces a
CountSketch of the tensor product and gives FFT complexity
\(O(R\log R)\). Equations 34–36 apply this construction to random Fourier
signature features and give a recursive TensorSketch signature-feature
update. This is direct prior art for the central recursive sketch mechanism.

Pham and Pagh, “Fast and Scalable Polynomial Kernels via Explicit Feature
Maps,” KDD 2013, DOI 10.1145/2487575.2487591, provide the established
TensorSketch construction and its polynomial-kernel analysis. TensorSketch
and FFT circular convolution are not E4 contributions.

## Equation-level comparison

For the ordinary truncated signature, the dense level-three Chen update is

\[
S_t^{(3)}=S_{t-1}^{(3)}+S_{t-1}^{(2)}\otimes x_t
+\frac{1}{2}S_{t-1}^{(1)}\otimes x_t^{\otimes2}
+\frac{1}{6}x_t^{\otimes3}.
\]

Applying one fixed linear TensorSketch \(P\), then using its rank-one
circular-convolution identity, gives the E4 update. This is an algebraic
specialization of the known Chen recurrence plus TensorSketch. It is
consistent with KSig's recursive TensorSketch signature-feature mechanism;
E4 does not introduce a different projection, convolution, or recurrence
principle.

The implementation-specific allocation keeps the first three levels exact
and sketches only the third level. The inspected KSig section presents
projected signature features across tensor levels; it does not state this
exact “exact through level two, sketch level three” allocation in the
ordinary truncated-signature state representation. This difference is a
scoped engineering choice, not evidence of a novel algorithm. Wider searches
for selective-level projections and recurrent implementations remain
necessary before making any novelty claim.

## Findings and classification

- The recursive TensorSketch state equation is inherited from established
  signature and TensorSketch mathematics.
- By induction, the implementation maintains \(z_t=P S_t^{(3)}\) for every
  prefix, modulo floating-point error. This identity is verified against the
  dense reference and its input gradient.
- For a fixed map, concatenating exact levels zero through two with
  \(P S^{(3)}\) remains an explicit feature map and therefore has a PSD Gram
  matrix. This does not mean it equals the dense signature kernel.
- Under the standard TensorSketch hash/sign assumptions, the projected
  third-level inner product is an unbiased estimate of the dense
  third-level inner product. A realized finite sketch still has error.
- The project-specific delta is a measured exact-lower / sketched-third
  allocation with a recurrent implementation. The small task and CPU pilot
  test its feasibility and tradeoffs but cannot establish originality or
  broad efficiency.

Classification: **Potential Overlap; attributed adaptation; no originality
claim.** Human review remains pending.

## Evidence and limitations

The prototype's focused tests passed 8 checks; a CUDA device check was
skipped because CUDA was unavailable. Three fixed mapping splits gave mean
test accuracy 0.872 for the dense depth-three feature and 0.788 at
\(R=512\). The state-coordinate count fell by 43.9% at that width. The
single-machine CPU pilot showed lower median core-forward time in its tested
batch/length configurations, but compares the prototype with the repository
reference implementation only. It does not establish end-to-end speed,
training-memory savings, accelerator behavior, or superiority over optimized
sequence models.

Raw metrics, environment details, source hashes, and the exact benchmark
protocol are in results/recursive_signature3_tensorsketch.json. The
derivation and scope are in candidates/E4_RECURSIVE_TENSORSKETCH_STATE.md.

No third-party implementation, dataset, figure, model weight, or experimental
result was copied or reproduced. The E4 implementation was independently
written from the cited equations.
