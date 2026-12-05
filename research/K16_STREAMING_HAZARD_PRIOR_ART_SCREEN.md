# Streaming kernel hazard prior-art screen

## Scope

This screen follows K16, the rejected kernel-smoothed renewal-age hazard
candidate. It checks whether replacing K16's stored age supports with a
recursive or one-pass estimator would create a distinct mechanism. It does
not claim equivalence between survival estimators and a general neural
sequence architecture.

## Sources inspected

### Recursive kernel estimation of censored hazard rates

Douma, Mokkadem, and Pelletier (2018) introduce a recursive kernel estimator
of the hazard rate for independent, right-censored observations. The
publisher record reports bias and variance analysis, a weak convergence
rate, and comparison with non-recursive kernel estimators. The publisher
record describes the estimator as recursive and online. It exposes the
abstract and part of the introduction, but the full article and complete
estimator equations were not available in this pass. This establishes prior
art for recursive kernel hazard estimation;
it does not establish equation-level identity with K16.

### Continuously updated conditional hazard estimation

Aurouet and Patilea (2025 preprint; 2026 journal publication) represent a
conditional hazard as a ratio involving a joint density and an at-risk
quantity, then use recursive kernel smoothing to estimate those components
from continuously updated data. Their paper covers censoring, truncation,
cure fractions, and competing risks. The full arXiv text and publisher
record were inspected. The observations are survival-analysis samples, not
tokens in an autoregressive sequence. The contribution therefore constrains
novelty claims about recursive kernel hazard estimation without establishing
complete-model equivalence to a KSKBL layer.

### One-pass inference for streaming hazard estimation

Musta and Patilea (2026 preprint) study time-uniform confidence bands for
conditional hazard, cumulative hazard, and survival functions. They allow
one-pass learners including recursive kernel, series, and histogram
estimators. Their definition permits a finite number of scalar averages
whose count can grow with the number of observations. For the kernel learner,
values at predetermined time points are stored as scalar averages; storing
the function on a continuum would require retaining the observations. This
is evidence for streaming statistical estimation, not evidence of an exact
fixed-size recurrent state over an arbitrarily long token sequence.

## Comparison with K16

K16 uses a binary renewal sequence with interarrival age \(a_t\), discrete
hazard \(h(a_t+1)\), and a kernel-weighted event-rate estimate over training
ages. Earlier K16 review already found the renewal hazard and kernel-weighted
risk-set estimator family in published work. The sources in this screen add
recursive and one-pass hazard-estimation precedents. They close off the
generic claim that making K16's kernel hazard update recursively or
streamingly is itself a new estimator.

The comparison remains scoped:

- A statistical sample arriving at index \(i\) is not automatically a
  sequence token whose history must be compressed for next-token prediction.
- A one-pass update does not imply a state size independent of sample count;
  some one-pass representations explicitly allow a growing number of stored
  averages.
- These sources do not define KSKBL's complete neural sequence operator,
  and no complete-model equivalence is asserted.
- The 2018 source was reviewed through the publisher's indexed abstract and
  introduction only. No full-text equation comparison was possible.

For the specific Gaussian age kernel used as an example in K16, strict
positive definiteness implies unbounded exact feature rank over all integer
ages. With a fixed maximum age, the empirical estimator can instead be
updated exactly from per-age event and exposure counts. After `n`
observations, the table has `2(A_max+1)` counter slots and
`O(A_max log(n+1))` bits; only the slot count is independent of sample
count. This standard count-table computation is not a new learner. The
feature-rank proof and its scope are recorded in
`K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md`.

## Research consequence

Do not reopen K16 by adding a recursive kernel update, a streaming estimator,
or time-uniform confidence bands. Any future hazard-related proposal must
identify a sequence-prediction problem beyond standard renewal or survival
hazard estimation, define a load-bearing valid kernel and learning rule, and
account for the total deployed memory separately from the recurrent state.
No new candidate was opened, no originality status changed, and no code,
test, or learning experiment was produced.

## References

- Malik Douma, Abdelkader Mokkadem, and Mariane Pelletier. 2018. “Online
  estimation of hazard rate under random censoring.” *Journal of Statistical
  Planning and Inference* 196, 87–104.
  [https://doi.org/10.1016/j.jspi.2017.10.011](https://doi.org/10.1016/j.jspi.2017.10.011).
- Daphné Aurouet and Valentin Patilea. 2025. “Continuously updated
  estimation of conditional hazard functions.” arXiv:2503.08356; published
  in *Lifetime Data Analysis* 32(1), 5 (2026).
  [arXiv](https://arxiv.org/abs/2503.08356),
  [journal DOI](https://doi.org/10.1007/s10985-025-09686-7).
- Eni Musta and Valentin Patilea. 2026. “Anytime-valid inference for
  conditional hazard and survival functions with streaming data.”
  arXiv:2611.22477.
  [https://arxiv.org/abs/2611.22477](https://arxiv.org/abs/2611.22477).
