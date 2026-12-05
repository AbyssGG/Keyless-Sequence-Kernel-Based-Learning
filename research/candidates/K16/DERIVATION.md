# K16: Kernel-smoothed renewal-age hazard

## Status

**Rejected as a KSKBL core before implementation.** The candidate is a
well-defined baseline for predicting binary renewal events, but its age
state and hazard are classical renewal-process quantities, and its proposed
kernel read is a standard kernel conditional-hazard estimator. The kernel
does not determine the causal state update, and the task is restricted to a
renewal process. Duplicate ages can be aggregated, but exact kernel
prediction still requires storage and work proportional to the number of
distinct age supports. This is estimator-level prior-art overlap, not a claim
that a complete survival-analysis architecture is mathematically equivalent
to a general KSKBL layer. Literature review is non-exhaustive and human
review is pending. No K16 model implementation, test suite, or learning
experiment was made. An isolated mathematical diagnostic was run; it is not
novelty or learning evidence. The Mercer kernel is operative in the hazard
prediction readout, so this review does not reject K16 for failing the
project's Kernel-Based predicate. It rejects a novelty claim because this
readout role and renewal-hazard estimator are established prior art.

## Research question

Can a causal learner predict the next event in an intermittent binary
sequence with a scalar streaming state, while using a Mercer kernel to
generalize across elapsed-time states?

This is a restricted process-model question, not a general neural sequence
learning problem. The initial process class is a discrete-time renewal
process with independent, identically distributed interarrival times. The
target is next-event log loss. Assume the sequence starts immediately after
a renewal, so \(a_1=0\). Left-censored input requires a supplied initial
age or a residual-life model.

## Assumptions and mathematical derivation

Let \(z_t\in\{0,1\}\) indicate an event at time \(t\), and let \(Q\in
\{1,2,\ldots\}\) be the interval between consecutive events. Under the
renewal assumption, the interarrival intervals are independent and
identically distributed. Define the discrete hazard

\[
 h(k)=\Pr(Q=k\mid Q\ge k)
     =\frac{\Pr(Q=k)}{\Pr(Q\ge k)}.
\]

At time \(t\), let \(a_t\ge0\) be the number of non-event steps since the
last event, before observing \(z_t\). The probability of an event now is
\(h(a_t+1)\), and the age update is

\[
 a_{t+1}=(1-z_t)(a_t+1).
\]

For a predicted hazard \(p_t=h(a_t+1)\in(0,1)\), the next-event negative
log likelihood is

\[
 \mathcal L=-\sum_t\left[z_t\log p_t+(1-z_t)\log(1-p_t)\right].
\]

For a completed interarrival \(Q=q\), its contribution is
\(\log h(q)+\sum_{k=1}^{q-1}\log(1-h(k))=\log\Pr(Q=q)\). An incomplete
terminal interval contributes the corresponding survival terms. Thus the
stepwise Bernoulli likelihood is a re-expression of ordinary discrete
renewal likelihood, not a new learning objective.

One kernel-smoothed empirical estimate at age \(a\) is

\[
 \widehat h(a+1)=
 \frac{\sum_{i=1}^{M}K(a,a_i)z_i}
      {\sum_{i=1}^{M}K(a,a_i)},
\]

where the records \((a_i,z_i)\) are observed at-risk transitions and
\(K\) is a nonnegative positive-semidefinite kernel on ages. A Gaussian
kernel restricted to the nonnegative integers is one valid example. The
estimate is defined only when its denominator is positive; otherwise a
fallback or regularizer is required. Raw empirical hazards can also equal 0
or 1, so finite log loss requires a smoothing or clipping convention. This
is a standard kernel-weighted empirical conditional event rate, not a new
sequence-history kernel or state transition.

## Properties and limits

- **Causality:** The age uses observations only through \(t-1\).
- **State size:** The renewal age is one integer. Representing ages up to a
  maximum gap `A_max` requires `ceil(log2(A_max + 1))` bits; an unbounded gap
  has no fixed-width exact counter. Age is sufficient only under the stated
  renewal model and does not summarize arbitrary sequences.
- **Kernel validity:** A Mercer kernel on age is well-defined if it is
  symmetric and positive semidefinite. Pointwise nonnegativity alone would
  not establish positive semidefiniteness.
- **Learning rule:** The likelihood is the standard discrete-time hazard
  likelihood. The proposed estimate is kernel regression / kernel hazard
  smoothing over age.
- **Cost:** Age update uses one integer increment and reset per item under a
  fixed-width word-RAM model. Representing ages through a cap `A_max` uses
  `ceil(log2(A_max + 1))` bits. Direct prediction over `M` raw support records
  costs `O(M)` per step and uses `O(M)` storage. Duplicate ages can be
  aggregated into event and at-risk counts; with `S` distinct ages, prediction
  and support storage cost `O(S)`. If the age domain itself is capped at
  `A_max`, a count table of length `A_max + 1` gives an exact online
  implementation of the empirical hazard estimate. After `n` observations,
  it stores `2 * (A_max + 1)` counters, each needing up to
  `ceil(log2(n + 1))` bits: `O(A_max)` scalar slots but
  `O(A_max * log(n + 1))` counter bits. The number of slots is independent
  of sample count, but their bit width is not. Updates take constant word
  operations when the word width can hold a counter; prediction uses
  `O(A_max)` kernel evaluations. Exact arithmetic bit cost depends on numeric
  precision. On the unbounded age domain, the Gaussian kernel has infinite
  exact feature rank; see `../K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md`. This is a
  feature-map constraint, not a general impossibility result for nonlinear
  states.
- **Expressivity:** Age alone cannot represent dependence on event values,
  types, or earlier interval history once age is fixed. A self-modulating
  renewal process requires additional history-dependent state, which moves
  the proposal toward established recurrent renewal models.

## Adversarial prior-art comparison

1. Türkmen et al. define discrete-time renewal processes, give the discrete
   hazard \(\Pr(Q=k\mid Q\ge k)\), and discuss self-modulating renewal
   processes. Their neural variants use recurrent networks to modulate
   conditional interarrival distributions. The age-state and hazard
   reduction above are therefore standard renewal theory, not a KSKBL
   contribution.
2. Gámiz and Lindqvist develop nonparametric kernel-smoothed estimation for
   trend-renewal processes and estimate the renewal-distribution hazard as
   part of the conditional intensity. This is direct prior art for kernel
   smoothing in a renewal hazard model.
3. Chen's *Survival Kernets* (JMLR 2024), Eq. (2.2), estimates a discretized
   hazard by a kernel-weighted event count divided by a kernel-weighted
   at-risk count; its deep-kernel variant learns the similarity embedding.
   Replacing its covariate with age gives the same kernel-weighted risk-set
   estimator pattern. This comparison is at the estimator/component level;
   the complete survival-kernet architecture and this restricted renewal
   predictor are not asserted to be equivalent.
4. Douma, Mokkadem, and Pelletier (2018) introduce a recursive kernel
   estimator for hazard rates under independent right censoring. The
   publisher abstract and indexed introduction were inspected, but the full
   article equations were unavailable; this is method-family prior art, not
   an equation-level equivalence result.
5. Aurouet and Patilea (2025 preprint; 2026 journal version) use recursive
   kernel smoothing for continuously updated conditional hazard estimation.
   Musta and Patilea (2026 preprint) give one-pass inference with recursive
   kernel, series, and histogram learners. These operate on streaming
   survival-analysis observations; they do not establish a neural
   autoregressive sequence architecture. A one-pass estimator may also keep
   a number of scalar averages that grows with sample count. See
   `../../K16_STREAMING_HAZARD_PRIOR_ART_SCREEN.md`.

The strongest defensible classification is **Rejected** as a KSKBL core due
to a standard renewal sufficient state and a standard kernel hazard
estimator. The review does not assert that the exact displayed age-domain
implementation appears verbatim in any one source, nor that every possible
kernelized renewal model is equivalent to K16.

## KSKBL admission review

| Criterion | Finding |
| --- | --- |
| Keyless | The causal age transition does not retrieve token-addressed history. The prediction compares the current age with training supports; this is support-based kernel estimation, not a token-indexed KV read. |
| Sequence | It models a binary renewal process, a narrow sequence class. |
| Kernel-Based | The Mercer kernel materially changes the hazard prediction readout, so it meets the operative-kernel predicate for this restricted task. The same estimator role is established prior art. |
| Learning | Maximum likelihood or the weighted empirical hazard estimates a renewal hazard using standard objectives. |
| State and support cost | Exact ages up to `A_max` need `ceil(log2(A_max + 1))` bits. The deployed predictor retains `S` distinct age supports and costs `O(S)` per step; no fixed-size parameterized replacement was established. |

Passing a project-scope predicate does not establish novelty. No distinct
mechanism beyond standard kernel hazard estimation was established, so no
K16 PyTorch core or learning-capability test is justified. It may be retained
as a conventional baseline if future experiments need one.

## Numerical identity diagnostic

`research/diagnostics/renewal_hazard_identity.py` uses only the Python
standard library to compare interval probabilities with their hazard
factorization and to check age resets across intervals `(2, 4, 1)`. Running

```shell
.venv\Scripts\python.exe research\diagnostics\renewal_hazard_identity.py
```

reported a maximum absolute probability error of
`5.551115123125783e-17` and the expected age trace `[0, 1, 0, 1, 2, 3, 0]`.
This finite diagnostic checks the displayed arithmetic only. It is not a
training experiment, an implementation of a learned model, or evidence of
originality.

## Records and references

- Ali Caner Türkmen, Tim Januschowski, Yuyang Wang, and Ali Taylan Cemgil,
  “Forecasting intermittent and sparse time series: A unified probabilistic
  framework via deep renewal processes,” *PLOS ONE* 16(11), e0259764 (2021),
  [doi:10.1371/journal.pone.0259764](https://doi.org/10.1371/journal.pone.0259764).
- María Luz Gámiz and Bo Henry Lindqvist, “Nonparametric estimation in
  trend-renewal processes,” *Reliability Engineering & System Safety* 145,
  38–46 (2016),
  [doi:10.1016/j.ress.2015.08.015](https://doi.org/10.1016/j.ress.2015.08.015).
- George H. Chen, “Survival Kernets: Scalable and Interpretable Deep Kernel
  Survival Analysis with an Accuracy Guarantee,” *Journal of Machine
  Learning Research* 25(40):1–78 (2024),
  [official JMLR paper](https://jmlr.org/papers/v25/22-0667.html).

The primary full texts above were inspected via PMC and JMLR; the Gámiz and
Lindqvist publisher page was accessible as an abstract and bibliographic
record only. The Aurouet–Patilea arXiv full text was inspected. The Douma et
al. publisher abstract and indexed introduction were accessible, but the full
article was not. The Musta–Patilea arXiv full text was inspected. No source
code, data, or reported experimental results were copied or reproduced.

The Gaussian rank boundary is derived in
`../K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md` from the Fourier representation;
Micchelli (1986) is cited for the established strict-positive-definiteness
result. The bounded-age count-table algebra is stated directly from the
empirical estimator and was not presented as a novel algorithm.
