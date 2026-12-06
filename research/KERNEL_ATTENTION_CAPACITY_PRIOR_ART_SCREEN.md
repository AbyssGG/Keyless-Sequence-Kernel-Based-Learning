# Kernel-attention capacity prior-art screen

## Review status

This screen records two recent primary sources on the capacity and feature
geometry of kernelized linear attention. It is a scoped prior-art review, not
a complete originality assessment of either paper and not a KSKBL candidate.
The official arXiv abstracts and full texts were inspected on 2026-12-06.
No code, data, figures, model weights, or reported results were copied or
reproduced.

## Sources

Vicente Opazo, [“Three Tokens Force Exponential Feature Rank in Nonnegative
Kernel Attention”](https://arxiv.org/abs/2608.11427), arXiv:2608.11427v2,
revised 2026-09-29. The official v2 full text was inspected.

Ayoub Ghriss and Sourav Chakraborty, [“Kernelized Linear Attention: Breaking
the Capacity Wall with Symmetric Cones”](https://arxiv.org/abs/2607.17419),
arXiv:2607.17419v1, submitted 2026-07-19. The official full HTML was
inspected.

## Research question

What do recent results establish about the capacity cost and feature
geometries of kernelized query–key attention, and which of those results
apply to a causal sequence operator that does not retrieve historical
values through query-to-key matching?

## Nonnegative kernel-attention lower bound

Opazo studies minimum-inner-product retrieval over Boolean \(m\)-bit tokens.
For a single normalized attention head with nonnegative kernel entries,
finite-dimensional tokenwise values, a query-dependent affine readout, and
positive denominators, rank one suffices through length two. For error
strictly below \(1/2\) on every exact three-token input, the required feature
rank grows as \(2^{\Omega(m)}\); an explicit exact feature construction gives
the matching exponential scale. The proof cancels unknown token values with
a three-input identity, uses nonnegativity to force score ratios, and turns
those ratios into a rank lower bound through a constant-weight code. The
paper extends its result to a fixed number of heads, position-dependent
token maps, and a final causal query under its stated model assumptions.

The paper also distinguishes real-valued sketch width from finite-bit
communication. It gives an unrestricted exact-real scalar construction for
each finite length and separately proves a finite-alphabet communication
lower bound. Therefore a rank bound for the normalized nonnegative attention
model is not a general lower bound for arbitrary recurrent states or exact-
real encodings. The architecture class, decoding operations, numerical
precision, and task assumptions are material.

This result and K2 are both capacity statements, but their resource measures
are different. K2 bounds the number of deterministic encoder states needed
to distinguish a \(2\epsilon\)-separated family of fixed-horizon predictive
laws under worst-case total variation error. Opazo bounds feature rank for a
specified normalized, nonnegative attention computation on a minimum-inner-
product task. Neither bound implies the other without a reduction connecting
attention feature rank, predictive-law separation, state representation, and
the precision and decoder assumptions. See
research/candidates/K2/RESOURCE_BOUND.md.

## Symmetric-cone kernel attention

Ghriss and Chakraborty introduce Kernelized Linear Attention Activations
(KATA). Under self-dual-cone, isometric-invariance, and homogeneity
assumptions, they classify feature geometries and study spherical packing
for associative recall. Their core causal linear-attention equations use

\[
S_t=\sum_{i\le t}\psi(k_i)v_i^\top,\qquad
Z_t=\sum_{i\le t}\psi(k_i),\qquad
z_t=\frac{\psi(q_t)^\top S_t}{\psi(q_t)^\top Z_t}.
\]

With a shared feature map, the score
\(\langle\psi(q),\psi(k)\rangle\) is a positive-semidefinite kernel on
the token-feature domain; the paper constrains its image to a nonnegative
symmetric cone. The state stores key-feature/value associations, and the
current query contracts against that state. The cone-based PSD lift and
denominator gate therefore do not remove query-to-key retrieval. This is
prior art for kernelized attention geometry and associative-capacity
analysis, not a Keyless complete-prefix sequence operator.

The paper reports fused Triton implementations and H100 throughput and model
results. Those are source-reported results and were not reproduced in this
repository. The reported asymptotic costs assume fixed feature widths; the
state width and feature construction remain relevant to total cost.

## Adversarial comparison with KSKBL

Both sources materially narrow broad claims about learning a kernel feature
map, finite-feature attention capacity, or improving associative recall by
altering query/key feature geometry. KATA's token-pair kernel is not itself
a kernel on ordered prefixes. Its recurrent state remains content-addressed
by the current query, so it fails the project's operational Keyless
criterion. Opazo's lower bound concerns a specific normalized, nonnegative
attention model. It does not show that all keyless recurrent learners, all
sequence kernels, or all finite-state systems need exponential state.

Consequently, these sources neither establish equivalence to K0–K18 nor
create a KSKBL research gap by exclusion. A future candidate must define its
complete causal read/write computation, the domain and role of its sequence
kernel, its numerical-state model, and a task capability beyond both
query-addressed kernel attention and the previously screened predictive-
state and recurrent-kernel families.

## Disposition

Classification: direct prior art for normalized nonnegative kernel-attention
capacity bounds and symmetric-cone kernelized linear attention; adjacent
only to KSKBL's strict Keyless sequence-kernel core. This review does not
judge either source's overall originality, reproduce its experiments, or
claim full-model equivalence. No KSKBL candidate is admitted. Human review is
pending. See P213, P214, and `MINMAX_RNC_PRIOR_ART_SCREEN.md` for a separate
address-free recurrent-model boundary.
