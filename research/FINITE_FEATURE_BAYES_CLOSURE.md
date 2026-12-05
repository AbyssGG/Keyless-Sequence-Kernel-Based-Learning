# Finite-feature closure under Bayesian likelihood updates

## Status

- Date: 2026-12-05.
- Phase: 2, mathematical design constraint.
- Candidate: None. This result does not open K16.
- Disposition: Scoped elementary obstruction; not a new theorem claim or
  algorithm.
- Human review: Pending.

This note asks whether a finite-dimensional vector of expectations can
represent an exact Bayesian likelihood update for every prior in a continuous
latent space. It studies both linear updates of unnormalized moments and
arbitrary deterministic updates of normalized moments. The result narrows
this representation family. It does not rule out nonlinear state encoders,
sufficient statistics for restricted processes, approximate filters, or
general learned sequence models.

## Problem and assumptions

Let \(X\) be a nonempty compact metrizable space, and let
\(L:X\to(0,\infty)\) be continuous with infinite image. A fixed observation
multiplies an unnormalized prior measure \(q\) by \(L\), producing
\[
  q'(dx)=L(x)q(dx).
\]
Repeated copies of that observation produce \(L^nq\). This is a static-latent
Bayesian correction model: no latent transition is included.

Choose continuous test functions \(\phi_1,\ldots,\phi_d\in C(X)\), with
\(1\in V:=\operatorname{span}\{\phi_1,\ldots,\phi_d\}\), and define the
unnormalized moment state
\[
  m_i(q)=\int_X\phi_i(x)q(dx),\qquad i=1,\ldots,d.
\]
Write \(\mathcal{P}(X)\) for the Borel probability measures on \(X\). The
prior class is \(\mathcal{P}(X)\). For the
unnormalized proposition, it is enough that the allowed prior class be weakly
dense in these measures, because all integrands in the identity are
continuous. The normalized-moment proof below is stated for all Borel
probability measures; a density-restricted version requires additional
assumptions that preserve its full-support perturbations.

## Linear unnormalized moments

There is no finite-dimensional space \(V\subset C(X)\) containing the
constant function for which a fixed matrix \(A\in\mathbb{R}^{d\times d}\)
satisfies
\[
  m(Lq)=A m(q)
  \quad\text{for every Borel probability measure }q.
\]

This proposition concerns an exact *linear update of unnormalized linear
moments* over an unrestricted prior class. It is not a no-go theorem for
every finite-dimensional Bayesian filter.

## Normalized moments with arbitrary deterministic updates

The same obstruction also rules out a nonlinear update function when the
stored state remains a finite vector of normalized linear moments. A
full-support Borel probability measure exists on every nonempty compact
metrizable space. Let \(V\subset C(X)\) be finite-dimensional with \(1\in V\)
and \(\dim V\geq2\). For a basis \(v_1=1,v_2,\ldots,v_d\), define
\[
  S_V(p)=\left(\int_X v_i(x)p(dx)\right)_{i=1}^d,
  \qquad
  \Psi_L(p)(dx)=\frac{L(x)p(dx)}{\int_X L\,dp}.
\]
There is no deterministic map
\(F:\{S_V(p):p\in\mathcal{P}(X)\}\to\mathbb{R}^d\), with no linearity or
continuity assumption, such that
\[
  S_V(\Psi_L(p))=F(S_V(p))
  \quad\text{for every Borel probability measure }p.
\]

### Proof for normalized moments

Suppose such an \(F\) exists. Fix a full-support probability measure
\(\mu\). Let \(f\) be a bounded function satisfying
\(\int_X v f\,d\mu=0\) for every \(v\in V\). For sufficiently small
\(|\epsilon|\),
\(p_\epsilon=(1+\epsilon f)\mu\) is a probability measure and
\(S_V(p_\epsilon)=S_V(\mu)\). Therefore each updated moment is constant in
\(\epsilon\). Set
\[
  c_i(\mu)=\frac{\int_X L v_i\,d\mu}{\int_X L\,d\mu}.
\]
Differentiating the explicit posterior moment at zero gives
\[
  \int_X L(v_i-c_i(\mu))f\,d\mu=0.
\]
Bounded functions orthogonal to the finite-dimensional space \(V\) are dense
in its orthogonal complement in \(L^2(\mu)\): truncate an orthogonal
function and correct the finitely many feature integrals using the invertible
Gram matrix of a basis of \(V\). Hence
\(L(v_i-c_i(\mu))\in V\) in \(L^2(\mu)\). Both sides are continuous, and
\(\mu\) has full support, so this inclusion holds pointwise.

Choose a nonconstant coordinate \(v_j\), which exists because
\(1\in V\) and \(\dim V\geq2\). There are \(x,y\in X\) with
\(v_j(x)\ne v_j(y)\). For any full-support probability \(\lambda\), the
measures
\(\mu_x^\delta=(1-\delta)\delta_x+\delta\lambda\) and
\(\mu_y^\delta=(1-\delta)\delta_y+\delta\lambda\) have full support. As
\(\delta\downarrow0\), their values of \(c_j\) tend to \(v_j(x)\) and
\(v_j(y)\), respectively. For sufficiently small \(\delta>0\), the values
differ. Applying the pointwise inclusion at both measures and subtracting
shows that \(L\in V\). Applying it to each \(i\) then gives \(Lv_i\in V\),
so \(M_LV\subseteq V\). Since \(1\in V\), all powers \(L^n\) would lie in
\(V\). If a finite linear combination of these powers vanished, a
polynomial would vanish on the infinite set \(L(X)\). A nonzero polynomial
has only finitely many roots, so the powers are linearly independent. This
contradicts finite-dimensionality of \(V\).

The argument does not differentiate \(F\). It uses only the fact that equal
current moment states must produce equal next moment states. Thus an
arbitrarily nonlinear update cannot repair collisions in a finite linear
moment representation for this unrestricted prior class.

### Proof for the unnormalized update

Assume such an \(A\) exists. For each coordinate \(i\) and every probability
measure \(q\),
\[
  \int_X L(x)\phi_i(x)q(dx)
  =\sum_{j=1}^d A_{ij}\int_X\phi_j(x)q(dx).
\]
Taking \(q=\delta_x\) for arbitrary \(x\in X\) gives
\[
  L\phi_i=\sum_{j=1}^d A_{ij}\phi_j
  \quad\text{pointwise on }X.
\]
Thus multiplication by \(L\), denoted \(M_Lf=Lf\), leaves \(V\)
invariant. Since \(1\in V\), invariance implies \(L^n=M_L^n1\in V\) for
every integer \(n\geq0\).

If finitely many powers were linearly dependent, a nonzero polynomial \(P\)
would satisfy \(P(L(x))=0\) for every \(x\in X\). Then \(P\) would vanish
on the infinite set \(L(X)\), which is impossible for a nonzero polynomial.
Therefore \(1,L,L^2,\ldots\) are linearly independent, contradicting
finite-dimensionality of \(V\). The contradiction proves the proposition.

Equivalently, an exact linear moment update requires an invariant feature
space for the likelihood multiplication operator. A continuous likelihood
with infinite image has no such finite-dimensional invariant space containing
the constant function. A nonconstant continuous likelihood on a connected
domain is one sufficient case, but connectedness is not required.

### Exact finite-image control

The infinite-image condition is substantive. Suppose instead that the
continuous likelihood has the finite image
\(L(X)=\{\ell_1,\ldots,\ell_m\}\), with distinct \(\ell_r>0\). The sets
\(E_r=L^{-1}(\{\ell_r\})\) are clopen, so their indicator functions are
continuous. The finite moment state \(s_r=p(E_r)\) updates exactly as
\[
  s'_r=\frac{\ell_r s_r}{\sum_{u=1}^m\ell_u s_u},
  \qquad r=1,\ldots,m.
\]
This is an exact \(m\)-coordinate normalized Bayesian update for every
prior. It is a scope control, not a KSKBL mechanism or a learning result.

### Finite observation alphabets

The same argument gives a simultaneous criterion for a finite observation
alphabet `Y`. For each `y in Y`, let `L_y: X -> (0, infinity)` be continuous,
and define the likelihood profile `Lambda(x) = (L_y(x))_{y in Y}`. An exact
normalized update of moments from a fixed space `V subset C(X)`, with
`1 in V` and `dim(V) >= 2`, for every prior and every observation requires
`M_{L_y} V subset V` for each `y`. Apply the normalized-moment argument
above separately to each observation likelihood. If any `L_y(X)` is
infinite, its powers are linearly independent, so no such finite-dimensional
`V` exists. The unnormalized linear-update result has the same obstruction
without the `dim(V) >= 2` qualification.
The constant-only normalized state `V = span{1}` is a degenerate exception:
its state is always one and it closes for every likelihood, but it carries no
information about the prior or predictions that depend on the latent value.
As in the preceding result, this is a static-latent update and excludes
prediction transitions between observations.

If the joint profile image is finite, say
`Lambda(X) = {a_1, ..., a_m}`, let `E_r = {x: Lambda(x) = a_r}`. These
sets are clopen. The space generated by polynomials in the likelihoods is
exactly `span{1_{E_1}, ..., 1_{E_m}}`: polynomial interpolation on the finite
set of distinct profile vectors separates each cell. It is the smallest
common invariant linear-moment space containing the constants and has
dimension `m`. The normalized cell masses have one sum constraint and update
for observation `y` by

```text
q_r_next = a_r[y] * q_r / sum_s(a_s[y] * q_s)
```

This state tracks only the quotient by identical likelihood profiles. It
recovers an expected target `g(x)` only when that target is constant on each
cell; it is not a full posterior representation for arbitrary targets.

For the minimality statement, for each pair of distinct profiles `a_r` and
`a_s`, choose a coordinate `y(r, s)` on which they differ. The polynomial

```text
P_r(z) = product_{s != r} (
    (z[y(r, s)] - a_s[y(r, s)])
    / (a_r[y(r, s)] - a_s[y(r, s)])
)
```

equals one at `a_r` and zero at every other profile. Thus
`P_r(L_y(x): y in Y) = 1_{E_r}(x)`. Any common invariant space containing
the constant function contains these products and therefore every cell
indicator. Conversely, their span is invariant under every likelihood
multiplication. This proves the claimed minimal function-space dimension.

This finite-family statement is an elementary consequence of the
multiplication-invariance condition, not a new filtering theorem or KSKBL
candidate. Ferrante and Runggaldier (1990) give close prior art for
finite-dimensional discrete-time filtering under regularity assumptions.
Their publisher abstract covers arbitrary finite state, observation, and
filter dimensions, but the full equations were not available here for an
equation-level comparison. See `PRIOR_ART.md`.

## Scope limits and counterexamples to overgeneralization

- The normalized-moment result permits an arbitrary deterministic update
  function, but the state must remain a finite vector of linear expectations
  and the update must be exact for every prior.
- Neither result rules out a general nonlinear state encoder or a nonlinear
  sufficient statistic on a restricted reachable family.
- A restricted prior family can have finite-dimensional sufficient
  statistics. K15's fixed uniform initial phase and zero-rotation control
  uses two symbol counts; those counters have growing bit width and are
  ordinary Bayesian statistics, not a kernel-learning mechanism.
- When the likelihood has a finite image, the exact partition-mass update
  above applies. Connectedness is not required; infinite image is the
  operative condition for the obstruction.
- A model with latent transitions requires invariance under the composed
  prediction and observation operators. This note analyzes only repeated
  likelihood multiplication without a transition.
- Approximate closure, finite-precision closure, prediction-risk bounds,
  gradient behavior, and computational speed are not addressed.
- A finite-rank kernel feature map is subject to this obstruction only when
  its feature coordinates form the stated linear moment state and the exact
  update is required for every prior. A positive-definite kernel alone does
  not imply this state semantics.

## Prior-art relation

Finite-dimensional recursive filtering is an established subject.
Sawitzki (1981) is an earlier and especially close result: the publisher
abstract states that, under regularity conditions, a finite-dimensional
filter system exists for a partially observable process if and only if the
conditional distributions involved form exponential families, and that the
filter equation follows from those representations. Ferrante and Runggaldier
(1990) give related necessary conditions for finite-dimensional filters in
discrete time; their publisher abstract states that the observation,
prediction, and filtering distributions must be of exponential class. The
full texts were unavailable in this review, so no equation-level equivalence
is claimed. Hazewinkel, Marcus, and Sussmann (1983) analyze nonexistence for
a specific continuous-time cubic-sensor filtering problem using realization
and Lie-algebra methods. That problem and proof are not the discrete
static-likelihood propositions above. Runggaldier and Spizzichino (2001)
define a finite-dimensional filter through closure of a selected family of
filter densities under a dynamic Bayes update, then construct sufficient
conditions for such families, including natural exponential-family cases.
Their general setup uses a latent transition and a selected reachable
distribution family; the paper also identifies classical Bayesian inference
as a special case. It does not state the all-priors finite-moment result
proved here. The paper's text was inspected through a non-publisher mirror,
with its record cross-checked against Project Euclid, JSTOR, and the authors'
institutional catalog. This is closely related prior art, not evidence of
equivalence or novelty. Brigo (1997 manuscript; published in 2000) constructs
exact finite-dimensional filters for selected nonlinear systems and
prescribed exponential families. These sources establish close historical
context and reinforce the need to state the model and reachable family. This
note applies an elementary invariant-subspace and polynomial-independence
argument to its explicitly stated setting; it makes no novelty claim and
does not establish a distinction from general finite-dimensional-filter
theory.

Barndorff-Nielsen and Pedersen (1968) prove related
Fisher–Darmois–Koopman–Pitman-type results for a fixed-size IID sample. Their
assumptions include strictly positive continuous densities and a continuous
sufficient statistic `T: X^n -> R^k`, with `k < n`. They show that the
density family is exponential of order one for `k = 1`, and of order at most
`k` under the paper's continuously differentiable-density assumption. This
theorem concerns data reduction by a sufficient statistic;
the present note concerns exact one-step updates of finite prior moments
over every prior under likelihood multiplication. The state objects and
quantifiers differ, so the result is adjacent theory, not equation-level
equivalence. The publisher PDF is scanned; the theorem scope was read from an
OCR-indexed reproduction, while bibliographic metadata was checked against
the publisher record. This access limitation is retained in the comparison.

An elementary example separates the two notions. A Bernoulli observation
with latent parameter `theta` has the one-dimensional exponential-family
sufficient statistic given by the number of positive observations. For a
single positive observation and an arbitrary prior on `[epsilon, 1]`, the
posterior moments satisfy `m_j_next = m_(j+1) / m_1`, where
`m_j = E[theta^j]`. Thus any fixed finite vector of ordinary prior moments
requires a higher moment after the update. A restricted Beta prior family
has a finite parameter update, but that is a reachable-family condition, not
closure for every prior. This example illustrates the quantifier difference;
it is not a new result or candidate.

## Research consequence

Do not spend candidate iterations on a fixed-width vector of linear moments
that claims exact Bayesian closure for all priors under a continuous
likelihood with infinite image on a compact metrizable domain. The obstruction
includes linear unnormalized updates and arbitrary deterministic updates of
normalized moments. A future proposal must leave this representation class or
change a premise explicitly, such as restricting the reachable family,
allowing controlled approximation, or defining a different sequence-learning
objective. Any such change needs its own task-level motivation, mathematical
analysis, and prior-art review.

This is a Phase 2 constraint only. K0–K15 remain rejected as KSKBL cores;
no candidate is admitted, no core implementation follows, and Phases 4–6
remain incomplete.

## Sources reviewed

- O. Barndorff-Nielsen and K. Pedersen. 1968. [Sufficient Data Reduction
  and Exponential Families](https://doi.org/10.7146/math.scand.a-10883).
  *Mathematica Scandinavica* 22, 197–202. The publisher record and scanned
  PDF were checked; theorem statements were read from an OCR-indexed
  reproduction because the publisher PDF was not text-extractable in this
  access path. Its finite-sample sufficient-statistic result is adjacent to,
  but not equivalent with, this note's all-priors moment-update proposition.
- Michiel Hazewinkel, S. I. Marcus, and H. J. Sussmann. 1983.
  [Nonexistence of finite-dimensional filters for conditional statistics of
  the cubic sensor problem](https://ir.cwi.nl/pub/10178/10178D.pdf).
  *Systems & Control Letters* 3(6), 331–340. The author-hosted manuscript
  and CWI publication record were inspected for its model, finite-filter
  definition, and Lie-algebraic scope.
- Damiano Brigo. 1997 manuscript, posted 2009.
  [A finite dimensional filter with exponential conditional
  density](https://arxiv.org/abs/0901.1952). The official arXiv source was
  inspected for its stated finite-dimensional filter constructions over
  selected process and exponential-family assumptions; it is not the same
  discrete-time model as this proposition.
- Marco Ferrante and Wolfgang J. Runggaldier. 1990. [On necessary conditions
  for the existence of finite-dimensional filters in discrete time](https://doi.org/10.1016/0167-6911(90)90083-7).
  *Systems & Control Letters* 14(1), 63–69. The publisher record and abstract
  were inspected; full text was not available. It is direct prior art for
  general necessary conditions on finite-dimensional discrete-time filters,
  but its exact relation to the two scoped propositions remains unresolved.
- Günther Sawitzki. 1981. [Finite dimensional filter systems in discrete
  time](https://doi.org/10.1080/17442508108833176). *Stochastics* 5(1–2),
  107–114. The publisher's indexed abstract was reviewed; the full text was
  unavailable. It is direct prior art for finite-dimensional discrete-time
  filtering and exponential-family characterizations. The precise relation
  to the scoped moment-update propositions remains unresolved.
- Wolfgang J. Runggaldier and Fabio Spizzichino. 2001. [Sufficient conditions
  for finite dimensionality of filters in discrete time: a Laplace
  transform-based approach](https://doi.org/10.2307/3318736). *Bernoulli*
  7(2), 211–221. The Project Euclid record and a non-publisher full-text
  mirror were reviewed. The paper constructs finite-dimensional filter-
  conjugate families under stated model assumptions; it is prior art for
  restricted-family closure, not the all-priors finite-moment proposition.

No code, dataset, external implementation, test, or experiment was produced.
