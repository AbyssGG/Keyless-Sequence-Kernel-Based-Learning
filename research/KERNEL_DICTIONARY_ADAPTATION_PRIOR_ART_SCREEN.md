# Adaptive kernel dictionary centers: prior-art screen

## Status and scope

- Review date: 2026-12-05.
- Classification: direct component-level prior art; complete-model
  equivalence to KSKBL is not established.
- Candidate status: no candidate was opened.
- Source code and experiments: not copied, run, or reproduced.

Primary source: Chafic Saide, Régis Lengelle, Paul Honeine, Cédric Richard,
and Roger Achkar, “Nonlinear Adaptive Filtering Using Kernel-Based
Algorithms with Dictionary Adaptation,” *International Journal of Adaptive
Control and Signal Processing* 29(11), 1391–1410 (2015),
[DOI 10.1002/acs.2548](https://doi.org/10.1002/acs.2548). The publisher
record and author-hosted full paper were inspected, including Sections 2–4
and Eqs. 5–9.

## Problem addressed

Online kernel adaptive filters represent a predictor with kernel sections
centered on selected past inputs. A growing support dictionary can increase
the filter's computation and storage. The paper considers nonstationary
system identification, where fixed dictionary centers may become less useful
as the input-output relation changes.

## Mathematical mechanism

Let (u_n) be the current filter input, (d_n) its desired scalar output,
and (\{u_{w_i}\}_{i=1}^{m}) the selected dictionary centers. A kernel
expansion predicts

\[
\psi_n(u_n)=\sum_{i=1}^{m}\alpha_{n,i}\,\kappa(u_n,u_{w_i}),
\qquad e_n=d_n-\psi_n(u_n).
\]

The paper treats the centers as adjustable parameters. Its center update
minimizes the instantaneous squared error while retaining a coherence
constraint:

\[
\min_{\{u_{w_i}\}} e_n^2,
\qquad
\max_{i\ne j}|\kappa(u_{w_i},u_{w_j})|\leq\mu_0.
\]

For the gradient step, Eqs. 6 and 9 give

\[
u^A_{w_i}=u_{w_i}-\nu_n g_{w_i},
\qquad
g_{w_i}=-2e_n\alpha_{n,i}\nabla_{u_{w_i}}\kappa(u_n,u_{w_i}).
\]

The step size is selected so that the adapted centers remain feasible under
the pairwise coherence constraint. The paper integrates dictionary
adaptation with kernel recursive least squares (KRLS), kernel affine
projection (KAPA), and kernel normalized least mean squares (KNLMS).

For a direct implementation, checking all pairwise constraints requires
\(m(m-1)/2\) kernel comparisons per update. This count follows from the
displayed constraint; it is not a runtime measurement reported here. A
KRLS realization may also retain Gram or inverse-correlation quantities.
The paper does not supply a KSKBL byte-level recurrent-state bound, and a
dictionary order (m) is not by itself a hard upper bound unless the
selection rule enforces one.

## Relation to KSKBL and rejected candidates

- **Kernel and learning:** The source directly establishes online,
  kernel-based supervised filtering with a gradient update to support
  centers.
- **Sequence scope:** Samples arrive over time, but the kernel is applied to
  the filter's current input and dictionary centers. The paper does not
  define a positive-definite kernel over arbitrary ordered prefixes or a
  recurrent history-state transition of the form required by the KSKBL
  core gate.
- **Keyless scope:** The method evaluates the current input against stored
  support centers and combines those similarities with learned coefficients.
  It is not a Transformer token-indexed key/value cache. Whether a sequence
  adaptation of this support read satisfies the project's stricter
  function-level Keyless rule depends on what each support point represents;
  no pass is inferred from this paper alone.
- **K8 comparison:** K8 transports coordinates of a recursive empirical
  kernel mean through a supplied changing subspace. Saide et al. move
  supervised filter dictionary centers to reduce instantaneous prediction
  error while preserving coherence. Both concern changing kernel
  representations, but their state variables, objectives, and updates
  differ. No equation-level equivalence is claimed.
- **K17 comparison:** K17 applies a current-input-conditioned rank-one
  projection to a recurrent RKHS state. The screened paper adapts support
  centers by supervised gradient steps. No transition equivalence is
  established.
- **KAPS comparison:** Online kernel principal-subspace tracking already
  occupies adaptive RKHS basis updates. Saide et al. provide additional
  equation-level prior art for moving kernel centers, not evidence that the
  complete KAPS and dictionary-adaptation algorithms are equivalent.

The authors report tracking and instantaneous-error benefits on simulated
and real filtering tasks. Those results are source-reported only; this
repository did not reproduce them. No complete-model equivalence to an
unspecified neural KSKBL learner is claimed.

## Adversarial conclusion

Do not claim that optimizing kernel dictionary centers online is a new
sequence-memory principle. The source is direct prior art for that component
and for combining it with established kernel adaptive filters. It does not
settle whether a particular causal history-kernel model is equivalent to
those filters, nor does it certify that support-based kernel reads pass or
fail every project-specific Keyless formulation. A future candidate must
specify its history domain, state update, storage, kernel read, learning
objective, and task-level distinction, then compare the complete equations.

## References

- Saide et al. (2015), [publisher record](https://onlinelibrary.wiley.com/doi/10.1002/acs.2548).
- Saide et al. (2015), [author-hosted full paper](https://www.honeine.fr/paul/publi/15.sp.dictionary.pdf).
- Li and Príncipe (2026), [online filtering in kernel adaptive principal
  subspace](https://doi.org/10.1016/j.sigpro.2026.110552), also screened in
  `KAPS_TRANSFER_AUDIT.md`.
