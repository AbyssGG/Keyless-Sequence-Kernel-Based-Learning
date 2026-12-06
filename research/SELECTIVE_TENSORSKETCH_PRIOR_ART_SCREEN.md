# Selective TensorSketch prior-art screen

## Scope

This screen reviews E2's use of TensorSketch for the symmetric
rank-one term of the depth-two signature while retaining its
antisymmetric log-signature coordinates exactly. It is an equation-level,
scoped comparison, not an exhaustive novelty assessment.

## Direct prior art

### KSig TensorSketch signature features

Tóth, Dela Cruz, and Oberhauser describe TensorSketch as combining
independent CountSketches of tensor factors by circular convolution. Their
paper gives a recursive TensorSketch feature map for signature features and
reports sequence-linear feature computation. This is direct prior art for
the sketch construction and its use in signature-based sequence learning.
E2's formula is a degree-two, identity-static-feature specialization in the
symmetric endpoint component; it does not introduce TensorSketch or its
signature recurrence.

Source: [A User's Guide to KSig, arXiv:2501.07145v2](https://arxiv.org/abs/2501.07145).

### TensorSketch variance analysis

Pham and Pagh introduce TensorSketch as a CountSketch of tensor-product
features and prove unbiasedness and a degree-dependent variance upper bound.
For degree two, E2 inherits their bound after scaling each sketch feature by
one half. The exact generic CountSketch variance identity does not transfer
unchanged to TensorSketch's structured hash and sign maps: an exhaustive
two-dimensional counterexample gives raw variance 804, while naive
flattening gives 648. E2's variance bound is therefore attributed prior
theory; the project contribution is only to specialize and verify its use in
this feature partition.

Charikar, Chen, and Farach-Colton introduced the CountSketch data structure.
The exact CountSketch variance identity used for the whole-level comparator
is derived directly and checked by exhaustive enumeration in this
repository.

Sources: [Pham and Pagh, KDD 2013](https://doi.org/10.1145/2487575.2487591),
[Charikar, Chen, and Farach-Colton, ICALP 2002](https://doi.org/10.1007/3-540-45465-9_59).

### Random Fourier Signature Features

Tóth, Oberhauser, and Szabó develop random Fourier signature features and
tensor-projection variants, including tensor random projections. The paper
provides approximation and concentration analysis for its stated feature
maps. This is direct prior art for compressed signature-kernel features.
E2 uses the same general random-projection principle, but its proposed
feature partition keeps the second-level Lie-area contribution unsketched.

Source: [Random Fourier Signature Features, SIAM Journal on Mathematics of Data Science](https://doi.org/10.1137/23M1620478).

### Weighted Signature Kernels

Cass, Lyons, and Xu define weighted signature kernels through degree-wise
weight functions and provide computational representations and applications.
This is prior art for level reweighting. E2 does not learn degree weights;
its approximation question concerns selective projection of a part of the
degree-two feature tensor.

Source: [Weighted Signature Kernels, Annals of Applied Probability](https://doi.org/10.1214/23-AAP1973).

## Adjacent compression prior art

Min and Ichiba's Convolutional Signature uses data-dependent convolutional
maps to reduce signature feature counts. Nygaard's pathsig supports
projected-signature coordinates and differentiable PyTorch computation.
These methods reinforce that dimensionality reduction and projection of
signature features are established research directions. They are not
equation-level equivalents to E2's tested exact-area/sketched-symmetric
feature partition based on the sources inspected here.

Sources: [Convolutional Signature](https://doi.org/10.1007/s42521-022-00049-7),
[pathsig](https://arxiv.org/abs/2602.24066).

### Randomized signatures and projected signature features

The OpenReview ICLR 2022 submission *Randomized Signature Layers for Signal
Extraction in Time Series Data* is direct prior art for compressed
signature-derived sequence features. Its full manuscript defines a
low-dimensional state driven by random vector fields,
\(dZ_t=\sum_i\sigma(A_iZ_t+b_i)\,dX_t^i\), and presents this as a random
projection of the truncated signature with a linear downstream readout. It
also evaluates time-series classification. The manuscript's projection
family is broader than TensorSketch and overlaps E2 at the level of
compressing signature features; it does not specify E2's exact map that
leaves first-level and area coordinates as identity blocks and TensorSketches
only the symmetric depth-two block. The OpenReview PDF is anonymized, so its
author/version relationship to arXiv:2201.00384 is not asserted here; the two
records are treated as related prior art, not independent confirmation.

Source: [Randomized Signature Layers for Signal Extraction in Time Series
Data, ICLR 2022 submission, official OpenReview PDF](https://openreview.net/pdf/75b4c6689df2e158b4470f48a13f943aadbb9af8.pdf).

Cuchiero et al. construct lower-dimensional randomized reservoir systems by
Johnson–Lindenstrauss projection of signature state-affine systems and give
error-controlled approximation results. Compagnoni et al. describe the
Randomized Signature as a low-dimensional random projection of truncated
signature features, with a recurrent controlled-differential-equation
realization and sequence-learning experiments. These are direct prior art
for random low-dimensional signature representations and make the broad
idea of compressing signature features unsuitable as an E2 contribution.

At the feature-map level, E2 itself is a block-structured linear projection
of the standard depth-two signature components. In orthogonal coordinates

\[
\phi_{\mathrm{sig}}(X)=
\left(1, a, \sqrt{2}\,b, \frac12\operatorname{vec}(aa^\top)\right),
\]

its output is

\[
\phi_{E2,\omega}(X)=
\operatorname{diag}(1,I_d,I_q,\mathrm{TS}_\omega)
\phi_{\mathrm{sig}}(X),
\qquad q=d(d-1)/2.
\]

These orthogonal coordinates preserve the K13 Frobenius feature inner
product: the skew matrix for the area coordinates contains each scalar
coordinate twice with opposite sign, so its squared norm is
\(2\|b\|_2^2\), represented by the scaled vector \(\sqrt2 b\).

Thus E2 applies the identity on level zero, level one, and area coordinates,
and applies the inherited TensorSketch linear map only to the symmetric
rank-one block. This is a precise specialization within the established
projected-signature feature family. The inspected randomized-signature
papers do not state this exact TensorSketch / identity block map or compare
this allocation, so they do not establish complete formula-level
equivalence to E2. E2's allocation remains a task-specific adaptation under
Potential Overlap, not a new projection principle.

Sources: [Cuchiero et al., *Discrete-time signatures and randomness in
reservoir computing*, IEEE TNNLS (2022 issue)](https://doi.org/10.1109/TNNLS.2021.3076777),
[Cuchiero et al., *Expressive Power of Randomized Signature* (NeurIPS 2021
DLDE workshop)](https://openreview.net/forum?id=KWWFPULvmVw), and
[Compagnoni et al., *On the effectiveness of Randomized Signatures as
Reservoir for Learning Rough Dynamics*, arXiv:2201.00384v3
(2023)](https://arxiv.org/abs/2201.00384).

### Path-signature and log-signature decomposition in trace learning

Ghanem and Finkbeiner use path log-signatures to encode execution traces for
program induction. Their depth-two appendix states that the symmetric part
of the second signature level is the shuffle-determined term
\(\frac12 X^{(1)}\otimes X^{(1)}\), while the antisymmetric part is Lévy
area. They compare depth-two signature and log-signature encoders and report
little accuracy difference on their three program-induction domains, while
the log-signature representation uses fewer features. This is direct prior
art for the decomposition E2 relies on and relevant evidence against assuming
that retaining the symmetric coordinates is always worth their cost.

The inspected paper does not describe TensorSketch, a kernel approximation,
or E2's exact-area / sketched-endpoint hybrid feature map. This narrows the
known overlap but does not establish that the hybrid allocation is novel or
useful. E2's remaining research question must be framed as a task- and
budget-specific engineering hypothesis: whether exact area coordinates
justify their feature cost when the endpoint term is sketched. The paper's
experiments concern trace-to-program induction and do not answer that
question for general causal sequence prediction.

Source: Ghanem and Finkbeiner (2026), *The Shape of a Program: Path
Signatures for Trace-to-Program Induction*, arXiv:2611.13005v1
(2026-11-08), https://arxiv.org/abs/2611.13005. The official HTML text,
including Sections 3 and 4 and Appendix A.2, was inspected on 2026-12-06.

## E2 equation-level relation

At depth two, write \(S^{(2)}=Q(a)+A(b)\), where
\(Q(a)=\frac12aa^\top\) is symmetric and \(A(b)\) is antisymmetric.
For the Frobenius inner product, the two components are orthogonal,

\[
\langle S^{(2)}_u,S^{(2)}_v\rangle_F
=\frac14(a_u^\top a_v)^2+2b_u^\top b_v.
\]

TensorSketch approximates the first dot product after lifting
\(a\mapsto a\otimes a\). E2 keeps \(2b_u^\top b_v\) exact and sketches only
that lifted symmetric term. The exact area partition is the project-specific
tested allocation;
the random tensor projection itself is inherited.

## Adversarial conclusion

The sketch mechanism and its signature-kernel application are established
prior art. E2 is best treated as an attributed specialization or adaptation
with a project-specific empirical question, not as a new TensorSketch
algorithm. The source search did not establish global novelty for the exact
hybrid feature partition. Three fixed Gaussian path samples and dimensions
2, 4, and 8 showed non-monotonic, dimension-dependent budget crossovers.
This preliminary result is limited to sequence length 6 and Gaussian paths.
A separate five-seed
end-to-end event-order task reached 1.0 accuracy for K13, E1, and both E2
widths on four examples per seed from a fixed 20-sequence universe; it shows
feasibility, not a model-quality advantage. Status: Potential Overlap; human
review pending. See the four `results/selective_tensorsketch*.json` files.

The cited source equations were inspected on 2026-12-06: KSig Sections 3.4–
3.6, Random Fourier Signature Features Sections 1 and 3, and the Weighted
Signature Kernels feature-space and weighting construction. No third-party
code, data, figures, weights, or reported results were copied or reproduced.

## Targeted learning probe

An additional fixed-feature experiment tested a teacher with both a
standardized rank-one endpoint quadratic and a standardized path-area term.
Across 30 paired seeds at each of dimensions 2, 4, and 8, E2's mean test
accuracy exceeded that of an equal-width whole-level CountSketch in every
tested budget. The nominal paired intervals overlap zero for dimension 2 at
sketch widths 16 and 32; there was no multiplicity adjustment. Exact full
signature features had the highest mean accuracy. Because the teacher was
deliberately aligned with E2's exact-area / sketched-endpoint allocation, this
supports only a narrow engineering hypothesis and does not establish
general-purpose utility or originality. Full per-seed metrics and metadata
are recorded in `results/area_endpoint_allocation.json` and analyzed in
`research/E2_AREA_ENDPOINT_ALLOCATION.md`.

On 2026-12-06, the official arXiv full text for arXiv:2010.14615v1 was
inspected through its projection construction and Johnson–Lindenstrauss
reduction sections. The OpenReview workshop PDF for *Expressive Power of
Randomized Signature*, the anonymized ICLR 2022 submission *Randomized
Signature Layers for Signal Extraction in Time Series Data*, and the
official arXiv HTML for arXiv:2201.00384v3 were also inspected. The reported
approximation and learning results were not independently reproduced.
