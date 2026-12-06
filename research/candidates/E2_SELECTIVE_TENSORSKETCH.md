# E2: Selective TensorSketch of the symmetric prefix term

## Status

Completed, scoped attributed adaptation check. E2 combines the standard
step-two signature/log-signature decomposition with the established
TensorSketch projection. Signature-kernel TensorSketching is direct prior
art. E2 is not recorded as a novel algorithm or a Distinct Candidate. The
tested project question was whether preserving the antisymmetric path-area
coordinates exactly gives a useful kernel-approximation and feature-budget
tradeoff when only the symmetric endpoint term is sketched. The tested
same-width comparison showed a dimension-dependent, non-monotonic result.
This is a scoped engineering signal that needs broader data checks, not an
originality or runtime result.

### Prior-art follow-up — 2026-12-06

Ghanem and Finkbeiner's *The Shape of a Program: Path Signatures for
Trace-to-Program Induction* (arXiv:2611.13005v1) explicitly uses the depth-two
signature/log-signature decomposition: the symmetric second-level term is
determined by the first-level increment, and the antisymmetric component is
Lévy area. Their Appendix A.2 reports that retaining the symmetric terms
changed accuracy little on three program-induction domains while using more
features. This establishes direct prior art for E2's component partition
and cautions that exact area preservation does not imply a general
feature-budget benefit. The paper does not use TensorSketch or the exact
hybrid feature map, so complete equation-level equivalence is not claimed.
E2 remains an attributed adaptation with Potential Overlap; its incremental
utility is unresolved. See
`research/SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md` and P220. The source
result was not reproduced.

Randomized-signature research separately establishes low-dimensional random
projections of signature-derived features and state-affine systems. In
orthogonal depth-two coordinates, E2 can be written as the block map
\(\operatorname{diag}(1,I_d,I_q,\mathrm{TS}_\omega)\) on
\((1,a,\sqrt2 b,\tfrac12\operatorname{vec}(aa^\top))\), where
\(q=d(d-1)/2\). Thus the exact-area / sketched-symmetric construction is a
specific structured linear projection of the ordinary signature feature
map. The cited randomized-signature papers do not state this exact block
map, so full formula-level equivalence is not established, but E2 does not
introduce random signature projection as a general mechanism. See the
expanded comparison in `research/SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md`.

## Targeted area and endpoint learning probe — 2026-12-06

To test whether the allocation has any task-specific value, a fixed-feature
teacher combined a normalized rank-one quadratic in the path endpoint with
a normalized log-signature area projection. Each of 30 paired seeds per path
dimension used 512 independent training paths and 2,048 independent test
paths of length 6. The compared widths matched exactly: E2 used
\(1+d+d(d-1)/2+R\) features, while the whole-level CountSketch used the same
total width by sketching the full second-level signature to
\(d(d-1)/2+R\) coordinates. The readout was a standardized linear ridge
classifier with fixed \(\alpha=1\). The endpoint-only and exact
log-signature conditions are component ablations; the full signature is the
uncompressed reference.

| Path dimension | Sketch width \(R\) | E2 test accuracy | Whole-level test accuracy | Paired accuracy delta, E2 minus whole-level | Nominal 95% paired t interval |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 4 | 0.8638 | 0.8062 | 0.0576 | [0.0284, 0.0867] |
| 2 | 8 | 0.8729 | 0.8382 | 0.0347 | [0.0111, 0.0583] |
| 2 | 16 | 0.8803 | 0.8644 | 0.0160 | [-0.0037, 0.0356] |
| 2 | 32 | 0.8765 | 0.8759 | 0.0007 | [-0.0133, 0.0146] |
| 4 | 4 | 0.8399 | 0.7490 | 0.0908 | [0.0683, 0.1134] |
| 4 | 8 | 0.8548 | 0.8002 | 0.0546 | [0.0328, 0.0763] |
| 4 | 16 | 0.8834 | 0.8069 | 0.0764 | [0.0490, 0.1038] |
| 4 | 32 | 0.8798 | 0.8597 | 0.0201 | [0.0020, 0.0382] |
| 8 | 4 | 0.7805 | 0.7060 | 0.0745 | [0.0635, 0.0856] |
| 8 | 8 | 0.7905 | 0.7194 | 0.0712 | [0.0616, 0.0807] |
| 8 | 16 | 0.8096 | 0.7338 | 0.0758 | [0.0649, 0.0868] |
| 8 | 32 | 0.8391 | 0.7462 | 0.0928 | [0.0788, 0.1069] |

The exact signature reached mean test accuracy 0.8859, 0.9036, and 0.8757
at dimensions 2, 4, and 8. Exact log-signature reached 0.8172, 0.7869, and
0.7712; the exact symmetric endpoint-only ablation reached 0.7332, 0.7256,
and 0.6942. In this deliberately aligned teacher task, E2 exceeded the
matched whole-level sketch at every tested setting, but the nominal paired
interval included zero at dimension 2 and widths 16 and 32. Intervals are
unadjusted across 12 comparisons. E2 did not outperform the exact full
signature reference. These results support only a task- and budget-specific
allocation hypothesis. They do not show general sequence-learning gains,
runtime savings, or originality. The raw per-seed metrics, environment, and
source hashes are in `results/area_endpoint_allocation.json`; the 10-seed
pilot is retained in `results/area_endpoint_allocation_pilot_10_seed.json`.

## Variable-length order-learning check — 2026-12-06

A preregistered follow-up used variable-length sequences of 8–24 tokens with
one A, one B, and random distractors. The label indicates whether A precedes
B. Every example was paired with its reversal, which has the same token
counts and the opposite label. Three seeds each used 2,048 training and
1,024 held-out sequences, with reversal pairs disjoint across splits. The
depth-two exact signature, exact log-signature, and E2 with sketch widths 4
and 8 were trained for 201 full-batch Adam epochs at learning rate 0.03.

All log-signature and E2 runs reached 1.0 held-out accuracy. The exact
signature condition averaged 0.9987, with one seed at 0.9961. E2 with R=4
used 11 feature coordinates and 39 trainable parameters, compared with 13
and 43 for the exact signature condition; both reached 1.0 in all three E2
runs. The established log-signature condition used only 7 features and 31
parameters and also reached 1.0. This is evidence that E2 can learn this
particular order-sensitive rule at a slightly smaller feature width than the
exact signature baseline. It does not show an advantage over the established
log-signature representation, a runtime benefit, or originality. See
`research/VARIABLE_LENGTH_ORDER_EXPERIMENT.md` and
`results/variable_length_order.json`.

The first attempt to execute the file by path failed with
`ModuleNotFoundError` before the experiment started. No data were produced
by that attempt. The successful invocation used the package module from the
repository root; P223 records this execution detail.

## Research question

E1 stores the step-two log-signature state exactly but omits the symmetric
quadratic coordinates of the full signature feature map. Full signature
features preserve these terms but use \(d^2\) second-level coordinates. Can
we keep the order-sensitive antisymmetric area exactly and approximate only
the symmetric rank-one term with a smaller causal feature map?

The falsifiable hypothesis was that, at a fixed output-feature budget, a
selective sketch could approximate the K13 prefix kernel while retaining more
of its order-sensitive area information than a sketch of the whole
second-level tensor. This is an engineering hypothesis, not an originality
claim. A budget sweep found a possible approximation tradeoff, but the
order-sensitive task check shows feasibility on one small finite sequence
task. Neither study measured actual execution cost or broad generalization.

## Mathematical derivation

Let each path increment be \(\Delta_t\in\mathbb{R}^d\). Let the depth-two
signature levels be \(S_t^{(1)}=a_t\) and \(S_t^{(2)}\). The standard
step-two log-signature has first level \(a_t\) and antisymmetric coordinates
\(b_{t,ij}\), with \(i<j\), updated by

\[
a_t=a_{t-1}+\Delta_t,
\qquad
b_{t,ij}=b_{t-1,ij}+
\frac12(a_{t-1,i}\Delta_{t,j}-a_{t-1,j}\Delta_{t,i}).
\]

Initialize each independent sequence with \(a_0=0\) and \(b_0=0\). A new
sequence resets both state components; a chunked sequence passes them to the
next chunk without reset.

Define the symmetric endpoint term

\[
Q(a)=\frac12 aa^\top,
\]

and let \(A(b)\) be the antisymmetric matrix whose \((i,j)\) entry is

\(b_{ij}\) for \(i<j\), and whose \((j,i)\) entry is \(-b_{ij}\). Then

\[
S_t^{(2)}=Q(a_t)+A(b_t).
\]

The two matrix subspaces are orthogonal in the Frobenius inner product.
Moreover,

\[
\langle Q(a),Q(c)\rangle_F=\frac14(a^\top c)^2,
\qquad
\langle A(b),A(e)\rangle_F=2\langle b,e\rangle.
\]

Thus K13's depth-two signature kernel between two prefixes is

\[
K_{13}(u,v)=1+a_u^\top a_v+2b_u^\top b_v+
\frac14(a_u^\top a_v)^2.
\]

For a sketch width (R), define independent CountSketch maps
\(\mathrm{CS}_1,\mathrm{CS}_2:\mathbb{R}^d\to\mathbb{R}^R\). Their
circular convolution implements the degree-two TensorSketch map

\[
\mathrm{TS}_\omega(a\otimes a)=
\mathrm{CS}_{1,\omega}(a)\star\mathrm{CS}_{2,\omega}(a).
\]

E2 emits the explicit prefix feature

\[
\psi_\omega(u)=
\left(1, a_u, \sqrt{2}\,b_u,
\frac12\mathrm{TS}_\omega(a_u\otimes a_u)\right).
\]

For every fixed sketch realization, the induced kernel

\[
K_{E2,\omega}(u,v)=1+a_u^\top a_v+2b_u^\top b_v+
\frac14\left\langle
\mathrm{TS}_\omega(a_u\otimes a_u),
\mathrm{TS}_\omega(a_v\otimes a_v)\right\rangle
\]

is positive semidefinite because it is an explicit Euclidean feature inner
product. Under the standard TensorSketch hash and sign assumptions, for
fixed prefixes independent of the sampled sketch,

\[
\mathbb{E}_\omega[K_{E2,\omega}(u,v)]=K_{13}(u,v).
\]

This equality is in expectation; an individual finite sketch does not equal
the K13 kernel. If token embeddings are trained using the sampled sketch,
the learned embedding depends on that sketch, so the fixed-input
unbiasedness statement alone does not imply an unbiased post-training model.

The recurrent state remains the exact E1 state \((a_t,b_t)\). The quadratic
sketch is computed from \(a_t\) when producing the current feature; it does
not use token-addressed storage or a query-conditioned historical read.

## KSKBL semantics for this attributed variant

The sequence consists of ordered token embeddings used as path increments,
optionally augmented with a clock coordinate. The core updates one causal
prefix state and emits its explicit feature vector. Here, Keyless means that
the model has no historical key/value table and no query-to-key retrieval;
it does not mean that the model has no learned token embedding. Kernel-Based
means that the feature inner product defines a positive-semidefinite kernel
on prefixes for fixed embedding and sketch parameters. Learning in the
classifier implementation trains the token embedding and class readout with
a standard supervised objective; the sampled sketch buffers stay fixed.
These definitions describe this implementation path and do not establish
that every planned KSKBL architecture property has been achieved.

In the classifier API, token IDs have shape \([B,N]\) and produce logits of
shape \([B,C]\). The core accepts floating increments of shape \([B,N,d]\),
returns prefix features of shape \([B,N,F]\), and carries state components
of shapes \([B,d]\) and \([B,q]\). Padding positions contribute zero
increments under the supplied length mask. A caller starts a fresh sequence
with zero state and passes the returned state when continuing a chunk.

## Properties and costs

For path dimension \(d\), the exact depth-two signature feature width is

\(1+d+d^2\). E1 uses \(1+d+d(d-1)/2\). E2 uses

\[
1+d+\frac{d(d-1)}2+R.
\]

Its persistent recurrent state has \(d+d(d-1)/2\) scalar coordinates,
excluding the implicit constant. The sketch hashes and signs are fixed,
non-trainable buffers and must be stored in the model state dictionary for
reproducible inference.

Let \(D\) be the token embedding width, \(c\in\{0,1\}\) indicate the
optional clock channel, \(d=D+c\), \(q=d(d-1)/2\), \(F=1+d+q+R\), and
\(C\) be the number of classes. For batch size \(B\), sequence length
\(N\), and \(L=1\) implemented core layer:

- Embedding lookup reads \(O(BND)\) values. It has no arithmetic cost
  comparable to a dense projection, but its table has \(VD\) parameters for
  vocabulary size \(V\).
- The exact step-two state update costs \(O(BNd^2)\) arithmetic.
- CountSketch plus FFT feature generation costs \(O(BN(d+R\log R))\).
- The classifier readout costs \(O(BCF)\).
- Total forward arithmetic is
  \(O(BN(D+d^2+R\log R+F)+BCF)\).
- Reverse-mode backward has the same asymptotic arithmetic order,
  \(O(BN(D+d^2+R\log R+F)+BCF)\), with implementation-dependent
  constants.
- Training step complexity is forward plus backward. Optimizer-update cost
  depends on the optimizer; a dense Adam step adds \(O(VD+CF)\) work and
  optimizer state at this parameter scale.
- Trainable parameter count is \(VD+C(F+1)\). The core has no trainable
  parameters; hash/sign arrays and pair indices are persistent buffers.
- The recurrent state has \(B(d+q)\) scalars. Stepwise inference can retain
  this state plus \(O(BR)\) feature temporaries. The current full-sequence
  implementation materializes prefix features and has \(O(BNF)\) output
  storage.
- Training activation storage is \(O(BN(D+d+q+R+F))\) before allocator and
  autograd overhead. The reference implementation does not use checkpointing.

The classifier currently has one core layer; an \(L\)-layer stack is not
implemented. Repeating the core would multiply the main arithmetic and
activation terms by \(L\), but parameter sharing, intermediate feature
dimensions, and runtime have not been specified or measured. The feature
projection uses PyTorch scatter operations and FFT, while the exact state
update loops over tokens in Python. The operation counts do not establish
lower latency; FFT, scatter, memory traffic, and Python overhead may dominate
at small dimensions. Only CPU execution has been tested, so accelerator and
mixed-precision support remain unverified.

## Adversarial prior-art review

The KSig paper by Tóth, Dela Cruz, and Oberhauser gives a TensorSketch
recurrence for projected signature features and combines independent
CountSketch maps by circular convolution. Random Fourier Signature Features
also derives tensor-projected signature features with approximation
guarantees. These works occupy the central sketching mechanism used by E2.
The closest comparison is a specialization of the existing sketching
framework, with the project-specific allocation that keeps the degree-two
Lie area exact and sketches only the symmetric endpoint term.

Weighted Signature Kernels establish prior work on reweighting signature
levels. Convolutional Signature and pathsig projections provide additional
prior art for reducing or selecting signature coordinates. None of these
citations is treated as evidence that E2 is original. The exact hybrid
allocation may be a restricted prior-art variant or a useful adaptation;
this screen is non-exhaustive and human review is pending.

## Scoped verification and results

Focused tests check the degree-two tensor sketch against an explicit hash of
the Kronecker product, per-realization positive semidefiniteness (PSD), state
and chunk equivalence, reproducible buffers, gradients, and input validation.
One exhaustive tiny-map test verifies the generic CountSketch variance
identity for the whole-level comparator. A separate exhaustive TensorSketch
test checks the published variance upper bound for E2's quadratic component.

Let \(x,y \in \mathbb{R}^{q}\) be fixed vectors, and let
\(h_i \sim \operatorname{Uniform}\{1,\ldots,m\}\) and independent
\(\sigma_i \sim \operatorname{Rademacher}\) define a CountSketch map. Its
inner-product estimate is

\[
\widehat{k}(x,y) = \langle CS_m(x), CS_m(y) \rangle
= x^\top y + \sum_{i<j} \sigma_i\sigma_j
\mathbf{1}_{\{h_i=h_j\}}(x_i y_j + x_j y_i).
\]

The diagonal terms equal \(x^\top y\). Each off-diagonal summand has zero
mean. In the squared sum, cross terms for distinct unordered coordinate pairs
have zero expectation because at least one independent sign appears once;
each remaining pair collides with probability \(1/m\). Therefore,

\[
\mathbb{E}[\widehat{k}(x,y)] = x^\top y, \qquad
\operatorname{Var}[\widehat{k}(x,y)] =
\frac{1}{m}\sum_{i<j}(x_i y_j + x_j y_i)^2.
\]

For a fixed set of \(n\) vectors, averaging this variance over all Gram
entries gives the expected squared Frobenius-normalized Gram error. The
experiment computes the square root of this expectation and compares it with
the root mean square of 40 sampled-map Gram RMSE values. Across the three
fixed path samples, the sampled-to-theoretical RMS ratios ranged from 0.887
to 1.242 at path dimension 2, 0.926 to 1.046 at dimension 4, and 0.971 to
1.024 at dimension 8. The wider dimension-2 range reflects finite map
sampling; this is a consistency diagnostic, not a new estimator guarantee.

Pham and Pagh give a variance bound for TensorSketch as a CountSketch of a
tensor product. Applying their degree-two result to E2's feature scaling
gives, for fixed endpoint vectors \(a,c\) independent of the sketch,

\[
\mathbb{E}\left[\frac14
\langle \mathrm{TS}(a\otimes a),\mathrm{TS}(c\otimes c)\rangle\right]
=\frac14(a^\top c)^2,
\]

\[
\operatorname{Var}\left[\frac14
\langle \mathrm{TS}(a\otimes a),\mathrm{TS}(c\otimes c)\rangle\right]
\leq \frac{(a^\top c)^4+\|a\|^4\|c\|^4}{16m},
\]

where \(m\) is the sketch width. The exact first-level and Lie-area terms
have no sketch variance, so this also bounds the variance of each fixed-input
E2 Gram entry. Averaging the right-hand side over the fixed prefix pairs
gives an upper bound on the expected squared normalized Gram error. This is
an inherited TensorSketch guarantee, not a new theoretical contribution.
Across the three 40-map sweeps, sampled E2 RMS divided by this RMS upper bound
ranged from 0.756 to 1.223, 0.859 to 1.260, and 0.960 to 1.203 at path
dimensions 2, 4, and 8, respectively. The sampled RMS exceeded the bound in
4, 10, and 12 of the 18 tested seed/budget conditions per dimension. This
does not contradict an upper bound on the expectation: a finite Monte Carlo
estimate of the RMS can exceed the RMS bound on its expected square.

The generic CountSketch variance identity above must not be substituted as
an exact TensorSketch variance identity. TensorSketch uses structured,
decomposable hashes and signs. Exhaustive enumeration at path dimension 2
and width 2 gives raw pair variance 804 for vectors \((1,-2)\) and
\((-0.5,3)\), while the naive flattened CountSketch formula gives 648. The
tests preserve this counterexample and separately verify that the
mean squared error over all enumerated tiny TensorSketch maps is below the
published bound. The experiment reports sampled RMS error relative to the
inherited bound; finite samples are diagnostics and do not replace the
theorem.

The approximation sweep used three fixed Gaussian path samples (seeds 8127,
2027, and 31415), each with 32 paths of length 6. It tested path dimensions
2, 4, and 8, with 40 sketch maps per path sample and feature budget. The
table reports the mean relative Gram RMSE over the three path-sample means;
the final column counts how many of the three samples favored E2.

| Path dim. | Feature width | E2 relative RMSE | Whole-level CountSketch relative RMSE | E2 lower on |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 6 | 0.885 | 0.733 | 0/3 |
| 2 | 8 | 0.524 | 0.612 | 3/3 |
| 2 | 12 | 0.275 | 0.294 | 2/3 |
| 2 | 20 | 0.181 | 0.241 | 3/3 |
| 2 | 36 | 0.114 | 0.113 | 2/3 |
| 2 | 68 | 0.076 | 0.057 | 0/3 |
| 4 | 13 | 1.300 | 0.886 | 0/3 |
| 4 | 15 | 0.925 | 0.791 | 0/3 |
| 4 | 19 | 0.678 | 0.645 | 1/3 |
| 4 | 27 | 0.464 | 0.517 | 3/3 |
| 4 | 43 | 0.295 | 0.389 | 3/3 |
| 4 | 75 | 0.194 | 0.260 | 3/3 |
| 8 | 39 | 1.722 | 0.691 | 0/3 |
| 8 | 41 | 1.193 | 0.687 | 0/3 |
| 8 | 45 | 0.852 | 0.645 | 0/3 |
| 8 | 53 | 0.589 | 0.576 | 1/3 |
| 8 | 69 | 0.411 | 0.492 | 3/3 |
| 8 | 101 | 0.288 | 0.402 | 3/3 |

The crossover depends on both path dimension and feature width. E2 was
uniformly lower across the three path samples at widths 27 and above for
dimension 4, and at widths 69 and 101 for dimension 8. Dimension 2 was
non-monotonic: E2 was lower at widths 8–20 on most samples, while the
whole-level sketch was lower at width 68 on all three. These results reject
a single universal budget threshold. They remain finite-sample evidence for
Gaussian paths and do not establish a uniform budget crossover or empirical
performance guarantee. E1's relative RMSE on the first dimension-8 path
sample was 0.8020. Each fixed feature map
is PSD by construction; that algebraic property does not depend on empirical
Gram eigenvalues.

A separate frozen-feature linear probe, run on the first path-seed artifact,
used 16 unique one-token paths with a label equal to the sign of the product
of two endpoint coordinates. Across
20 repeated stratified splits (12 training and 4 test examples each), E2 and
the equal-width full-level CountSketch both averaged 0.9875 test accuracy
(population SD 0.0545); K13 averaged 0.9750 (0.0750), and E1 averaged 0.3750
(0.2165). Repeated splits reuse the same 16-point finite universe. This is a
quadratic endpoint-interaction capability check, not an order-sensitive
sequence-learning or generalization result. It shows only that the sketched
quadratic term retained enough information for this tiny probe.

An end-to-end sequence classifier was also trained on the event-order task
used by the E1 comparison. The dataset contains all 20 permutations of
\((0,1,2,2,2)\), with label 1 when token 0 precedes token 1. Each of five
paired seeds used 16 training sequences and 4 held-out sequences. All four
conditions reached 1.0 train and test accuracy on every seed: K13 signature
features (21 features, 53 parameters), E1 log-signature (11, 33), E2 with
\(R=4\) (15, 41), and E2 with \(R=10\) (21, 53). Training used Adam at
0.03 for 301 full-batch epochs. Token embeddings and classifier weights were
trained end to end; E2's sketch map was fixed per run and used a seed offset
of 50000. The five held-out sets are different splits of the same 20
examples, so the repeated results do not demonstrate population-level
generalization. E2 matched the established baselines on this task but did
not improve accuracy. See
`results/selective_tensorsketch_sequence_order.json`.

The runs did not measure latency, memory bandwidth, energy, end-to-end
training cost, or learned embedding stability across maps. In particular,
fixed-input unbiasedness of TensorSketch does not establish unbiasedness
after model parameters adapt to a sampled sketch. No runtime, broad
performance, or originality claim follows. All runs used CPU execution with
one PyTorch thread; accelerator and mixed-precision behavior were not tested.
Results and source hashes are recorded in
`results/selective_tensorsketch.json`,
`results/selective_tensorsketch_seed_2027.json`, and
`results/selective_tensorsketch_seed_31415.json`.

## Known limitations

- TensorSketch and signature-feature compression are established methods.
- The approximation guarantee applies to fixed prefixes independent of the
  random sketch; end-to-end learned embeddings can adapt to the sketch.
- E2 retains \(O(d^2)\) exact antisymmetric state coordinates, so it does not
  remove the quadratic dependence on path dimension.
- The low-dimensional FFT path may be slower than exact arithmetic.
- The prior-art audit is scoped and requires human review.

## References

- Tóth, Csaba, Danilo Jr Dela Cruz, and Harald Oberhauser. 2025. “A User's
  Guide to KSig: GPU-Accelerated Computation of the Signature Kernel.”
  arXiv:2501.07145v2. [Paper](https://arxiv.org/abs/2501.07145).
- Tóth, Csaba, Harald Oberhauser, and Zoltán Szabó. 2025. “Random Fourier
  Signature Features.” *SIAM Journal on Mathematics of Data Science* 7(1),
  329–354. [DOI](https://doi.org/10.1137/23M1620478).
- Cass, Thomas, Terry Lyons, and Xingcheng Xu. 2024. “Weighted Signature
  Kernels.” *Annals of Applied Probability* 34(1A), 585–626.
  [DOI](https://doi.org/10.1214/23-AAP1973).
- Min, Ming, and Tomoyuki Ichiba. 2023. “Convolutional Signature for
  Sequential Data.” *Digital Finance* 5, 3–28.
  [DOI](https://doi.org/10.1007/s42521-022-00049-7).
- Charikar, Moses, Kevin C. Chen, and Martin Farach-Colton. 2002. “Finding
  Frequent Items in Data Streams.” *ICALP 2002*, Lecture Notes in Computer
  Science 2380, 693–703. [DOI](https://doi.org/10.1007/3-540-45465-9_59).
- Pham, Ninh Dang, and Rasmus Pagh. 2013. “Fast and Scalable Polynomial
  Kernels via Explicit Feature Maps.” *KDD 2013*, 239–247.
  [DOI](https://doi.org/10.1145/2487575.2487591).
- Anonymous authors. 2022. “Randomized Signature Layers for Signal
  Extraction in Time Series Data.” ICLR 2022 submission, anonymized official
  OpenReview manuscript. [PDF](https://openreview.net/pdf/75b4c6689df2e158b4470f48a13f943aadbb9af8.pdf).
- Compagnoni, Enea Monzio, Anna Scampicchio, Luca Biggio, Antonio Orvieto,
  Thomas Hofmann, and Josef Teichmann. 2023. “On the Effectiveness of
  Randomized Signatures as Reservoir for Learning Rough Dynamics.” *IEEE
  IJCNN 2023*. [arXiv:2201.00384v3](https://arxiv.org/abs/2201.00384).
