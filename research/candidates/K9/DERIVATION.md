# K9: Positive exponential-mixture history kernel

## Status and provenance

- Research date: 2026-12-05.
- Status: Rejected as a KSKBL core before implementation.
- Similarity classification: The proposed state is a finite bank of diagonal exponential modes. The power-law target is represented by a positive Laplace mixture and then discretized as a sum of exponentials. This is established fractional-memory / state-space construction; its one-mode case is K0. The explicit history kernel is an ordinary inner product of recurrent features.
- Human review: Pending.
- Core implementation and candidate correctness suite: None. An isolated numerical identity witness is recorded below; the candidate failed the Phase 3 originality gate.
- Prior-art sources inspected: FRAC and RetNet arXiv full texts, the FRACTAL official arXiv v1 full HTML and PMLR record, VORT and Song official arXiv full texts, suRNN arXiv full text, PSM ICLR proceedings page, *How Linear Attention Remembers*, Tino's JMLR article, and Al-Shedivat et al.'s JMLR article. Exact access limits are stated below.

This record preserves a task-derived but rejected hypothesis. It is not an approved algorithm or an originality claim.

## Problem and hypothesis

Consider a causal scalar or vector target whose contribution from an input at lag j is proportional to a long-tail weight g(j) = (1 + j)^(-alpha), with alpha > 0. This isolates a concrete memory-law problem: a single exponential kernel assigns one characteristic timescale, while a power-law response retains contributions across a wider lag range. The target is a controlled long-tail filtering / prediction task, not a claim that this response law is suitable for all language or sequence tasks.

Required properties were:

1. Causal output from the observed prefix.
2. A positive-definite history kernel used by the readout.
3. Bounded-size streaming state for fixed mode count M.
4. An explicit finite-horizon approximation tolerance before claiming a power-law response.
5. No token-indexed address vectors or query-to-address retrieval.
6. A next-step prediction objective that learns the feature map and readout.

The hypothesis was that a positive mixture of exponential modes could realize a finite-state approximation while defining an explicit RKHS feature map over prefixes.

## Independent mathematical derivation

Let u_t = psi_theta(x_t) in R^D be a learned token feature. For alpha > 0, the gamma-integral identity gives

    (1 + j)^(-alpha)
      = 1 / Gamma(alpha) * integral_0^infinity r^(alpha - 1) exp(-(j + 1) r) dr.

The measure in this Laplace representation is nonnegative. On a chosen finite lag interval, a positive quadrature rule with nodes r_m > 0 and weights q_m > 0 gives

    g(j) approximately sum_(m=1)^M a_m lambda_m^j,
    lambda_m = exp(-r_m) in (0, 1),

where the positive a_m absorb q_m and exp(-r_m). This derivation follows from the target lag response; it does not select or validate a useful finite mode bank. A later prior-art check found a target-specific forecast-risk theorem for this power-law family; see the scoped comparison below. K9 did not derive or instantiate that theorem.

Define one state per mode:

    s_(t,m) = lambda_m s_(t-1,m) + sqrt(a_m) u_t,
    s_(0,m) = 0.

A fixed linear readout with coefficients c_m then produces

    y_t = sum_(m=1)^M c_m s_(t,m)
        = sum_(j=0)^(t-1) [sum_m c_m sqrt(a_m) lambda_m^j] u_(t-j).

The bracketed coefficient is a finite sum-of-exponentials approximation to a lag response. The update is causal and exactly streamable. For a chunk, each mode's affine state map composes associatively; this is the ordinary affine-map scan used for linear recurrences.

To realize the proposed lag approximation exactly at the filter output, choose
\(c_m=\sqrt{a_m}\). A different fixed readout \(c_m\) gives another
exponential-sum filter with coefficients \(c_m\sqrt{a_m}\). The
positive-quadrature motivation alone does not determine or validate a useful
finite-horizon approximation.

For a fixed fitted theta, define the prefix feature

    Phi_theta(H_t) = (s_(t,1), ..., s_(t,M)).

Then

    K_theta(H_t, H'_s) = <Phi_theta(H_t), Phi_theta(H'_s)>

is positive definite: every Gram quadratic form is the squared norm of a linear combination of the Phi features. A linear or kernel readout can minimize the next-token or scalar prediction loss, for example

    L(theta, W) = sum_t cross_entropy(softmax(W Phi_theta(H_t)), x_(t+1))
                  + beta ||W||_F^2.

This kernel definition proves positive definiteness for a fixed parameter setting. It does not make the feature map, update, or learning objective new.

## State, complexity, and limits

Let B be batch size, N sequence length, D token-feature width, M number of exponential modes, and L number of layers. The memory interaction work is O(B N M D L); input projections and output layers add their own costs. A sequential step uses O(B M D L) state values. Naive training that retains every mode state uses O(B N M D L) activation values. The trainable mode parameters and readout are separate from this state and activation cost. A parallel scan can reduce sequential depth but does not reduce the total arithmetic below the stated recurrence work.

The exact recurrent and chunked forms agree because each mode update is affine. This is standard state-space algebra. Finite M gives only an approximation to the target long-tail kernel, and the approximation error depends on the lag interval, quadrature, mode locations, and coefficients. Song's later target-specific result gives a matching mode-count versus forecast-risk rate for the alpha > 1 algebraic case under additional process and approximation-class assumptions; K9 did not derive a quadrature rule, instantiate those assumptions, or verify its own mode bank. The state also compresses input history into D times M real values and cannot preserve arbitrary event identities or arbitrary future-query recall.

## Adversarial prior-art comparison

### Fractional state-space memory

Kobyzev et al., *Fractional State Space Transition for Long Sequence Modeling* (arXiv:2609.36314v1, 2026), derive a fractional-dynamics impulse response with a power-law tail, express it through a continuous mixture of exponential modes, approximate it with a finite log-spaced bank, and use a recurrent mode update. Their FRAC mechanism additionally makes transition and read/write quantities selective. With fixed alpha and lambda and nonselective mode coefficients, its memory bank reduces to the same finite exponential-mode mechanism used by K9. This is a restricted-component relation, not identity with the full selective FRAC architecture.

The operator overlap can be stated conditionally. Freeze a FRAC mode bank so
that its discrete dynamics are

    s^F_(t,m) = rho_m s^F_(t-1,m) + kappa_m u_t,
    h^F_t = sum_m d_m s^F_(t,m),

with zero initial state, positive kappa_m and d_m, and no direct feedthrough.
For a matching set of K9 parameters, set lambda_m = rho_m,
a_m = d_m kappa_m, and
s^K_(t,m) = sqrt(a_m) s^F_(t,m) / kappa_m. Then

    s^K_(t,m) = lambda_m s^K_(t-1,m) + sqrt(a_m) u_t,
    sum_m sqrt(a_m) s^K_(t,m) = h^F_t.

The equalities follow by substituting the state-coordinate scaling into the
FRAC recurrence. Thus fixed-coefficient mode-bank filters have an exact
input-output intersection when their mode factors and positive write/read
products match. This is not equality of the complete parameterized model
classes: FRAC ties rates and coefficients to a fractional kernel and a
geometric bank, while K9 leaves its quadrature and readout unspecified.
FRAC's token-selective controls, learned mode routing, convolutional
surrounding block, and optional direct path are not represented by this
fixed K9 filter. The proof concerns the filter operator, not novelty of
K9's additional standard feature-inner-product kernel.

Li et al., *FRACTAL: SSM with Fractional Recurrent Architecture for Computational Temporal Analysis of Long Sequences* (arXiv:2605.08833v1; ICML 2026), define a normalized fractional power-law measure, derive Jacobi/HiPPO projection states, relax the time-varying system to an LTI SSM, and diagonalize it for a multi-scale scan architecture. This is direct adjacent prior art for fractional-memory and multi-mode SSM construction. The unaugmented real diagonal LTI filter has an input-output intersection with K9's general fixed-readout exponential bank when its rates and coefficients are matched; this is restricted filter-family overlap, not equivalence to FRACTAL's original LTV projection or complete architecture. The paper does not formulate a Mercer sequence-history kernel as its learning mechanism. Its finite projection coordinates could be viewed as a feature map on continuous histories, but the paper does not establish the project's operative-kernel and learning-rule conditions; this screen does not assign FRACTAL a formal KSKBL Kernel-Based eligibility verdict.

The equation-level review also found version-scoped internal issues in the arXiv v1 text: main-text Eq. (8) omits the fractional rational term included in Appendix F Eq. (47); Appendix F Eq. (48)'s ordinary weighted inner products diverge at the right endpoint for every `alpha > 0`; the degree-preservation argument for the rational term does not establish the claimed lower-triangular matrix; and the main-text zero-order-hold input coefficient has the opposite sign from Appendix H Eq. (59) and the direct integral of Eq. (11). A regularized formulation might repair or replace the matrix statements, but the v1 equations do not define one; the source's implementation was not checked. These issues do not negate the paper's prior-art status or establish a novelty opportunity. The full derivation, exact endpoint argument, and limits are in `research/FRACTAL_PRIOR_ART_AUDIT.md`.

### Variable-order fractional retention

Mlaiki's VORT (arXiv:2605.08966v1, 2026) approximates
Grünwald–Letnikov power-law weights by positive exponential modes and updates
each fixed-order mode with a one-step recurrence. With one fixed bank and
matched decay and write coefficients, this state-update component intersects
K9's mode recurrence. The target weights differ: VORT uses
`Gamma(j + alpha) / (Gamma(alpha) Gamma(j + 1))`, whose tail is
`j^(alpha - 1) / Gamma(alpha)`; K9 uses `(1 + j)^(-beta)`. Setting
`beta = 1 - alpha` matches the asymptotic exponent after a scale adjustment,
not the finite-lag sequence. VORT's full mechanism also routes tokens among
fractional-order banks and performs query-key associative retrieval, so it is
not equivalent to K9 and its retrieval does not meet KSKBL's Keyless
criterion.

The VORT paper's reported SOE approximation theorem is not treated as a
validated bound here. Its displayed Laplace density shifts the GL coefficients
by one lag; the proposed lower-tail cutoff fails a stated uniform bound for
`alpha = 1/2`, `T = 2`, and `epsilon = 0.01`; and the log-change quadrature
coefficient appears to omit a Jacobian. The equation checks are recorded in
`research/VORT_PRIOR_ART_AUDIT.md` and P151. They do not imply that corrected
SOE approximation is impossible.

Cui et al.'s NvoFDE (AAAI-25, 2025) occupies the broader adaptive
fractional-order component: its order depends on time and hidden features,
and its fractional integral update incorporates past hidden features.
Huang et al. (2020) also study variable-order fractional discrete-time
recurrent neural networks. These are not exact equivalence claims for K9's
finite exponential bank or for the complete source models; they rule out
treating adaptive fractional order alone as a new memory principle.
LOFT-RNN is a further, temporally ambiguous adjacent source whose accessible
abstract states an \(O(N^2d)\) untruncated-history cost. The source limits
and comparison are recorded in `research/LOFT_RNN_PRIOR_ART_AUDIT.md` and
P192. NvoFDE's variable-order Caputo and fractional-integral branches are
not generic inverses; do not transfer their recurrence or solver claims
across those formulations (P193,
`research/NVOFDE_VARIABLE_ORDER_OPERATOR_AUDIT.md`).

### Sharp forecast-risk approximation for algebraic mode banks

Song (2026, arXiv:2610.08816v2, revised 2026-11-25) proves matching
root-exponential upper and lower excess forecast-risk bounds for the target
`a_j = c j^(-alpha)`, `alpha > 1`, over finite-context `r`-dimensional
linear-state filters in a stable regular-spectrum stationary forecasting
model. The diagonal `r`-mode exponential family is included. The upper
construction uses positive exponential quadrature; the lower bound uses the
rank constraint on finite Hankel matrices generated by an `r`-state linear
system and the target Hankel operator's singular-value scale. Consequently,
the optimal state count for excess forecast risk `tau` is
`Theta_alpha(log^2(1 / tau))` as `tau` tends to zero. The theorem is a
forecast-risk result, not a uniform coefficient-error guarantee.

K9 indexes its lag response from zero as `w_l = (1 + l)^(-alpha)` for
`l >= 0`. Aligning it with the one-step forecast convention in Song gives
`a_j = w_(j - 1) = j^(-alpha)` for `j >= 1` (with the target scale absorbed
in the readout). Explicitly,

    a_j = w_(j - 1) = (1 + j - 1)^(-alpha)
        = j^(-alpha)
        = 1 / Gamma(alpha) * integral_0^infinity
          t^(alpha - 1) exp(-j t) dt.

Thus, for `alpha > 1`, the K9 fixed linear-filter component falls in the
target family and diagonal state class covered by Theorem 1, under that
paper's stationary-process and regular-spectrum assumptions. K9 allowed
`alpha > 0`, so this theorem does not cover its `0 < alpha <= 1` settings.
The result does not transfer to arbitrary inputs, token cross-entropy, a
learned K9 feature map, or its explicit history-kernel learning procedure. It
also does not select K9's quadrature nodes or validate a finite bank for a
specified application horizon.

This is direct target-specific prior art for the state-count/forecast-risk
question K9 motivated. It is not complete-model equivalence, a K9-specific
learning rule, or a KSKBL contribution. The proof, constants, and reported
experiments were not independently reproduced; the official v2 theorem,
assumptions, and relevant appendix were inspected.

### Recurrent kernels and state-induced history kernels

The K9 kernel is the direct-sum inner product of recurrent history features. Tino (2020) studies sequence kernels induced by linear reservoir states, and Al-Shedivat et al. (2017) learn recurrent sequence embeddings inside kernel methods. A state-induced positive-definite kernel is therefore an established construction. K9 does not identify a distinct estimator, objective, or capability beyond the finite-mode state.

### Adjacent update and scan mechanisms

Yin et al., *Efficient Sparse Selective-Update RNNs for Long-Range Sequence Modeling* (arXiv:2603.02226v2, 2026), use neuron-wise binary updates to preserve exact identity across selected time steps. This is not K9's recurrence, but it closes off generic event-selective identity updates as a novelty claim.

Sun et al.'s RetNet uses distinct fixed exponential decay factors across retention heads to cover multiple time scales. Its recurrent state contains content-dependent key/value writes and query-dependent reads, so this is prior art for multi-timescale exponential retention, not equivalence to K9's keyless scalar filter.

Yau et al., *Sequential-Parallel Duality in Prefix-Scannable Models* (ICLR 2026), characterize a broad class of sequentially decoded / parallelly evaluated models, including associative state updates, and extend it to prefix-scannable aggregation functions. Therefore, affine scan composition, chunking, or parallel/sequential duality alone is not a K9 contribution.

Lee et al., *How Linear Attention Remembers* (arXiv:2609.33093v1, 2026), analyze shared recurrent state, content-dependent writes, and query-time read paths in GLA and GDN. Their read paths use queries and thus do not meet KSKBL's operational Keyless definition, but the study is relevant evidence that fixed-state storage and selective access are separate questions. It is not a K9 algorithm and is not asserted equivalent to one.

### Exact overlap and disposition

K9's central update is a diagonal linear state-space system with M modes. Setting M = 1 gives the K0 one-pole recurrence. The power-law motivation and finite exponential-mode approximation overlap FRAC's fractional-memory construction; the state-induced kernel is a standard recurrent-feature kernel. Song's Theorem 1 additionally gives a matching state-count/forecast-risk exponent for K9's aligned power-law target under a specified stationary forecasting model and linear-state class. K9 did not derive that theorem, select a corresponding finite bank, or establish a distinct kernel-learning capability. PSM prior art also occupies the generic parallel-scan/chunking axis.

**Decision: Rejected as a KSKBL core before implementation.** This finding concerns the proposed memory mechanism, not identity of the complete K9 sketch with every cited architecture. No PyTorch core, candidate correctness suite, benchmark, or learning experiment was created. An isolated NumPy witness checks only the conditional state-coordinate identity and finite Gram-matrix behavior; it is not evidence of originality or general algorithm correctness. No result is claimed.

## Known limitations and next research constraint

- No K9-specific finite-mode bank, M-selection rule, or horizon-specific coefficient-error bound was derived. Song's prior theorem gives an asymptotic forecast-risk rate only under its stated stationary-process, spectrum, and linear-state assumptions.
- No distribution family or empirical failure of a resource-matched baseline was established.
- The kernel readout is a standard feature inner product; it gives no independent learning mechanism.
- A query-conditioned read over individual mode contents would move toward content-addressed retrieval and violate the project-specific Keyless definition unless the interface were carefully specified.
- A later candidate must derive a task-specific learning operator whose contribution is not just a new lag profile, multi-timescale state bank, state-induced kernel, or scan schedule.

## Isolated numerical witness

The script verify_fixed_bank_equivalence.py uses NumPy 2.5.5 under Python
3.14.7. It checks the derived state rescaling for a fixed positive mode bank
and computes a Gram matrix from explicit K9 prefix features. The command

    .venv\Scripts\python.exe research\candidates\K9\verify_fixed_bank_equivalence.py

reported a maximum state error of \(4.44\times10^{-16}\), a maximum
input-output error of \(2.22\times10^{-16}\), and a minimum Gram eigenvalue
of \(-7.78\times10^{-14}\). The small negative eigenvalue is consistent with
floating-point roundoff at this scale. The analytic PSD argument remains the
feature-inner-product proof above. This finite diagnostic neither establishes
a uniform approximation bound nor tests learning, performance, or originality.

## References and access record

- Kobyzev et al. (2026), [Fractional State Space Transition for Long Sequence Modeling](https://arxiv.org/html/2609.36314), arXiv:2609.36314v1. Full official HTML inspected, including the nonnegative diffusive representation, finite sum-of-exponentials approximation theorem, discretized mode recurrence, and selective read/write equations.
- Li et al. (2026), [FRACTAL](https://arxiv.org/abs/2605.08833v1), arXiv:2605.08833v1 and PMLR 306. Official arXiv v1 full HTML inspected for Eqs. (4)–(13), (47)–(48), and Appendices B–H. The endpoint divergence and equation mismatch are independently derived in `FRACTAL_PRIOR_ART_AUDIT.md`; the intended regularized operator, proofs, code, and experiments were not reproduced. The PMLR record was checked for publication metadata.
- Sun et al. (2023), [Retentive Network](https://arxiv.org/html/2307.08621), arXiv:2307.08621v4. Full official HTML inspected, including recurrent retention and multi-scale decay.
- Yin et al. (2026), [Efficient Sparse Selective-Update RNNs](https://arxiv.org/html/2603.02226), arXiv:2603.02226v2. Full official HTML inspected, including the binary identity-carry update.
- Yau et al. (2026), [Sequential Parallel Duality in Prefix Scannable Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4fef2f009c960581664363987fbe34d5-Abstract-Conference.html), ICLR 2026. Official proceedings abstract inspected.
- Lee et al. (2026), [How Linear Attention Remembers](https://arxiv.org/html/2609.33093), arXiv:2609.33093v1. Full official HTML inspected for the analytical state decomposition and causal read/write study.
- Tino (2020), [Dynamical Systems as Temporal Feature Spaces](https://jmlr.org/papers/v21/19-589.html), JMLR 21(44). Official full text inspected for recurrent state-induced sequence kernels.
- Al-Shedivat et al. (2017), [Learning Scalable Deep Kernels with Recurrent Structure](https://jmlr.org/papers/v18/16-498.html), JMLR 18(82). Official full text inspected for learned recurrent embeddings in kernel methods.
- Nabil Mlaiki (2026), [VORT: Adaptive Power-Law Memory for NLP Transformers](https://arxiv.org/abs/2605.08966v1), arXiv:2605.08966v1. Official arXiv v1 HTML inspected for the GL weight, SOE bank recurrence, routing, retrieval, and displayed theorem equations. The SOE truncation and coefficient equations have scoped inconsistencies documented in `research/VORT_PRIOR_ART_AUDIT.md`; results and experiments were not reproduced.
- Wenjun Cui et al. (2025), [Neural Variable-Order Fractional Differential Equation Networks](https://arxiv.org/abs/2503.16207), AAAI-25. The official proceedings PDF was inspected for the time/hidden-feature-dependent order and history-integral update. Results were not reproduced.
- Lan-Lan Huang, Ju H. Park, Guo-Cheng Wu, and Zhi-Wen Mo (2020), [Variable-order fractional discrete-time recurrent neural networks](https://doi.org/10.1016/j.cam.2019.112633), *Journal of Computational and Applied Mathematics* 370, 112633. The publisher record and indexed article excerpts were checked; the complete proof and implementation were not audited in this screen.
- Grienggrai Rajchakit et al. (2027 issue), [Learnable-order fractional recurrent networks: Structured identification of memory in non-stationary sequences](https://doi.org/10.1016/j.neunet.2026.109537), *Neural Networks* 205, 109537. The accessible abstract describes a hidden/input-conditioned order and an \(O(N^2d)\) untruncated-history cost. DOI deposit and secondary abstract dates precede the issue date, but the publisher online-first date is unresolved and full-text access failed. See P192.
- Yuheng Song (2026), [The Cost of Long Memory: State, Context, and Stability Complexity in Sequence Models](https://arxiv.org/abs/2610.08816v2), arXiv:2610.08816v2, revised 2026-11-25. Official v2 HTML inspected for Theorem 1, the finite-context linear-state class, and Appendix B.9. The target comparison here uses Theorem 1 after aligning K9's zero-based lag index with the one-based forecast index. Proofs, constants, and reported experiments were not independently reproduced.

Searches were targeted at the identified mechanism and do not establish
global novelty. Reported paper results were not reproduced.
