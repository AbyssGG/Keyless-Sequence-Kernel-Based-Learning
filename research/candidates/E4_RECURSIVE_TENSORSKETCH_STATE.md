# E4: recursively sketched third-level signature state

## Status

**Attributed adaptation; prior-art overlap confirmed; no originality claim.**
This note specifies a scoped state-allocation experiment. It does not admit a
new KSKBL core.

## Research question

Can a fixed TensorSketch of the third-level truncated path signature be
maintained recursively, while levels zero through two remain exact, so the
persistent third-level state uses \(R\) coordinates instead of \(d^3\)?

The target property is exact equality, up to floating-point error, between
the recursive compressed state and applying one fixed TensorSketch map to
the dense third-level signature after every prefix. The induced feature inner
product is an approximation to the dense signature kernel for a fixed random
map, not an exact preservation of that kernel.

## Definitions

Let \(x_t\in\mathbb{R}^d\) be a path increment and let \(S_t^{(m)}\) denote
the level-\(m\) signature tensor after prefix \(t\). The dense truncated
signature recurrence is

\[
S_t^{(m)}=\sum_{q=0}^{m}\frac{1}{q!}
S_{t-1}^{(m-q)}\otimes x_t^{\otimes q},
\qquad S_t^{(0)}=1.
\]

For each mode \(j\in\{1,2,3\}\), choose fixed CountSketch hashes
\(h_j:[d]\to[R]\) and signs \(s_j:[d]\to\{-1,+1\}\), independently across
modes. Define the third-order TensorSketch \(P:\mathbb{R}^{d^3}\to
\mathbb{R}^{R}\) by

\[
(P T)_r=\sum_{i,j,k=1}^{d}T_{ijk}s_1(i)s_2(j)s_3(k)
\mathbf{1}\{h_1(i)+h_2(j)+h_3(k)\equiv r\pmod R\}.
\]

For a rank-one tensor, this map is the circular convolution of the three
one-dimensional CountSketches. This is the standard TensorSketch identity.

## Derivation

Applying \(P\) to the ordinary depth-three Chen recurrence gives

\[
P S_t^{(3)}=P S_{t-1}^{(3)}
+P(S_{t-1}^{(2)}\otimes x_t)
+\frac{1}{2}P(S_{t-1}^{(1)}\otimes x_t\otimes x_t)
+\frac{1}{6}P(x_t\otimes x_t\otimes x_t).
\]

Linearity and the rank-one TensorSketch identity yield the computable update

\[
z_t=z_{t-1}
+\operatorname{CS}_{12}(S_{t-1}^{(2)})\star
 \operatorname{CS}_{3}(x_t)
+\frac{1}{2}\operatorname{CS}_{1}(S_{t-1}^{(1)})\star
 \operatorname{CS}_{2}(x_t)\star\operatorname{CS}_{3}(x_t)
+\frac{1}{6}\operatorname{CS}_{1}(x_t)\star
 \operatorname{CS}_{2}(x_t)\star\operatorname{CS}_{3}(x_t),
\]

where \(\star\) is circular convolution and
\(\operatorname{CS}_{12}\) hashes matrix coordinates using
\((h_1(i)+h_2(j))\bmod R\) and sign \(s_1(i)s_2(j)\). The lower states update
exactly:

\[
S_t^{(1)}=S_{t-1}^{(1)}+x_t,\qquad
S_t^{(2)}=S_{t-1}^{(2)}+S_{t-1}^{(1)}\otimes x_t+
\frac{1}{2}x_t\otimes x_t.
\]

By induction from the zero-path initialization \(z_0=0\), this recurrence
maintains \(z_t=P S_t^{(3)}\) for every prefix. This is an algebraic
consequence of the existing signature recurrence and TensorSketch; it is
not a new theorem.

For the induction step, assume \(z_{t-1}=P S_{t-1}^{(3)}\), substitute the
dense Chen update, and use linearity of \(P\). For each rank-one term,
the TensorSketch identity replaces projection of the tensor product with
the stated circular convolution. The resulting right-hand side is exactly
the implemented update for \(z_t\). The empty path has
\(S_0^{(3)}=0=z_0\), proving the invariant for every finite prefix.

For fixed \(P\), let
\(\phi_P(x)=(S^{(0)}(x),S^{(1)}(x),S^{(2)}(x),P S^{(3)}(x))\).
Then \(K_P(x,y)=\langle\phi_P(x),\phi_P(y)\rangle\) is PSD because every
finite Gram matrix is \(\Phi_P\Phi_P^\top\). This does not imply equality
with the unprojected signature kernel. Under independent zero-mean signs,
two distinct tensor coordinates have a zero expected sign product, while
an identical coordinate has sign product one and hash collision one.
Therefore \(\mathbb{E}\langle P a,P b\rangle=\langle a,b\rangle\); the
induced full feature-kernel estimate is unbiased for each fixed input pair.
These are inherited TensorSketch properties.

## Prior-art relationship

Tóth, Dela Cruz, and Oberhauser, *A User's Guide to KSig* (2025),
Section 3.5, equations 31–36, defines TensorSketch by circular convolution
of independent CountSketches and applies it recursively to signature
features. Equation 36 gives a recursive TensorSketch signature-feature
construction. This directly establishes the core mechanism used here.

The scoped project-specific delta is the state allocation: keep signature
levels zero, one, and two exact, and sketch only level three, while
maintaining that projected block online rather than materializing the dense
third-level state. This exact allocation was not found stated in the inspected
KSig section, but that limited search does not establish novelty. It remains
an attributed implementation and evaluation hypothesis pending wider review.

## Properties and resource accounting

- The compressed explicit feature is
  \((S^{(0)},S^{(1)},S^{(2)},P S^{(3)})\). For any fixed \(P\), its Gram
  matrix is positive semidefinite because it is an explicit feature map.
- Standard TensorSketch guarantees an unbiased estimate of the dense
  third-level inner product under its hash/sign assumptions. A finite map
  does not preserve the dense kernel exactly.
- Persistent state width changes from
  \(1+d+d^2+d^3\) to \(1+d+d^2+R\) per sequence.
- Updating the exact second level still costs \(O(d^2)\) arithmetic and
  storage. Sketching its matrix contribution costs \(O(d^2)\); FFT circular
  convolutions cost \(O(R\log R)\). The level-three update therefore avoids
  \(O(d^3)\) state work, but does not make the complete core \(O(d)\).
- The state-update forward cost is \(O(B(d^2+R\log R))\) per token, in
  addition to materializing the prefix feature. Across a length-\(N\) chunk,
  the corresponding update cost is \(O(BN(d^2+R\log R))\).
- The returned prefix-feature tensor occupies
  \(O(BN(1+d+d^2+R))\) coordinates. Eager autograd can also retain
  per-token state and FFT intermediates of \(O(BN(d^2+R))\) size; no
  checkpointing or custom backward is implemented here.
- The hash/sign map stores \(O(d)\) fixed metadata per module. The stated
  recurrent state-coordinate counts exclude this shared map.
- A Python autograd execution may retain per-token intermediate tensors.
  Smaller recurrent state alone does not establish reduced training
  activation memory, wall-clock latency, or energy use.
- Approximation quality depends on \(R\), the random map, and the task.

## Verification plan

1. Compare every recursive prefix against the dense signature recurrence
   followed by the same fixed TensorSketch map.
2. Compare input gradients through recursive and dense-projection paths.
3. Check causal prefix independence, chunk/state continuation, zero and
   single-token boundaries, fixed-map PSD, and state widths.
4. Keep the implementation experimental. Do not change the formal KSKBL
   core or claim a performance gain without measurement.

## Prototype and measured results

The experimental PyTorch implementation is in
experiments/synthetic/recursive_signature3_tensorsketch.py. Its state update
uses native scatter-add and FFT operations. The diagnostic tests compare the
same fixed projection applied after the dense recurrence.

The focused suite passed 9 tests; one CUDA device check was skipped because
CUDA was unavailable. Tests covered random prefixes at several path and
sketch dimensions, input-gradient agreement, chunk continuation, masked and
empty chunks, a fixed-map PSD Gram matrix, and state width.
The full repository suite reported 134 passed and 1 CUDA-dependent test
skipped.

The paired fixed-one-hot associative-recall experiment ran three mapping
splits with a frozen linear readout. Mean test accuracy was 0.872 for the
dense depth-three feature and 0.269, 0.345, 0.515, 0.583, and 0.788 for
\(R=32,64,128,256,512\), respectively. The dense state has 1,111
coordinates at \(d=10\). The compressed state has 143, 175, 239, 367, and
623 coordinates, reducing the coordinate count by 87.1%, 84.2%, 78.5%,
67.0%, and 43.9%. At \(R=512\), the frozen linear readout also used 2,496
trainable parameters instead of 4,448. The task has only 24 possible
bijections and three split seeds; it does not establish broad capability.

A local CPU core-forward pilot used one PyTorch thread, five warmups, and 25
timed calls per setting on an Intel Core Ultra 7 270K Plus. For batch sizes
1 and 8 and lengths 16 and 64, the median compressed-core times ranged from
1.3% to 26.0% below the dense reference's median. These measurements compare
this experimental implementation with the repository's direct dense
reference implementation; they do not compare optimized libraries or other
sequence architectures. They are machine- and shape-specific and do not
include training memory, accelerator execution, energy, or end-to-end model
latency.

An additional CPU scaling slice used batch size 1, length 64, path
dimensions 16, 24, and 32, and sketch widths 128 and 512. At R=128, dense
versus compressed state widths were 4,369 versus 401, 14,425 versus 729,
and 33,825 versus 1,185 coordinates. Median forward times were 8.60 versus
6.35 ms, 9.44 versus 6.61 ms, and 13.04 versus 6.72 ms, respectively. At
R=512, compressed state widths were 785, 1,113, and 1,569, with median
times of 6.70, 6.89, and 7.34 ms. Across the full pilot, measured median
reductions ranged from 1.3% to 48.5%. These larger-dimension results still
compare only with the repository's direct dense reference; the benchmark
does not isolate state-update time from prefix-output materialization.

A separate end-to-end trainable-embedding experiment used three fresh seeds
on the larger compositional recall task. The exact depth-three model reached
mean test accuracy 0.336. E4 reached 0.275, 0.295, and 0.318 at R=8, 16,
and 32. Each E4 condition was lower than the exact model on each paired
seed. At R=32, trainable parameters fell by 29.6% and mean accuracy fell by
1.79 percentage points. Training accuracy remained low, so these results
show gradient-flow and weak task-fit evidence, not strong recall. This task
uses a different construction from the fixed-one-hot diagnostic above and
must not be directly compared with it. The protocol, full table, and per-seed
records are in E4_TRAINABLE_ASSOCIATIVE_RECALL.md and
results/e4_trainable_associative_recall.json.

Raw metrics, environment details, Git revision, and source hashes are in
results/recursive_signature3_tensorsketch.json. The benchmark entry point is
experiments/synthetic/recursive_signature3_tensorsketch_benchmark.py.
These results show that the projected state can be maintained and that this
allocation has a measurable tradeoff in the tested setting. They do not
change the prior-art classification or establish an originality claim.

## Limitations and open questions

The implementation will use FFT-based convolution and may be slower than a
dense update for small \(d\) or small batches. The current proposal sketches
only level three; higher depths require a separately costed recurrence and
larger projection audit. Broader accuracy, numerical behavior outside the
tested double-precision cases, device support, mixed precision, training
activation memory, and latency outside the scoped CPU pilot remain
unmeasured. No accelerator test has run.

## Source

Csaba Tóth, Danilo Jr Dela Cruz, and Harald Oberhauser. “A User's Guide to
KSig: GPU-Accelerated Computation of the Signature Kernel.” arXiv:2501.07145,
2025. https://arxiv.org/abs/2501.07145.
