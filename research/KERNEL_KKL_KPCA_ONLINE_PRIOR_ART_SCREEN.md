# Online KKL-KPCA as causal kernel-state prior art

## Status and scope

- **Screen date:** 2026-12-05.
- **Candidate status:** K0–K18 remain rejected. No KSKBL candidate was
  opened, admitted, or implemented.
- **Source:** Wentao Tang, “Data-driven state observation for nonlinear
  systems based on online learning,” *AIChE Journal* 69(12), e18224 (2023),
  DOI [10.1002/aic.18224](https://doi.org/10.1002/aic.18224). The publisher
  record identifies the version of record as first published on 2023-08-28.
  The publisher abstract and the author's accessible 2023 preprint were
  inspected. The article reports that its simulation code is publicly
  available; the code was not audited or run.
- **Finding:** Direct mechanism-family prior art exists for a causal KKL
  observer state followed by an online, inference-time kernel-PCA map whose
  support dictionary is populated from the same observation stream. The
  broader family of keyless kernel state-space sequence models was already
  documented in `KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md`: Siyahjani et al.
  (2014) and Motiian et al. (2017) use finite latent linear dynamics, RKHS
  observation equations, online KPCA/state updates, and a kernel between
  modeled trajectories. Tang (2023) is a more specific KKL-to-online-KPCA
  state-observation construction, not the first kernelized causal sequence
  model.
  The operational Keyless classification is boundary-sensitive because
  each current observer state is kernel-compared with stored, stream-derived
  support states, while the read combines KPCA coefficients rather than
  retrieving the corresponding past observations as values. Record this as
  **Potential Overlap** for the Keyless boundary, not as a cleared Keyless
  precedent and not as proof of equivalence to a KSKBL candidate.
- **Human review:** Pending. This is a focused prior-art screen, not a global
  novelty determination.

## Source mechanism

The article's problem is state observation for nonlinear physical systems
from measured process outputs. For unavailable state labels, it first
simulates a known KKL observer driven by the measured output. In continuous
time the paper writes the transformed state dynamics as

\[
\dot z(t)=Az(t)+By(t),
\]

where the observer state has fixed dimension. At sampled times, the paper
applies online kernel principal component analysis (KPCA) to the evolving
\(z(t)\) trajectory. Its kernel is positive definite; the Gaussian example
is

\[
\kappa(z,z')=\exp\!\left(-\frac{\|z-z'\|^2}{2\sigma^2}\right).
\]

For a dictionary \(Z_N=(z^{(1)},\ldots,z^{(N)})\), a KPCA coordinate has the
form

\[
\pi_i(z)=\sum_{j=1}^{N}\alpha_{ij}\kappa(z,z^{(j)}).
\]

Thus the kernel is used at inference to transform the current causal
observer state. It is not only a training loss or a post-hoc similarity.
The source updates the dictionary online. With the current kernel vector
\(k(z)\) and Gram matrix \(G\), it computes

\[
\beta=G^{-1}k(z),\qquad
\varepsilon^2=\kappa(z,z)-k(z)^\top\beta.
\]

When \(\varepsilon^2>\nu\), it appends \(z\) to the dictionary and applies
a block inverse update to \(G^{-1}\). It then updates the component
coefficients by the paper's gradient-flow rule

\[
\alpha\leftarrow\alpha+\lambda(t)
  \bigl[\beta\pi^\top-\alpha U(\pi)\bigr],
\qquad
\lambda(t)=\frac{\lambda_0}{1+t/\tau_\lambda},
\]

where \(U(\pi)\) is the upper-triangular part specified in the paper.
The article attributes this online KPCA machinery to prior online-KPCA
work, including Honeine (2012), DOI
[10.1109/TPAMI.2011.270](https://doi.org/10.1109/TPAMI.2011.270). The
dictionary update is therefore not a new KSKBL mechanism.

## State, causality, and resource audit

At sample \(t\), the observer state \(z_t\) depends only on outputs through
time \(t\), and the KPCA dictionary and coefficients are updated from the
current sample. The described update is causal. It is an adaptive nonlinear
state-observation system; it is not a generic next-token learner and does
not specify a token prediction loss.

For a fixed observer dimension \(m\), \(r\) retained components, and current
dictionary size \(N\), the displayed equations imply the following naive
dense costs:

- KKL recurrence: \(O(m)\) per sample for the paper's sparse recurrence.
- Current kernel vector: \(O(Nm)\) work for a distance-based kernel.
- Dense novelty test with stored \(G^{-1}\): \(O(N^2)\) work.
- Dense inverse update on dictionary insertion: \(O(N^2)\) work and
  \(O(N^2)\) storage for \(G^{-1}\).
- Coefficient update: \(O(Nr^2)\) for a direct dense evaluation of the
  displayed matrix expression.
- Combined observer, dictionary, and coefficients: \(O(m+N^2+Nr)\)
  stored scalars, up to fixed-size auxiliary matrices.

These are equation-derived counts, not measured performance. For a Gaussian
kernel and \(0<\nu<2\), the novelty condition implies pairwise support
separation at least

\[
d_{\min}=\sqrt{-2\sigma^2\log(1-\nu/2)}.
\]

If the post-transient observer trajectory lies in a bounded subset of
\(\mathbb R^m\) with diameter \(D\), a Euclidean packing argument gives the
safe finite bound

\[
N\leq\left(1+\frac{2D}{d_{\min}}\right)^m.
\]

This audit bound is conditional on boundedness and a positive novelty
threshold. It is not a universal constant-memory guarantee: the bound
depends on the observer-state domain, dimension, bandwidth, and threshold,
and can become large as \(\nu\) decreases. The paper gives a rough packing
estimate; the expression above states the dimension-dependent volume bound
used in this screen. The article's reported finite, tunable complexity is a
theoretical statement under its assumptions, not a measured latency result.

## KSKBL relation and adversarial classification

Let \(\Psi(u)\) be the causal KKL state after observed prefix \(u\). The
composition

\[
K(u,v)=\kappa(\Psi(u),\Psi(v))
\]

is positive definite on finite sets of prefixes because it is the pullback
of a positive-definite state-space kernel. This pullback is an audit
derivation; the source presents the KKL state and KPCA map, not a general
sequence-kernel learning framework. The online KPCA read additionally uses
a data-dependent dictionary and evolving component coefficients, so it is
not equivalent to Tang's separate 2025 KKL-plus-kernel-ridge readout in
P195.

The exact online read compares the current \(z_t\) to stored
stream-derived \(z^{(j)}\) supports. That is a query-to-history-support
operation and must be exposed in any KSKBL computation graph. The output
weights are KPCA component coefficients, not the stored historical output
samples themselves. Therefore the available equations do not prove that it
retrieves past token contents in the sense excluded by the current project
definition. Conversely, because the support points are collected from the
active stream, this dictionary cannot be treated as an independent,
dataset-level learned basis without qualification. Under a stricter rule
that disallows query addressing of stream-derived supports, this operator
would fail the Keyless admission test. Human review must decide this exact
boundary before classifying the mechanism as Keyless.

The justified classifications are:

- **Substantial mechanism-family overlap:** causal observer-state encoding
  followed by an inference-time Mercer-kernel map that is adapted online.
- **Potential Overlap:** compliance with the project's stream-history
  Keyless boundary, because the read uses query-to-dictionary kernel
  comparisons against support states collected online.
- **Not established:** full-model equivalence to any K0–K18 candidate, a
  generic sequence-prediction capability, or any KSKBL learning advantage.
- **No originality conclusion:** this screen identifies a narrower design
  space but cannot certify any remaining candidate as original.

Related mechanisms help bound the result. Tang and Weeks' 2024 video-based
observer uses KKL dynamics followed by ordinary principal-component
reduction, not the online Mercer-kernel KPCA operator above (DOI
[10.1016/j.ifacol.2024.08.433](https://doi.org/10.1016/j.ifacol.2024.08.433)).
Woelk and Tang's controlled-system observer uses kernel canonical
correlation over past and future input/output windows (DOI
[10.1002/cjce.25403](https://doi.org/10.1002/cjce.25403)); its future window
does not establish a causal streaming operator. More broadly, Siyahjani et
al. (2014) and Motiian et al. (2017) already establish direct prior art for
causal kernel state-space sequence models, online KPCA/state updates, and
trajectory comparison kernels; see
`KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md`. Their latent-linear/RKHS
observation equations are a distinct model subfamily from Tang's KKL-state
map. These sources are related mechanisms, not complete-model equivalents
to one another or to an unspecified KSKBL candidate.

## Research decision

Do not open a new candidate by merely replacing the KKL observer with a
different causal recurrence, replacing KPCA with another kernel projection,
or adding token-prediction training to this construction. Such edits do not
by themselves establish a substantive mechanism difference. Any future
candidate must define its own history-domain kernel, causal state/update,
learning objective, Keyless memory semantics, and a falsifiable advantage
over online kernel feature maps and recurrent kernel learners.

No KSKBL source code, experiment, or test was produced or run for this
screen. Tang's reported simulations were not reproduced. No data, code, or
figures were copied. Human originality review remains pending.
