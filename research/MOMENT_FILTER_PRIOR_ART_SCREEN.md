# Orthogonal-polynomial and moment-filter prior-art screen

**Date:** 2026-12-05  
**Screen type:** Research-direction screen; no KSKBL candidate opened.  
**Status:** Potential overlap at the component and problem-family level. No
full-model equivalence to a KSKBL candidate is claimed.

## Question screened

Could a fixed-size sequence state be formed from polynomial or orthogonal
moments and updated causally, with a kernel representation making that state
useful for sequence prediction?

This question is motivated by finite-state information retention, but the
candidate mechanism was not specified before literature review. It therefore
does not meet the candidate-registration threshold and is recorded only as a
screened direction.

## Closest reviewed work

1. Zhao and Sarmavuori, “Stochastic filtering with moment representation,”
   [arXiv:2303.13895](https://arxiv.org/abs/2303.13895), 2023. The filter
   stores moments through a selected order, derives quadrature nodes and
   weights from moment Gram/Hankel matrices, propagates the approximate
   distribution through a state transition, and applies the observation
   likelihood by quadrature reweighting. It is a recursive nonlinear
   Bayesian filter with a differentiable approximate likelihood. The paper
   states per-step costs dominated by Cholesky factorization or quadrature
   summation and notes high-dimensional quadrature growth. It is direct prior
   art for recursive moment-state filtering, not a neural sequence layer or
   an equation-level match to an unspecified KSKBL learner.
2. Bordenkircher and Niu, “Polynomial Chaos Expansion Based Nonlinear
   Filtering of Stochastic Processes,”
   [arXiv:2607.16504](https://arxiv.org/abs/2607.16504), 2026. Their
   continuous-discrete tracking filter directly recurs polynomial-chaos
   coefficients: Galerkin projection gives the prediction coefficients, and
   an LMMSE innovation update is projected back onto the basis. This is direct
   prior art for recursive coefficient-space filtering. It differs from an
   exact Bayes moment update and is scoped to a stochastic-process tracking
   model.
3. Rosić, Litvinenko, Pajonk, and Matthies, “Sampling-free linear Bayesian
   update of polynomial chaos representations,” *Journal of Computational
   Physics* 231(17), 5761–5787 (2012),
   [DOI 10.1016/j.jcp.2012.04.044](https://doi.org/10.1016/j.jcp.2012.04.044).
   The [author-affiliated University of Twente record](https://research.utwente.nl/en/publications/sampling-free-linear-bayesian-update-of-polynomial-chaos-represen/)
   describes a deterministic Galerkin/PCE representation with an algebraic
   linear Bayesian update and
   identifies the Kalman filter as a low-order case. The publisher page was
   not accessible in the current review path; the institutional record and
   indexed publisher material were checked, but this screen does not claim a
   full-text equation audit.
4. Nagel and Sudret, “Spectral likelihood expansions for Bayesian
   inference,” *Journal of Computational Physics* 309, 267–294 (2016),
   [DOI 10.1016/j.jcp.2015.12.047](https://doi.org/10.1016/j.jcp.2015.12.047);
   [arXiv:1506.07564](https://arxiv.org/abs/1506.07564). They expand the
   likelihood in orthogonal polynomials and express posterior statistics
   through the expansion coefficients. This is adjacent Bayesian spectral
   representation prior art, not a causal sequence filter.

## Mathematical relation and limits

For a finite-degree polynomial kernel
\[
k_p(x,z)=(c+x^\top z)^p,\qquad c>0,\ p\in\mathbb{N},
\]
one feature representation consists of weighted monomials up to degree
\(p\). Its kernel mean therefore encodes a finite collection of polynomial
moments. Under a likelihood \(L_y(x)>0\), posterior feature expectations
have the form
\[
\mathbb{E}[\phi(X)\mid y]
=\frac{\mathbb{E}[\phi(X)L_y(X)]}{\mathbb{E}[L_y(X)]}.
\]
Unless the products \(\phi_iL_y\) remain in the stored feature span (or a
separately established restricted-family closure applies), a degree-truncated
polynomial state is not exactly closed. Orthogonalizing or rescaling a basis
does not change its span. This is the finite-feature closure issue already
proved with explicit quantifiers in `FINITE_FEATURE_BAYES_CLOSURE.md`.

An infinite-dimensional kernel feature map does not by itself solve the
resource problem: truncating it introduces approximation, while retaining a
general exact embedding need not yield a fixed-size state. A kernel would
have to change a defined causal inference operation, and not merely provide a
new coordinate system or terminology for a moment/PCE filter.

## Adversarial assessment

- **Exact equivalence:** Not assessed. No complete KSKBL candidate was
  specified, so no full computation graph exists to compare.
- **Component overlap:** Established. Recursive moment filtering, quadrature
  from moments, direct PCE coefficient propagation, Galerkin updates, and
  orthogonal-polynomial likelihood representation all predate this screen.
- **Potential independent contribution:** Open only if a future, independently
  derived kernel materially changes the inference-time causal update and
  yields a falsifiable task-level capability beyond moment filters, PCE
  filters, and the kernel sequence/filter mechanisms already audited in
  `PRIOR_ART.md`.
- **Decision:** Do not register a candidate based only on polynomial moments,
  orthogonalization, quadrature, Galerkin projection, or attaching a kernel
  Gram matrix. This is a research constraint, not a claim that the entire
  direction is exhausted.
- **Human review:** Pending.

## Access and reproducibility limits

The Zhao–Sarmavuori and Bordenkircher–Niu arXiv HTML texts were inspected,
including their recursive equations and stated complexity. The Nagel–Sudret
arXiv abstract and official publisher record were inspected. For Rosić et
al., the publisher page was inaccessible; an author-affiliated institutional
record and indexed publisher snippets were used. No implementation, dataset,
experiment, or test was added. No global originality conclusion follows from
this targeted screen.
