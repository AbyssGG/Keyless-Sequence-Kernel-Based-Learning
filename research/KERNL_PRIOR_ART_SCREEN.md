# KeRNL temporal eligibility screen

## Status

This is a targeted equation-level screen of Kernel RNN Learning (KeRNL). It
distinguishes an eligibility-trace filter used to approximate recurrent
gradients from a positive-definite sequence kernel used by a model's
inference-time operator. This is not a KSKBL candidate or an originality
certification. No candidate is compared at complete-model level.

## Sources and scope

Christopher Roth, Ingmar Kanitscheider, and Ila Fiete, “Kernel RNN Learning
(KeRNL),” International Conference on Learning Representations (ICLR), 2019.
The [author-hosted conference manuscript](https://openreview.net/pdf?id=ryGfnoC5KQ)
was inspected, including its learning equations, algorithm, experiments, and
appendix. The later review by Owen Marschall, Kyunghyun Cho, and Cristina
Savin, [“A Unified Framework of Online Learning Algorithms for Training
Recurrent Neural Networks”](https://jmlr.org/papers/volume21/19-562/19-562.pdf),
*Journal of Machine Learning Research* 21 (2020), was checked for its
equation-level interpretation and complexity classification of KeRNL.

## Mechanism

KeRNL leaves the forward recurrent model as an ordinary RNN. It approximates
the recurrent influence tensor used to train that RNN. In the original
paper's notation, the approximate weight update is

\[
\Delta W_{jk}^{(t)}=-\eta\sum_i\delta_i^{(t)}\beta_{ij}e_{jk}^{(t)},
\]

where \(\delta_i^{(t)}\) is the current loss gradient at hidden unit \(i\),
\(\beta_{ij}\) is a learned sensitivity factor, and

\[
e_{jk}^{(t)}=\sum_{\tau\geq0}
  \exp(-\gamma_j\tau)\,
  \sigma'\!\left(g_j^{(t-\tau)}\right)s_k^{(t-\tau)}
\]

is a temporally filtered eligibility trace. The exponential filter is
computed by a one-step recurrence. In the authors' notation, its decay rate
is \(\gamma_j\). The original paper also learns \(\beta\) and \(\gamma\) by
comparing a perturbed forward trajectory with the unperturbed trajectory.

Marschall et al. express the same approximation as a factorization of the
RTRL influence tensor,

\[
M_{kij}^{(t)}\approx A_{ki}B_{ij}^{(t)},\qquad
B_{ij}^{(t)}=(1-\alpha_i)B_{ij}^{(t-1)}
  +\alpha\,\phi'\!\left(h_i^{(t)}\right)\hat a_j^{(t-1)},
\]

with the cross-state sensitivity modeled by

\[
\frac{\partial a_k^{(t)}}{\partial a_i^{(t')}}
\approx A_{ki}(1-\alpha_i)^{t-t'}.
\]

They classify KeRNL as a deterministic numerical approximation to RTRL with
\(O(n^2)\) memory and computation for hidden width \(n\). This cost is
independent of elapsed stream length when the model width is fixed; it is not
constant in model width.

## Kernel terminology check

The displayed \(K(\tau,\gamma)=\exp(-\gamma\tau)\) is a one-sided temporal
weight indexed by lag and a time-scale parameter. The paper uses it to
filter eligibility traces. It does not define a symmetric pairwise function
on tokens, states, or sequence histories, nor does it provide a finite-Gram
positive-semidefiniteness condition for this temporal weight. Calling this
filter a “kernel” does not establish that it is a Mercer kernel under the
project's definition. If one instead forms the natural causal two-time
matrix \(K_{t,s}=\exp(-\gamma(t-s))\mathbf{1}_{s\leq t}\), it is generally
nonsymmetric and therefore is not a positive-definite Gram kernel.

The temporal filter acts in the learning rule. It does not alter the RNN's
inference-time state update or readout, and it is not a learned sequence
kernel used by the forward model. KeRNL is therefore not a Kernel-Based core
under the repository's operational KSKBL definition, even though the method
name contains “Kernel” and its training trace is called a kernel.

## Adversarial relation to KSKBL

| Property | Finding | Scope |
| --- | --- | --- |
| Recurrent sequence model | Yes | The forward network is an RNN. |
| Keyless under the project criterion | Yes, as a model form | The described RNN has no token-addressed query-to-history retrieval. |
| Positive-definite kernel in the inference operator | No | The exponential object is an eligibility filter in the training rule; a Mercer sequence kernel is not specified. |
| Learning contribution | Yes | KeRNL approximates recurrent gradients with learned sensitivity weights and temporal scales. |
| Fixed memory with respect to stream length | Yes, for fixed hidden width | The temporal traces and sensitivity parameters have fixed width; the review reports O(n^2) memory and compute. |
| Complete-model equivalence to KSKBL | Not assessed | There is no admitted KSKBL core to compare, and KeRNL is a learning rule for RNNs rather than the target kernel-based forward operator. |

The correct relation is **adjacent learning-rule prior art**. It is relevant
to online credit assignment, decayed eligibility traces, and fixed-in-stream
memory claims. It is neither mathematical equivalence to a KSKBL sequence
kernel nor evidence that exponential eligibility filtering is an original
KSKBL mechanism. Do not conflate it with Liang et al.'s 2019 recurrent kernel
machine, which places an RKHS kernel in the forward sequence computation;
that separate work is already recorded in the repository's recurrent-kernel
screens.

## Reported results and limitations

The 2019 manuscript reports experiments on synthetic long-dependency tasks
and pixel-by-pixel MNIST. Its appendix explicitly states that KeRNL did not
perform well on Penn Treebank next-word prediction. These are the authors'
reported results; no experiments were reproduced for this audit. The screen
does not independently assess all reported comparisons or claims of
biological plausibility.

## Research constraints

For any future proposal that uses exponential eligibility traces or a
low-rank recurrent-gradient state, compare the learning rule with KeRNL,
RTRL, and the online-learning taxonomy of Marschall et al. State whether the
kernel participates in the inference-time operator or only filters a
training signal. Do not claim Mercer-kernel status without a pairwise domain,
symmetry, and a positive-semidefinite Gram condition. A new sequence
architecture must supply a distinct forward mechanism and objective beyond
relabeling this gradient approximation.

## Limits

The primary KeRNL equations and a peer-reviewed review of their influence-
tensor form were inspected. No code, datasets, figures, or experimental
results were reused. The reported experiments were not reproduced. This is a
targeted prior-art classification, not global novelty certification or
complete-model equivalence.
