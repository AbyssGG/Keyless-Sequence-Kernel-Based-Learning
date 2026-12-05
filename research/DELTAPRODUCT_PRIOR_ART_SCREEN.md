# DeltaProduct prior-art screen

## Scope and sources

This targeted screen compares K17 with Siems, Carstensen, Zela, Hutter, Pontil, and
Grazzi, “DeltaProduct: Improving State-Tracking in Linear RNNs via Householder
Products,” *Advances in Neural Information Processing Systems 38* (NeurIPS 2025), DOI
[10.52202/085713-5141](https://doi.org/10.52202/085713-5141). The [official proceedings
record](https://papers.nips.cc/paper_files/paper/2025/hash/e1ea2520fbf9cd1600b287dde67e0a3c-Abstract-Conference.html)
and authors' [arXiv v7 full text](https://arxiv.org/html/2502.10297v7) were inspected.
Mhammedi et al.'s earlier orthogonal RNN paper was checked through its [PMLR
record](https://proceedings.mlr.press/v70/mhammedi17a.html).

## Mechanism and relation to K17

DeltaProduct generates normalized input-dependent vectors \(k_{i,j}\), values
\(v_{i,j}\), and strengths \(\beta_{i,j}\), then applies

\[
H_{i,j}=(I-\beta_{i,j}k_{i,j}k_{i,j}^{\top})H_{i,j-1}
        +\beta_{i,j}k_{i,j}v_{i,j}^{\top}.
\]

The per-token transition is a product of generalized Householder factors. For one factor
with zero additive write, one value column, and \(k_i\) equal to a normalized finite
kernel feature, the K17 state equation is exactly the same transition. K17's exact
infinite-RKHS form is an operator lift, not a bounded finite-state implementation.

Mhammedi et al. establish Householder products as an efficient parameterization of
orthogonal recurrent transitions. Their usual transition parameterization is not a
per-input transition, so this is geometric family prior art rather than complete K17
equivalence.

## Scope and classification

This is a restricted transition-family identity, not full-model equivalence.
DeltaProduct's full model includes multiple factors and associative writes, while K17
uses a single homogeneous state transform. The overlap covers K17's claimed
input-conditioned rank-one contraction/reflection, order sensitivity, and norm bound. A
finite feature map does not create a new transition family. The exact
infinite-dimensional version has no demonstrated task advantage or fixed-size state.

DeltaProduct's paper calls its factor directions keys. That label alone does not
determine whether the mechanism violates KSKBL's operational Keyless definition. K17's
finite feature state has no token-indexed key/value table or query-to-address read. This
screen classifies mathematical overlap, not the complete DeltaProduct model's Keyless
status.

## Review disposition

This screen supports rejecting K17 as a core candidate. It does not establish
DeltaProduct as a kernel method or as a complete KSKBL equivalent. No code, tests,
experiments, or performance results were copied or reproduced. Human review remains
pending.
