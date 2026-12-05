# VORT prior-art and equation audit

## Review status

- Review date: 2026-12-05.
- Source: Nabil Mlaiki, *VORT: Adaptive Power-Law Memory for NLP
  Transformers*, [arXiv:2605.08966v1](https://arxiv.org/abs/2605.08966v1),
  submitted 2026-05-09.
- Access: official arXiv abstract and full HTML inspected, including the
  Grünwald–Letnikov (GL) weights, sum-of-exponentials (SOE) construction,
  per-token routing, keyed retrieval, and the displayed proofs of Theorem 3.1
  and Proposition 4.2.
- Disposition: prior-art component overlap. No KSKBL candidate was opened.
- Human review: pending. This is not an originality certification.

The source is an arXiv preprint. Publication status was not checked. The
reported experiments, code, and data were not independently reproduced or
used.

## Mechanism and relation to K9

VORT defines GL weights

    w_j^(alpha) = Gamma(j + alpha) / (Gamma(alpha) Gamma(j + 1))

and describes approximating these weights by positive exponential modes. Its
per-bank state update is

    M_t^(k,s) = lambda_s^(k) M_(t-1)^(k,s)
                + c_s^(k) 1[k_t^* = k] v_t.

This fixed-mode recurrence is the same state-update component as a K9 mode
when the bank assignment is fixed and the mode decay and write coefficient
are matched. That is a restricted component intersection, not equality of
the complete models.

VORT's target and routing differ from K9. The GL weights have asymptotic tail
`j^(alpha - 1) / Gamma(alpha)`, while K9 proposes `(1 + j)^(-beta)`. Setting
`beta = 1 - alpha` matches the tail exponent after a scale adjustment, but
does not make the finite-lag coefficient sequences identical. VORT also
assigns tokens to order-specific banks and reads them with query-key features.
Its equations (13)–(16) use query and key projections and a keyed associative
retrieval accumulator. This fails KSKBL's operational Keyless requirement.
The full VORT architecture is not claimed equivalent to K9.

The shared SOE state recurrence, positive exponential representation, and
long-memory motivation are prior art. VORT's reported approximation theorem
is not used as a verified error bound in this repository because the
displayed equations and proof contain the issues below.

## Equation-level checks

### GL Laplace representation has an index discrepancy

For the displayed GL weights, the beta identity gives

    w_j^(alpha)
      = B(j + alpha, 1 - alpha) / (Gamma(alpha) Gamma(1 - alpha))
      = 1 / (Gamma(alpha) Gamma(1 - alpha))
        * integral_0^infinity exp(-j lambda)
          exp(-alpha lambda) (1 - exp(-lambda))^(-alpha) d lambda.

Equation (5) in the inspected v1 HTML includes an additional factor
`exp(-lambda)` in the density. With that factor, its integral equals
`w_(j + 1)^(alpha)`, not `w_j^(alpha)`. In particular, at `j = 0` the
integral equals `alpha`, while the definition gives `w_0^(alpha) = 1`.
The accompanying beta expression is also printed as
`B(j, 1 - alpha) / B(alpha, 1 - alpha)`, which does not equal the displayed
GL coefficient. A shifted convention could explain an intended variant, but
the equations as printed do not state that convention consistently.

### The lower-tail truncation bound in Theorem 3.1 fails as stated

Theorem 3.1 sets `lambda_min = epsilon / (2 T)` and claims
`integral_0^lambda_min rho_alpha(lambda) d lambda <= epsilon / 4` for every
`alpha` in `(0, 1)`, `epsilon` in `(0, 1)`, and `T >= 2`. For the density
printed in Equation (5), choose `alpha = 1/2`, `T = 2`, and
`epsilon = 10^(-2)`. Then `lambda_min = 0.0025` and

    rho_(1/2)(lambda)
      = exp(-3 lambda / 2) / (pi sqrt(1 - exp(-lambda))).

Since `1 - exp(-lambda) <= lambda`, for `0 < lambda <= lambda_min`,

    integral_0^lambda_min rho_(1/2)(lambda) d lambda
      >= 2 exp(-3 lambda_min / 2) sqrt(lambda_min) / pi
      ~= 0.0317.

The claimed upper bound is `epsilon / 4 = 0.0025`. At lag `j = 0`, the
omitted integral is directly part of the approximation error, so this
counterexample contradicts the stated lower-tail estimate. The proof itself
derives a different sufficient cutoff proportional to
`epsilon^(1 / (1 - alpha))`; it then asserts that `epsilon / (2 T)` suffices
for `T >= T_0(alpha)`, without a threshold depending on `epsilon`. The
asserted quantifiers do not follow from that calculation.

This finding is scoped to the displayed theorem and proof. It does not imply
that an SOE approximation is impossible; a corrected cutoff and analysis
would need to be supplied and checked.

### The log-change quadrature coefficient omits a Jacobian as printed

The proof changes variables using `u = log(lambda / lambda_min)`, so
`lambda = lambda_min exp(u)` and `d lambda = lambda du`. A Gauss–Legendre rule
with weights `omega_s` on the transformed `u` interval therefore gives mode
coefficients proportional to

    c_s = omega_s xi_s rho_alpha(xi_s),
    xi_s = lambda_min exp(u_s).

The text following Equation (10) instead prints
`c_s = omega_s rho_alpha(xi_s)`. Unless
`omega_s` is redefined to include the Jacobian, which the text does not
state, the displayed coefficient is missing `xi_s`.

### Proposition 4.2 has a normalization inconsistency

Proposition 4.2 defines

    R = sum_(m,m') pi_m pi_(m') / (lambda_m + lambda_(m')).

Its proof bounds the squared-mixture integral by this same sum, but
Equation (20) subtracts `C_f^2 R`. This is consistent only if `C_f = 1` or
if `R` was intended to omit the already-included mixture weights. The stated
definition permits general `C_f`, so the proposition and proof do not match
as printed. This issue is not needed for the recurrence-overlap finding.

## Originality-screen conclusion

The finite positive SOE mode bank and its one-step recurrent state update
occupy the same broad component family as K9. VORT's token-dependent order
assignment and query-key retrieval are distinct surrounding mechanisms, but
the latter is not Keyless under the repository definition. The source's
finite-horizon error theorem is not accepted as established by this audit;
no result from it is transferred to K9. K9 remains rejected based on the
established recurrence and kernel overlaps already recorded in its derivation.

No source code, data, figures, or reported results were copied or reproduced.
No KSKBL implementation, test, benchmark, or learning experiment was added.
See `candidates/K9/DERIVATION.md`, `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, and
P151 in `PITFALLS.md`.
