# Kernel occupation readout screen

## Source and access

Yuto Inui, Masahiro Ikeda, Takuya Konishi, and Yoshinobu Kawahara,
“Kernel Occupation Readout for Oscillatory Recurrent Neural Networks,”
Proceedings of the 40th Annual Conference of the Japanese Society for
Artificial Intelligence (2026), session 4M4-GS-2e-03,
[DOI 10.11517/pjsai.JSAI2026.0_4M4GS2e03](https://doi.org/10.11517/pjsai.JSAI2026.0_4M4GS2e03).
The official four-page J-STAGE proceedings paper was inspected for the
occupation-measure definition, kernel mean embedding, random Fourier feature
implementation, complexity discussion, and reported evaluation. The paper's
experiments were not reproduced.

This screen tests whether a kernel embedding of recurrent hidden trajectories
could be treated as an unoccupied Keyless Sequence Kernel-Based Learning
(KSKBL) core.

## Mathematical mechanism

For a recurrent model with hidden states \(h_1,\ldots,h_T\in\mathcal{S}\),
the paper defines the empirical occupation measure
\[
\rho_T=\frac{1}{T}\sum_{t=1}^{T}\delta_{h_t}.
\]
Given a positive-definite kernel \(k\) and its feature map
\(\phi:\mathcal{S}\to\mathcal{H}\), the kernel mean embedding (KME) is
\[
\mu_T=\mathbb{E}_{h\sim\rho_T}[\phi(h)]
      =\frac{1}{T}\sum_{t=1}^{T}\phi(h_t).
\]
The model applies a learned linear classifier to \(\mu_T\). The paper uses
random Fourier features (RFF) to approximate a Gaussian kernel:
\[
\widetilde{\phi}(h)=\frac{1}{\sqrt{M}}
  [\cos(W_{\mathrm{rff}}h);\sin(W_{\mathrm{rff}}h)]\in\mathbb{R}^{2M},
\qquad
\widetilde{\mu}_T=\frac{1}{T}\sum_{t=1}^{T}\widetilde{\phi}(h_t).
\]
The random projection is fixed after initialization; the recurrent network
and linear classifier can be trained end to end. The exact sequence kernel
between two hidden trajectories is
\[
K_{\mathrm{occ}}(h_{1:T},h'_{1:S})
=\langle\mu_T,\mu'_S\rangle_{\mathcal H}
=\frac{1}{TS}\sum_{t=1}^{T}\sum_{s=1}^{S}k(h_t,h'_s).
\]
It is positive semidefinite because it is the inner product of the two
occupation-measure embeddings.

## Order and state properties

For every permutation \(\pi\) of \(\{1,\ldots,T\}\),
\[
\rho_T(h_{\pi(1)},\ldots,h_{\pi(T)})=\rho_T(h_1,\ldots,h_T),
\qquad
\widetilde{\mu}_T(h_{\pi(1)},\ldots,h_{\pi(T)})
=\widetilde{\mu}_T(h_1,\ldots,h_T).
\]
Thus the KOR readout retains the multiset of hidden states, not their order
within that multiset. For example, the hidden-state lists \((a,b)\) and
\((b,a)\) produce identical exact and RFF readouts for every fixed kernel or
RFF map. This does not imply that the complete recurrent classifier is
permutation invariant to its input tokens: the recurrent dynamics may encode
input order into the states. It means only that the readout itself cannot
separate two trajectories with the same empirical hidden-state measure.

The RFF representation can be accumulated online as a sum and a count, with
\(2M\) feature values independent of \(T\) for fixed \(M\). This is an
algebraic consequence of the empirical mean, not a new update rule. The exact
training Gram matrix in the paper uses pairwise trajectory comparisons and
requires quadratic storage in the number of training sequences; each pairwise
entry contains a double sum over sequence positions. RFF avoids constructing
that matrix. From the displayed feature map, its per-token feature work is
\(O(Md_h)\) for hidden dimension \(d_h\), with an \(O(M)\) accumulated
readout state. These operation counts do not include the recurrent network,
backward pass, or hardware-specific runtime.

## Relation to KSKBL

- **Kernel:** The method explicitly applies a positive-definite state-space
  kernel to the empirical distribution of recurrent hidden states. Its KME
  is a sequence-level feature and its linear classifier is kernel-equivalent
  under the chosen representation.
- **Keyless:** The readout averages state features and does not use a current
  query to retrieve token-indexed past values. It is compatible with the
  repository's operational Keyless criterion.
- **Task and operator:** The paper studies whole-sequence classification
  with oscillatory recurrent networks. KOR replaces a final-state or mean
  readout; it does not specify a causal next-token learning objective or a
  new recurrent state-transition operator.
- **Overlap boundary:** This is direct prior art for kernel mean embeddings
  of recurrent trajectories, finite RFF occupation features, and phase-robust
  sequence-classification readouts. It is not complete-model equivalence to
  KSKBL, K10, or any unspecified KSKBL candidate. A streaming implementation
  of the empirical mean would not make the underlying readout mechanism new.
- **Order limitation:** The occupation embedding discards the order of hidden
  states. A future order-sensitive KSKBL mechanism must state what order
  information remains in its state and compare its kernel and update against
  signature features, selective state-space models, and recurrent kernel
  machines.

## Adversarial conclusion

Do not claim novelty from applying a characteristic kernel, Gaussian RFF, or
a recurrent average to the empirical distribution of hidden states. Those
components and their sequence-classification use are present in KOR. A
causal prefix version would require a separately specified sequence-learning
problem and an order-sensitive kernel-dependent operator; merely exposing
the running KME at each prefix would be the standard partial-sum recurrence
of the same established readout. No KSKBL candidate was opened, and no
originality conclusion was assigned to an unspecified complete architecture.

The paper reports tests on six sequence-classification benchmarks and three
oscillatory recurrent architectures. Its phase-shift robustness evaluation
uses one architecture and one dataset. These are source-reported results only;
they were not reproduced here. No code, data, figures, or result values were
copied.
