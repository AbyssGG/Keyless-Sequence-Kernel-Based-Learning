# Log-signature feature-kernel prior-art screen

## Scope

This screen evaluates the mathematical components used by E1: a step-two
log-signature state, compact Lie coordinates, a causal recurrent update, and
an explicit Euclidean feature kernel. It does not assess the overall
originality of the cited papers or claim an exhaustive search.

## Sources and equation-level findings

### Signature kernels for ordered data

Király and Oberhauser (2019) define signatures as ordered tensor feature maps
and obtain positive-definite path and sequence kernels by taking their inner
products. This is direct prior art for K13's ordinary signature feature
kernel and remains the inherited baseline against which E1 changes the
feature metric.

Source: [Kernels for Sequentially Ordered Data, JMLR 20(31)](https://jmlr.org/papers/v20/16-314.html).

### Logsig-RNN

Liao et al. (BMVC 2021) define a differentiable log-signature sequence layer
over path intervals and combine its outputs with recurrent neural networks.
Their paper discusses the signature/log-signature bijection, compact
dimensions, time-reparameterization invariance, and learned path
transformations. This is direct prior art for log-signature features in
sequence models. Their interval-token plus RNN architecture differs from E1's
single causal prefix state and explicit feature-inner-product kernel. This
scoped distinction does not establish novelty for E1.

Source: [Logsig-RNN: A Novel Network for Robust and Efficient Skeleton-Based Action Recognition, BMVC 2021](https://www.bmvc2021-virtualconference.com/assets/papers/0724.pdf).

### pathsig

Nygaard (arXiv:2602.24066v1, 2026) presents a PyTorch-native path-signature
library with standard log-signature computation, Lyndon projections,
autograd, and arbitrary word projections. The paper states that the
signature/log-signature map is bijective on truncated group-like elements,
but warns that signature universality does not automatically transfer to a
linear log-signature readout and notes empirical cases where signatures
perform better. This is direct computational and representation prior art:
KSKBL cannot claim a first PyTorch log-signature layer, Lyndon compression,
or generic dimension reduction.

Source: [pathsig: A GPU-Accelerated Library for Truncated and Projected Path
Signatures](https://arxiv.org/abs/2602.24066).

### LogSig-SSM

Oury, Calvo Peiro, and Tanaka (arXiv:2610.05051v1, 2026) compute multiscale
windowed log-signatures and pass the resulting tokens to a selective
state-space model. Their work directly occupies log-signature compression
for sequence modelling and reports comparisons between signature and
log-signature tokens. E1 instead represents every prefix with a depth-two
log-signature state and uses its explicit inner product for classification.
The paper's windowed-token and SSM graph is not identical to E1's
graph; this is a scoped graph distinction, not a novelty conclusion.

Source: [LogSig-SSM: Time-Series Modelling with Multi-Scale Log-Signature
Compression for State-Space Models](https://arxiv.org/abs/2610.05051).

## Adversarial conclusion

The E1 recurrence is the standard degree-two BCH update for a path
log-signature. Its compact coordinate count follows from the free Lie
algebra. Its PSD kernel follows immediately from the explicit feature map.
These are inherited mathematical facts, not new KSKBL results.

The inspected papers use log-signatures in different complete models, but
their component overlap is direct and extensive. E1 is therefore recorded as
an attributed implementation variant and not as a Distinct Candidate or
original algorithm. The only project-specific engineering question is
whether this particular prefix-kernel readout gives a useful state/parameter
tradeoff on controlled tasks. The five-seed toy result does not resolve that
question beyond the tested event-order task.

## Search and access record

On 2026-12-06, inspected the official arXiv HTML for pathsig and LogSig-SSM,
the JMLR PDF for Király and Oberhauser, and the BMVC 2021 Logsig-RNN paper.
The inspected sections cover signature/log-signature definitions, the
Lyndon basis, interval log-signature layers, model graphs, and the
signature-versus-log-signature limitations. No source implementation,
dataset, figure, trained weights, or reported experiment was copied or
reproduced. Search remains non-exhaustive; human review is pending.
