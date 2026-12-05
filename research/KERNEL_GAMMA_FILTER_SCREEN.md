# Kernel gamma filters and recursive RKHS filtering

**Date:** 2026-12-05
**Status:** Targeted prior-art screen; no candidate registered
**Review type:** Primary full-text equation review for the 2009 gamma-filter
paper; abstract-level review for the 2014 recursive RKHS filtering paper

## Research question

Do a fixed causal multiscale state, nonlinear kernel interactions across
scales, or a recursively defined RKHS filter provide an unoccupied KSKBL
mechanism family?

## Kernel gamma filters

Gustavo Camps-Valls, Jordi Muñoz-Marí, Manel Martínez-Ramón, Jesús
Requena-Carrión, and José Luis Rojo-Álvarez, “Learning non-linear time-scales
with kernel gamma-filters,” *Neurocomputing* 72(4–6), 1324–1328 (2009),
[DOI 10.1016/j.neucom.2008.10.004](https://doi.org/10.1016/j.neucom.2008.10.004).
The primary full text was inspected from the authors' institutional
repository at [Universidad Carlos III de Madrid](https://e-archivo.uc3m.es/bitstreams/ae242ef1-81d1-4fbf-87ab-ab3173588c87/download).

For a scalar input sequence `x_n` and `P` taps, the paper defines

\[
x_n^1=x_n, \qquad
x_n^i=(1-\mu)x_{n-1}^i+\mu x_{n-1}^{i-1},
\quad i=2,\ldots,P.
\]

Its kernel-SVM readout includes

\[
y_n=\sum_{s=P+1}^{N}(\alpha_s-\alpha_s^*)
\sum_{i=1}^{P}K(x_n^i,x_s^i),
\]

where the nonzero dual coefficients select support vectors. The paper then
constructs summation, tensor-product, and cross-information composite
kernels over adjacent gamma-filtered scales. The cross-information forms use
linear maps in feature space to include interactions between different
scale taps. The authors explicitly motivate them as modeling nonlinear
relationships across time scales. The base gamma filter is a stable,
finite-dimensional causal IIR memory with a selected depth and scale
parameter; the kernel-SVM readout evaluates the current filtered state
against training support vectors. The reported output evaluation therefore
depends on the number of support vectors, even though the filter state has
fixed tap count.

This is direct prior art for finite-dimensional multiscale recurrent memory
combined with kernel learning, cross-scale kernel interactions, and
time-series prediction. The paper's specific tap dynamics and dual SVM
readout are not asserted equivalent to a KSKBL neural architecture. It does
rule out novelty claims based only on using a multiscale causal filter state,
learning a nonlinear kernel over that state, or adding kernel cross terms
between memory scales.

The paper reports prediction and identification experiments, including
Mackey–Glass and EEG tasks. These results were not reproduced. They are
source-reported evidence only and are not KSKBL performance evidence.

## Explicit recursive and adaptive RKHS filters

Devis Tuia, Jordi Muñoz-Marí, José Luis Rojo-Álvarez, Manel Martínez-Ramón,
and Gustavo Camps-Valls, “Explicit Recursive and Adaptive Filtering in
Reproducing Kernel Hilbert Spaces,” *IEEE Transactions on Neural Networks
and Learning Systems* 25(7), 1413–1419 (2014),
[DOI 10.1109/TNNLS.2013.2293871](https://doi.org/10.1109/TNNLS.2013.2293871).
The [EPFL institutional record](https://infoscience.epfl.ch/entities/publication/2deaf22b-312c-4dc9-9398-9cf816cb84c9)
and [Wageningen University record](https://research.wur.nl/en/publications/explicit-recursive-and-adaptive-filtering-in-reproducing-kernel-h/)
were checked. Their abstracts state that the work explicitly defines
recursivity in an RKHS, recursively computes dot products without preimaging
or a training dataset, and illustrates the method with a gamma-filter.
The full article equations were not accessible in this review. This is
therefore a mechanism-family overlap finding, not an equation-level
equivalence result.

## Relation to other screened sequence-kernel mechanisms

Liang et al. (NeurIPS 2019) give a more explicit recurrent kernel machine
whose memory-cell equation and gated variants are already recorded in
`KERNEL_CAUSAL_STATE_SCREEN.md`. Wang (2026) gives an input-conditioned
scalar recurrence for a positive-definite kernel over paired histories.
Huo et al. learn a causal memory functional directly over past histories.
Together, these sources cover distinct constructions: fixed multiscale
signal-filter states with kernel-SVM readout, recursive RKHS filtering,
recurrent kernel neural models, paired-history recursive kernels, and
history-functional RKHS prediction. They are not interchangeable and are
not claimed to be equivalent complete models.

The phrase “recursive kernel” also appears in numerical analysis in a
different sense. Mohammed Mouattamid and Robert Schaback, “Recursive
Kernels,” *Analysis in Theory and Applications* 25(4), 301–316 (2009),
[DOI 10.1007/s10496-009-0301-y](https://doi.org/10.1007/s10496-009-0301-y),
derive recursively defined reproducing kernels for nested subspaces used in
kernel interpolation. Their recursion is over interpolation subspaces and
point sets, not over time-indexed sequence histories. It is relevant as
kernel mathematics but is not evidence of a temporal sequence-state model.

## Disposition and constraints

- Treat fixed multiscale filtering plus kernel readout as established prior
  art. A different tap parameterization or a different PSD sum/product
  kernel is not a substantive distinction by itself.
- Compare any adaptive cross-scale interaction against the 2009 composite
  kernel equations, the NeurIPS 2019 RKM memory cell, and the KSKBL
  operational Keyless criterion.
- Compare any state recursion defined in an RKHS against Tuia et al. before
  making claims about recursive kernel filtering. Obtain the complete 2014
  equations before deciding exact overlap or difference.
- Separate fixed-size filter-state cost from kernel-SVM readout cost, which
  depends on support-vector count. State precision, tap count, support size,
  and per-token compute must be part of any resource comparison.
- Do not treat “recursive kernel” as a single mechanism. Temporal recursion
  over paired sequence histories, RKHS-valued signal filtering, and recursive
  RKHS subspace/interpolation constructions have different domains and
  meanings.

No K16 was opened. No code, tests, experiments, or third-party
implementations were added or used. The search remains targeted and
non-exhaustive; no originality claim is made. Phase 1 remains open, Phase 3
has no admitted candidate, and Phases 4–6 remain incomplete.
