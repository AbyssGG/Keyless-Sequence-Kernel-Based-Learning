# MinMax Recurrent Neural Cascades prior-art screen

## Review status

This is an equation-level scope review of an adjacent sequence architecture,
not a KSKBL candidate or a complete originality audit of the source. The
official arXiv v4 PDF and abstract record were inspected on 2026-12-06. No
code, data, figures, model weights, or reported results were copied or
reproduced.

## Source

Alessandro Ronca, “MinMax Recurrent Neural Cascades,”
[arXiv:2605.06384](https://arxiv.org/abs/2605.06384), v4, revised
2026-11-25. The arXiv record lists acceptance at NeurIPS 2026 and links the
author's project site and code repository.

## Mechanism inspected

The paper defines scalar operations \(a\oplus b=\max(a,b)\) and
\(a\odot b=\min(a,b)\), extended componentwise. MinMax matrix
multiplication combines these operations, so its entries reduce across
intermediate coordinates using max of min terms. A recurrent unit updates

\[
x_t=R(u_t)\otimes x_{t-1}\oplus s(u_t),
\]

where \(R\) and \(s\) are learned input functions. A MinMax RNC composes
these units with feedforward functions. Associativity and distributivity
support a parallel scan. Under the paper's formal setup, it proves uniform
bounds on states and pseudo-gradient norms, as well as a non-vanishing state
sensitivity property; it also develops finite-state-language
expressivity results. It reports synthetic long-sequence experiments and a
112M-parameter next-token model. Those empirical results were not
reproduced.

## Adversarial comparison with KSKBL

The inspected computation is a recurrent, address-free state transition; it
does not retrieve historical token values using query-to-key similarity.
However, the reviewed mechanism does not define an operative positive-
definite kernel on ordered prefixes or a kernel-dependent state update or
prediction readout. It therefore supplies substantial adjacent prior art
for bounded-state, long-range, scan-evaluable sequence recurrence, but does
not satisfy KSKBL's full Kernel-Based definition.

The max/min algebra, its particular state transition, regular-language
expressivity results, and claimed stability/parallelism properties are
source contributions and must not be imported or renamed as a KSKBL core.
No complete-model equivalence to K0–K18 is asserted. Conversely, the absence
of a Mercer kernel does not make the source irrelevant: any future KSKBL
claim about address-free recurrence, bounded state, non-vanishing temporal
sensitivity, or parallel evaluation needs an equation-level and
resource-matched comparison with MinMax RNC and other recurrent models.

## Disposition

Classification: adjacent prior art for address-free recurrent sequence
learning and scan-based evaluation; not kernel-based under the repository's
operational definition. No KSKBL candidate is admitted. The source's
reported experiments were not reproduced, and its overall originality was
not independently audited. Human review is pending. See P214 and the
related kernel-attention boundary in
`KERNEL_ATTENTION_CAPACITY_PRIOR_ART_SCREEN.md`.
