# Causal embedding as prior art for recurrent history representations

## Status and scope

- **Screen date:** 2026-12-05.
- **Candidate status:** K0–K18 remain rejected. No K19 was opened or
  implemented.
- **Disposition:** adjacent, equation-level prior art for representing
  deterministic infinite input histories by causal recurrent states and for
  forecasting from pairs of successive states. The source does not define an
  operative positive-definite sequence kernel or a generic stochastic
  next-token learner.
- **Human review:** pending. This targeted screen does not establish global
  novelty or full-model equivalence to a KSKBL candidate.

## Source reviewed

G. Manjunath, A. de Clercq, and M. J. Steynberg, “Universal Set of
Observables for Forecasting Physical Systems Through Causal Embedding,”
*IEEE Transactions on Neural Networks and Learning Systems*, vol. 37, no. 5,
pp. 2391–2399 (2026), DOI
[`10.1109/TNNLS.2025.3632965`](https://doi.org/10.1109/TNNLS.2025.3632965).
The author-posted arXiv record is [arXiv:2105.10759](https://arxiv.org/abs/2105.10759).
The arXiv v4 HTML and the accepted IEEE article hosted by the University of
Pretoria repository were inspected, including the causal embedding theorem,
the RNN realization, and the forecasting construction. IEEE Xplore's article
page required JavaScript in this review; the DOI metadata and the accessible
accepted article supplied the publication identity and equation-level text.

## Mathematical mechanism

The paper studies a continuous driven system

\[
g:U\times X\to X,\qquad x_{t+1}=g(u_t,x_t),
\]

on nonempty compact metric input and state spaces. The unique solution
property (USP) gives a well-defined complete solution map. Under the theorem's
USP and state-input invertibility assumptions, the universal semi-conjugacy
\(h\) on left-infinite input histories obeys

\[
h(\sigma_v\overleftarrow{u})=g(v,h(\overleftarrow{u})).
\]

The concrete reservoir realization is

\[
x_{t+1}=(1-a)x_t+a\,\overline{\tanh}(Au_t+\alpha Bx_t),
\]

with componentwise \(\tanh\), invertible recurrent and input matrices under
the paper's SI-invertibility construction, and \(0<a\leq1\), \(\alpha>0\).
The paper gives \(\|\alpha B\|<1\) as a sufficient condition for USP in
this example. This equation is recorded for comparison only; no
implementation was copied.

The state-input (SI) invertibility condition requires, for every fixed state
\(x\), that \(u\mapsto g(u,x)\) be invertible. The paper forms the pair

\[
H_2(\overleftarrow{u})=
\bigl(h(r\overleftarrow{u}),h(\overleftarrow{u})\bigr),
\]

where \(r\) removes the latest input from the left-infinite history. Its
Causal Embedding Theorem shows a semi-conjugacy for the induced inverse-limit
dynamics; when the input dynamics \(T\) is a homeomorphism, this pair embeds
the history space in \(X\times X\). SI invertibility also makes the previous
input recoverable from two successive states. The authors realize the driven
map with a recurrent neural network and learn a map on state pairs for
forecasting the underlying deterministic system.

The paper distinguishes USP (unique solution property) from UAP (uniform
attraction property); they are not interchangeable names for a generic
stability condition. The theorem is conditional on its topological and
dynamical assumptions. It does not give a finite-bit memory bound, a
quantization-stability guarantee,
or a fixed numeric dimension for every compact metric state space. The
paper's concrete RNN realization uses a finite-dimensional state, but its
mathematical embedding result should not be read as a resource bound for
finite-precision hardware.

## Comparison with the KSKBL contract

- **Sequence representation:** direct prior art for causal recurrent
  representations of left-infinite histories and state-pair observables in
  the stated deterministic dynamical-system setting. Novelty claims about
  those broad properties are unavailable.
- **Keyless operation:** the displayed update is state recurrence, not a
  current-query lookup in a token-indexed historical key/value table. The
  invertible state pair recovers an input through the dynamics; that fact
  alone does not make it query-addressed token retrieval under the project's
  operational definition.
- **Kernel-based operation:** the source specifies no Mercer kernel, RKHS
  feature map, kernel Gram update, or kernel-dependent state transition or
  readout. A post-hoc Gram kernel on the RNN states would not change this
  classification.
- **Learning task:** the paper concerns deterministic dynamical systems,
  topological conjugacy, and forecasting from learned maps on state pairs.
  It is not a generic stochastic sequence or autoregressive token learner.
- **Equivalence:** no complete KSKBL candidate is currently admitted for an
  equation-by-equation comparison. This screen therefore establishes neither
  equivalence nor a distinct contribution for any K0–K18 candidate.

## Adversarial conclusion

This source blocks broad claims that KSKBL newly introduces causal
state-based representations of an infinite past, a universal recurrent
observable, or deterministic forecasting from a pair of consecutive latent
states. It does not by itself block a narrower kernel-dependent sequence
operator: the necessary kernel mechanism is absent from the source. Any such
candidate still needs its exact equations, finite-precision/resource
assumptions, and comparison with recurrent-kernel and state-space prior art.

No source code, data, figures, or reported results were copied or reproduced.
No tests or experiments were run. No originality claim is made.
