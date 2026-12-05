# Kernel gamma filters and recursive RKHS filtering

**Date:** 2026-12-05
**Status:** Targeted prior-art screen; no candidate registered
**Review type:** Primary full-text equation review for the 2009 gamma-filter
paper and 2017 recursive multikernel paper; author-posted full-text equation
review for the 2011 RKHS gamma-filter conference paper; abstract-level review
for the 2014 journal follow-up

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

## RKHS gamma-filter equations

Devis Tuia, Gustavo Camps-Valls, and Manel Martínez-Ramón, “Explicit
Recursivity into Reproducing Kernel Hilbert Spaces,” *2011 IEEE International
Conference on Acoustics, Speech and Signal Processing*, 4148–4151 (2011),
[DOI 10.1109/ICASSP.2011.5947266](https://doi.org/10.1109/ICASSP.2011.5947266).
The author-posted full-text OCR was inspected at
[Academia.edu](https://www.academia.edu/13594457/Explicit_recursivity_into_reproducing_kernel_Hilbert_spaces);
the [Wageningen institutional record](https://research.wur.nl/en/publications/explicit-recursivity-into-reproducing-kernel-hilbert-spaces/)
confirms the publication metadata and abstract.

With \(a=1-\mu\), the paper defines a gamma filter directly in a Hilbert
space:

\[
\phi_n^1=\psi(x_n),\qquad
\phi_n^i=a\phi_{n-1}^i+\mu\phi_{n-1}^{i-1},\quad i=2,\ldots,P.
\]

For \(\kappa^i(m,n)=\langle\phi_m^i,\phi_n^i\rangle\), the 2017 paper by
Van Vaerenbergh et al. gives the corrected recursive Gram expansion as

\[
\begin{aligned}
\kappa^1(m,n)&=\kappa(x_m,x_n),\\
\kappa^i(m,n)&=a^2\kappa^i(m-1,n-1)
+\mu^2\kappa^{i-1}(m-1,n-1)\\
&\quad+\mu^2\sum_{j=2}^{m-1}a^{j-1}\kappa^{i-1}(m-j,n-1)\\
&\quad+\mu^2\sum_{j=2}^{n-1}a^{j-1}\kappa^{i-1}(m-1,n-j),\quad i>1.
\end{aligned}
\]

This is Eq. (6) in the 2017 paper. Its footnote says that Tuia et al.'s
2014 journal Eq. (13) omitted the second sum over \(j=2,\ldots,n-1\).
Reference [13] in the 2017 bibliography is the 2014 journal article; the
correction must not be misattributed to the 2011 conference precursor. For
this derivation, set \(\phi_0^i=0\) for \(i>1\) and treat out-of-range terms
and empty sums as zero. An
independent derivation follows by unrolling
\(\phi_n^i=\mu\sum_{r=1}^{n-1}a^{r-1}\phi_{n-r}^{i-1}\), taking the inner
product for indices \(m,n\), and partitioning the resulting double sum into
the cases \((r,s)=(1,1)\), \(r=1,s>1\), \(s=1,r>1\), and \(r,s>1\).
The last block is \(a^2\kappa^i(m-1,n-1)\); the other blocks give the direct
term and the two one-dimensional sums. Thus the displayed recurrence is a
Gram identity for the RKHS-valued gamma-filter state, not an arbitrary
scalar kernel update.

The author-posted 2011 text prints both cross-boundary terms under one
summation ending at \(m-1\). Its Gram function is symmetric, so it is enough
to evaluate the expression with \(m\ge n\). Under zero prehistory,
\(\kappa^{i-1}(m-1,n-j)=0\) for \(j\ge n\); the second cross-boundary
term therefore has effective upper limit \(n-1\). This makes the compact
2011 convention equivalent to the two explicit bounds in the 2017 form.
The 2017 footnote's missing-summation correction refers to Tuia et al.'s
2014 journal Eq. (13), not to this 2011 convention.

For any finite set of prefixes and coefficients \(c_n\), each tap Gram
matrix obeys \(\sum_{m,n}c_m c_n\kappa^i(m,n)=
\|\sum_n c_n\phi_n^i\|_{\mathcal H}^2\ge0\). Thus each per-tap kernel is
positive semidefinite when the state map is fixed and the base feature map is
valid. A weighted sum \(\sum_i\alpha_i\kappa^i\) is guaranteed positive
semidefinite when the weights are nonnegative. The 2017 paper's stacking
procedure combines fitted predictors; its unconstrained least-squares
weights do not, by themselves, establish that the resulting predictor is a
single Mercer kernel. The paper notes that simplex constraints can be
imposed when desired.

The finite tap count \(P\) is not, by itself, a finite-dimensional numeric
state bound: each \(\phi_n^i\) may be an element of an infinite-dimensional
RKHS. The 2011 representer form stores coefficients over training samples,
and its readout evaluates per-tap kernels against those samples. The 2017
online kernel-adaptive variants likewise use kernel dictionaries unless a
separate sparsification or budget rule is introduced. This is different
from proving a fixed-size, support-independent neural recurrent state, even
though the underlying recursive RKHS filtering mechanism is prior art.

The 2017 paper makes the read explicit through its representer expansion:
\(w_i=\sum_{r=1}^{N}\beta_r^i\phi_r^i\) and
\(\hat y_n=\sum_{i=1}^{P}\sum_{r=1}^{N}\beta_r^i\kappa^i(r,n)\).
Each prediction uses kernel values between the current state and stored
training states. In the online KLMS variant, the analogous objects are the
stored kernel dictionary and its associated coefficients.

The state recurrence itself does not retrieve token-indexed historical
contents. However, the predictor readout evaluates the current filtered
state against stored training states through \(\kappa^i(m,n)\) and combines
their representer coefficients. The online KLMS form similarly evaluates
against its kernel dictionary. Under the [repository's operational Keyless
criterion](FOUNDATIONS.md#keyless), this read must be audited as
query-conditioned access to stored examples, separate from the
non-addressing state update. These papers are direct kernel-based
sequence-filtering prior art; they do not by themselves prove a
KSKBL-compliant Keyless readout.

Van Vaerenbergh, Scardapane, and Santamaría's full-text 2017 paper,
“Recursive Multikernel Filters Exploiting Nonlinear Temporal Structure,”
[arXiv:1706.03533](https://arxiv.org/abs/1706.03533),
[EURASIP conference full text](https://www.eurasip.org/Proceedings/Eusipco/Eusipco2017/papers/1570343448.pdf),
[reported DOI 10.23919/EUSIPCO.2017.8081696](https://doi.org/10.23919/EUSIPCO.2017.8081696),
reproduces this gamma-filter family and gives the corrected recursion above
as its Eq. (6). The 2017 paper then treats the per-tap \(\kappa^i\) as
separate kernels: its batch procedure fits one
kernel-ridge model per tap and learns a linear combination, while its online
procedure combines parallel kernel adaptive filters with learned
combination weights. This is direct prior art for adaptive selection or
combination of recursively generated RKHS time-scale kernels.

Bibliographic page numbers are inconsistent across records: the conference
table of contents and several indexes report 2674–2678, while the accessible
EURASIP PDF copy prints 2743–2747. The citation above omits page numbers to
avoid encoding an unresolved metadata conflict. The paper title, authors,
conference, arXiv identifier, full equations, and DOI are independently
traceable.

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
The full 2014 journal article equations were not accessible in this review.
The 2011 conference precursor's full equations are available and directly
establish the RKHS gamma-filter mechanism family, but they do not establish
that every detail of the 2014 expanded journal article is identical. The
2014 abstract specifically claims recursive dot-product computation without
preimaging or a training dataset. That is a material possible fixed-memory
overlap, but the abstract does not specify the learned estimator's stored
state, readout, or per-step cost. Targeted searches of institutional and
author records found metadata or abstracts but no 2014 full text. The
[UPM publication record](https://www.ccs.upm.es/research/publications/explicit-recursive-and-adaptive-filtering-in-reproducing-kernel-hilbert-spaces/)
repeats the abstract, while the [REDI repository record](https://redi.cedia.edu.ec/document/240003)
marks access as restricted. The IEEE record required a browser verification step
in this review. The 2014 finding therefore remains abstract-level, with its
inference-time memory semantics unresolved. Do not transfer the 2011/2017
representer readout assumptions to the 2014 journal method without its
equations.

## Relation to other screened sequence-kernel mechanisms

Liang et al. (NeurIPS 2019) give a more explicit recurrent kernel machine
whose memory-cell equation and gated variants are already recorded in
`KERNEL_CAUSAL_STATE_SCREEN.md`. Wang (2026) gives an input-conditioned
scalar recurrence for a positive-definite kernel over paired histories.
Huo et al. learn a causal memory functional directly over past histories.
Together, these sources cover distinct constructions: fixed multiscale
signal-filter states with kernel-SVM readout, recursively generated RKHS
time-scale Gram kernels, adaptive batch and online combinations of those
kernels, recurrent kernel neural models, paired-history recursive kernels,
and history-functional RKHS prediction. They are not interchangeable and
are not claimed to be equivalent complete models.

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
- Treat RKHS gamma-filter states and their per-tap recursive Gram kernels as
  occupied mechanism families (Tuia et al., 2011; Van Vaerenbergh et al.,
  2017). Treat adaptive batch or online combination of those per-tap kernels
  as occupied mechanism families (Van Vaerenbergh et al., 2017).
- Do not infer fixed numeric state memory from finite filter depth \(P\):
  track RKHS dimension, representer or dictionary growth, and the cost of
  kernel evaluation against stored samples separately.
- Compare any genuinely different state recursion or learning objective
  equation by equation against those sources and the 2009 composite kernels.
  The 2014 journal article's exact additions remain unresolved until its
  full equations are reviewed.
- Keep any candidate claiming a fixed numeric state, no stored training
  examples, and recursive kernel dot products at `Pending Review` until the
  2014 journal equations, readout, and per-step storage are compared directly.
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
