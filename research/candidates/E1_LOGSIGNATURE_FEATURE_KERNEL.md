# E1: Depth-two log-signature feature kernel

## Status

Established-method adaptation under research. This record does not claim a
new log-signature, path-kernel, or BCH algorithm. The candidate is a
KSKBL-oriented native PyTorch implementation and matched evaluation of a
known compact feature representation. Human review is pending.

## Research problem

The K13 reference stores a depth-two signature in \(1+d+d^2\) coordinates.
The degree-two tensor contains algebraically dependent symmetric coordinates:
for a geometric path, its symmetric part is determined by the first level.
Can the independent Lie coordinates provide a smaller causal state and a
useful PSD prefix kernel for sequence learning?

The falsifiable project hypothesis is narrow: at equal path dimension and
truncation depth two, the log-signature feature kernel can learn the existing
event-order task with fewer state coordinates and classifier parameters.
No speed improvement is assumed. A task requiring symmetric quadratic
features may favor the full signature map.

## Inherited mathematical mechanism

Let \(x_t\in\mathbb{R}^d\) be the increment of a piecewise-linear path. Let
\(\Delta_t=x_t\), and let \(S_t^{(1)}\), \(S_t^{(2)}\) be the first two
levels of the standard truncated signature. Define

\[
a_t=S_t^{(1)}, \qquad
L_t^{(2)}=S_t^{(2)}-\frac12a_t\otimes a_t.
\]

The tensor logarithm of a step-two signature has only a degree-one vector
and a degree-two antisymmetric Lie component. In the basis
\([e_i,e_j]=e_i\otimes e_j-e_j\otimes e_i\), \(i<j\), define

\[
b_{t,ij}=(L_t^{(2)})_{ij}, \qquad
q=\frac{d(d-1)}{2}.
\]

For a straight segment, the log-signature has first level \(\Delta_t\) and
zero second level. Truncating the Baker–Campbell–Hausdorff identity at degree
two gives the causal update

\[
a_t=a_{t-1}+\Delta_t,
\qquad
b_{t,ij}=b_{t-1,ij}
+\frac12(a_{t-1,i}\Delta_{t,j}-a_{t-1,j}\Delta_{t,i}).
\]

The state starts at \(a_0=0\), \(b_0=0\). Its explicit feature map is

\[
\psi(x_{1:t})=(1,a_t,b_t)\in\mathbb{R}^{1+d+q}.
\]

For every finite set of prefixes, the Gram matrix of

\[
K_{\mathrm{Lie2}}(u,v)
=\langle\psi(u),\psi(v)\rangle
\]

is positive semidefinite because it is an explicit Euclidean feature inner
product. The kernel is causal and keyless: it updates a prefix state from
the preceding state and current increment, with no stored token addresses
or query-conditioned historical read.

## Mathematical relation to K13

The depth-two signature and log-signature carry the same path information:

\[
S_t^{(2)}=\frac12a_t\otimes a_t+\operatorname{lift}(b_t),
\]

where \(\operatorname{lift}(b)\) is the antisymmetric tensor whose
\((i,j)\) entry is \(b_{ij}\) for \(i<j\), and whose \((j,i)\) entry is
\(-b_{ij}\). Thus E1 is an exact state-coordinate compression for the
step-two geometric signature.

The kernel is not equal to K13's ordinary truncated-signature inner-product
kernel. K13 includes the full degree-two tensor in its Euclidean feature
metric; E1 uses Euclidean coordinates on the Lie component. Consequently,
the induced kernels and linear readout function classes differ. In
particular, E1 omits the explicit symmetric quadratic coordinates
\(\tfrac12a\otimes a\). This can reduce task capacity.

For \(d=4\), K13 stores 21 state coordinates including level zero; E1 stores
10 nonconstant state coordinates and emits an 11-coordinate feature including
the implicit constant. The corresponding classifiers have 53 and 33
parameters in the current vocabulary-size-three experiment. Both update in
\(O(Bd^2)\) time per token at depth two. E1 therefore reduces state and
readout width, but does not improve the asymptotic arithmetic order. A real
latency or memory advantage must be measured; coordinate count alone does
not prove one.

Chunk combination follows the same truncated BCH product:

\[
a_{A\Vert B}=a_A+a_B,\qquad
b_{A\Vert B,ij}=b_{A,ij}+b_{B,ij}
+\frac12(a_{A,i}a_{B,j}-a_{A,j}a_{B,i}).
\]

Associativity holds because this is multiplication in the step-two
nilpotent Lie group, equivalently Chen concatenation expressed in log
coordinates. It permits exact streaming and chunked evaluation up to the
fixed depth.

## Prior art and adversarial review

The log-signature and its Lyndon-coordinate compression are established
mathematics. The signature/log-signature bijection, compact Lie-coordinate
representation, and differentiable PyTorch computation are documented in
Nygaard's pathsig paper. That work also cautions that signature universality
does not transfer automatically to a linear log-signature readout and notes
empirical settings where signatures outperform log-signatures.

LogSig-SSM (Oury, Calvo Peiro, and Tanaka, 2026) uses multi-scale windowed
log-signatures as compressed input tokens for a selective SSM. LogSig-RNN
and neural-signature work are additional model-family prior art. These works
prevent any claim that log-signature sequence features or compression are
new. They do not, from the inspected formulations, establish complete-model
equivalence to this particular explicit PSD prefix kernel and linear
readout. The comparison is limited to the component and model equations
inspected, not a complete global prior-art search.

The strongest objections are:

1. E1's update is a standard depth-two BCH/log-signature identity.
2. The compact dimension follows from free-Lie algebra structure, not a new
   KSKBL theorem.
3. Positive definiteness is immediate from an explicit feature map.
4. A lower feature count may trade away useful symmetric second-order
   interactions and may not improve runtime on the target CPU.
5. Log-signature representations and their use in sequence models have
   direct prior art.

Accordingly, E1 is an attributed engineering adaptation, not a Distinct
Candidate originality finding. No mechanism is promoted to an original
KSKBL core.

## References

- Király, Franz J., and Harald Oberhauser. 2019. “Kernels for Sequentially
  Ordered Data.” *Journal of Machine Learning Research* 20(31): 1–45.
  [Paper](https://jmlr.org/papers/v20/16-314.html).
- Liao, Shujian, Terry Lyons, Weixin Yang, Kevin Schlegel, and Hao Ni. 2021.
  “Logsig-RNN: A Novel Network for Robust and Efficient Skeleton-Based Action
  Recognition.” *British Machine Vision Conference*.
  [Paper](https://www.bmvc2021-virtualconference.com/assets/papers/0724.pdf).
- Nygaard, Tobias. 2026. “pathsig: A GPU-Accelerated Library for Truncated
  and Projected Path Signatures.” arXiv:2602.24066v1.
  [Paper](https://arxiv.org/abs/2602.24066).
- Oury, Felix, Nicolas Calvo Peiro, and Reiko J. Tanaka. 2026.
  “LogSig-SSM: Time-Series Modelling with Multi-Scale Log-Signature
  Compression for State-Space Models.” arXiv:2610.05051v1.
  [Paper](https://arxiv.org/abs/2610.05051).

## Verification and experiment

The implementation was checked against the K13 reference. Tests verify the
depth-two tensor-log identity, exact reconstruction of K13's signature
levels, causal prefix updates, initialization, chunk composition and
associativity, masks, gradients, and positive-semidefinite Gram matrices.
The full repository suite reported 94 passed on Python 3.14.7 and PyTorch
2.15.0+cpu. Pyink, Pylint, and Mypy checks also passed; detailed commands and
environment are recorded in research/PHASE_STATUS.md.

A paired synthetic comparison used the same train/test split for K13 and E1
within each of five seeds. The task classified whether token 0 precedes
token 1 among all 20 length-five placements of two events and three repeated
filler tokens. Each run used 16 training and 4 held-out examples, Adam at
0.03, and 301 epochs. Both variants reached 1.0 train and test accuracy in
all five runs. K13 used 21 feature coordinates and 53 classifier parameters;
E1 used 11 feature coordinates and 33 parameters. These results show that
E1 retained performance on this small task. The finite task universe,
four-example test split, and repeated resampling do not establish broad
generalization. The experiment did not measure latency, memory bandwidth,
or energy, so the lower feature and parameter counts do not establish a
runtime benefit. Raw results and environment metadata are in
results/logsignature_ablation.json.

## Known limitations and open questions

- E1 is restricted to log-signature depth two in the proposed minimal
  implementation; higher-depth BCH and Lyndon-coordinate recurrences are not
  part of this record.
- The classifier is linear in \((1,a,b)\), so exact recoverability of the
  full signature state does not imply equal predictive capacity.
- Feature-width reduction does not guarantee lower wall-clock latency.
- The toy order task tests only one capability and is not evidence for
  natural-language or long-context learning.
- The current source screen is non-exhaustive and requires human review.
