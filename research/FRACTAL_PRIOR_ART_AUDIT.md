# FRACTAL prior-art and equation audit

## Scope and disposition

- **Source:** Mengqi Li, Wensheng Lin, Jinshuai Yang, and Lixin Li,
  “FRACTAL: SSM with Fractional Recurrent Architecture for Computational
  Temporal Analysis of Long Sequences,” arXiv:2605.08833v1, submitted
  2026-05-09; accepted by ICML 2026 according to the arXiv record. The paper
  appears in PMLR 306 (2026).
- **Primary sources inspected:** [official arXiv v1 HTML](https://arxiv.org/html/2605.08833v1),
  [arXiv record](https://arxiv.org/abs/2605.08833), and
  [PMLR record](https://proceedings.mlr.press/v306/li26cx.html).
- **Screen type:** Equation-level prior-art and internal-consistency audit;
  no KSKBL candidate was opened.
- **Disposition:** FRACTAL is substantial prior art for fractional-measure,
  power-law-biased recurrent memory and its state-space realization. The
  unaugmented LTI state-space component has an input-output intersection with
  the broad fixed exponential-mode filter family in K9 under matched real
  modes and fixed reads. This is not complete-model equivalence. FRACTAL does
  not formulate a positive-definite kernel on sequence histories as the
  learning mechanism. Its finite projection coefficients can be interpreted
  as a feature map on continuous input histories, but a state-feature Gram
  interpretation alone is insufficient under the repository policy. This
  screen therefore makes no formal KSKBL Kernel-Based eligibility verdict.
  Several displayed v1 matrix equations and their proofs are internally
  inconsistent or undefined as ordinary Galerkin integrals; these findings
  are version-scoped and do not establish that a corrected fractional
  projection mechanism is impossible.
- **Candidate status:** K9 remains rejected. No candidate, source code, test,
  experiment, or originality certification was created.

## Mechanism reviewed

FRACTAL defines the normalized measure

\[
 d\mu^{(t)}(x)=\frac{1-\alpha}{t^{1-\alpha}}(t-x)^{-\alpha}\,dx,
 \qquad 0\le x\le t,\quad 0\le\alpha<1.
\]

It projects the input history onto normalized Jacobi polynomials
\(P_n^{(-\alpha,0)}(2x/t-1)\). The paper derives a time-varying state
equation with a \(1/t\) factor, then relaxes that factor to a fixed timescale
to obtain an LTI state-space model. The implementation diagonalizes a
finite-dimensional state matrix, initializes input coefficients using the
fractional projection formula, partitions modes across several fixed
singularity indices, and evaluates the recurrence with an associative scan.
The architecture also includes conventional input/output projections and a
GLU block.

The measure is normalized: substituting \(r=t-x\) gives
\((1-\alpha)t^{\alpha-1}\int_0^t r^{-\alpha}dr=1\). Its continuous-time
weight is power-law in distance from the current endpoint. This is closely
related in motivation and tail family to K9's discrete target
\((1+j)^{-\beta}\), but it is not an exact identity between the finite-lag
sequences or between the full state operators. Matching \(\beta=\alpha\)
matches a tail exponent, not the normalization, endpoint convention, or
finite-lag coefficients.

After FRACTAL's LTI relaxation and diagonalization, each real eigenmode has a
discrete decay factor \(\rho_n=\exp(-\Delta(n+1))\in(0,1)\) before the
paper's optional imaginary spectral augmentation. For a scalar input/output
filter, its impulse response is a finite sum of such exponentials with fixed
coefficients. K9's general fixed-readout form

\[
 s_{t,m}=\lambda_m s_{t-1,m}+\sqrt{a_m}u_t,\qquad
 y_t=\sum_m c_m s_{t,m}
\]

contains this scalar LTI form when mode rates match and its general fixed
readout \(c_m\) is allowed. This observation is limited to the unaugmented
real finite-mode filter component. It does not identify the LTV projection
system, the full FRACTAL block, a positive-mixture readout with
\(c_m=\sqrt{a_m}\), or any complete model class. K9 was already rejected
because its mode bank, power-law motivation, and state-induced feature kernel
did not establish a distinct learning mechanism.

## Keyless and Kernel-Based classification

The displayed FRACTAL state update and readout do not retrieve historical
tokens by comparing a current query with token-indexed keys. They are
operationally keyless under the repository's definition. They are sequence
models and are trained for sequence tasks. The paper's measure is a temporal
weighting measure, not itself a Mercer kernel on complete sequence prefixes.
Its finite Jacobi projection coefficients can be viewed as a feature map on
continuous histories and induce a finite-rank PSD Gram function. However,
`research/FOUNDATIONS.md` requires the candidate to specify the kernel domain,
the operative kernel or constrained-feature role, and a compatible learning
rule; it rejects a merely post-hoc state Gram interpretation. FRACTAL does
not make that kernel-based formulation. This screen therefore records the
Keyless overlap but leaves strict Kernel-Based eligibility unresolved rather
than inferring either a pass or a failure from terminology alone.

## Equation-level consistency findings in arXiv v1

These checks concern the displayed arXiv v1 equations. The PMLR record and
abstract were reviewed for publication metadata; the audit did not establish
that every equation is identical in a later camera-ready version.

### 1. The state-transition operator differs between the main text and Appendix F

Main-text Eq. (8) defines

\[
\mathcal L_0[P_n]=P_n+(1+\eta)P_n'.
\]

Main-text Eq. (9) then defines the Galerkin entries using this operator.
Appendix F Eq. (47), however, defines

\[
\mathcal L[P_n]=\mathcal L_0[P_n]
 +\alpha\frac{1+\eta}{1-\eta}P_n.
\]

The second term supplies the advertised fractional dependence but is absent
from the operator referenced by Eq. (9). The equations do not specify which
operator defines the claimed matrix.

### 2. Appendix F's stated ordinary Galerkin integral diverges

Appendix F Eq. (48) uses the Jacobi weight
\(w(\eta)=(1-\eta)^{-\alpha}\) and the ordinary inner product
\(\langle\mathcal L[P_n],P_k\rangle_w\). For \(0<\alpha<1\), the added
term's integrand near \(\eta=1\) is

\[
\alpha\frac{1+\eta}{1-\eta}P_n^{(-\alpha,0)}(\eta)
P_k^{(-\alpha,0)}(\eta)(1-\eta)^{-\alpha}.
\]

Both Jacobi endpoint values are positive:
\(P_j^{(-\alpha,0)}(1)=\binom{j-\alpha}{j}>0\). The integrand therefore
has a positive leading term proportional to
\((1-\eta)^{-1-\alpha}\), whose integral diverges. This holds for every
pair \(n,k\), including the diagonal. The appendix acknowledges a divergent
diagonal inner product in its proof of Theorem F.2, but Eq. (48) and the
off-diagonal quadrature prescription do not define a finite-part pairing or
state a subtraction scheme. Ordinary Gauss-Jacobi quadrature for weight
\((1-\eta)^{-\alpha}\) cannot make the additional non-integrable factor
\((1-\eta)^{-1}\) integrable.

For example, with \(n=k=0\), \(P_0=1\), and any \(\alpha>0\), the added
numerator term is

\[
\alpha\int_{-1}^{1}(1+\eta)(1-\eta)^{-1-\alpha}\,d\eta=+\infty.
\]

Thus Eq. (48), read as written with the standard weighted inner product,
does not yield the finite matrix claimed by the subsequent theorem. A
regularized weak formulation could be a different, potentially meaningful
construction, but it is not specified by these equations.

### 3. The lower-triangular proof does not follow from the displayed operator

Appendix F Lemma F.1 asserts that \(\mathcal L\) maps degree-\(n\)
polynomials to degree-\(n\) polynomials. The term
\((1+\eta)/(1-\eta)P_n(\eta)\) is rational with a pole at \(\eta=1\), not a
polynomial. It therefore does not satisfy the stated degree-preservation
premise. The claim that its projection contributes only to degrees at most
\(n\) is not proved; the displayed ordinary projection coefficients are in
fact divergent as above. Consequently, the stated argument for
\(A_{nk}=0\) when \(k>n\) is incomplete.

Appendix F Proposition F.5 also infers positive off-diagonal projection
coefficients from pointwise positivity of \((1+\eta)/(1-\eta)\). Positivity
of a function alone does not imply that all of its coefficients against
higher-degree orthogonal polynomials are positive. The divergent pairing
already prevents the displayed proposition from following as written.

### 4. The main-text zero-order-hold input coefficient has the wrong sign

For Eq. (11), \(\dot{x}=-Ax+Bu\), with constant input over a step of length
\(\Delta\), direct integration gives

\[
 x_{k+1}=e^{-\Delta A}x_k+
 A^{-1}(I-e^{-\Delta A})B u_k.
\]

The main-text discretization paragraph after Eq. (11) instead prints
\(\bar B=A^{-1}(e^{-\Delta A}-I)B\), the negative of this expression.
Appendix H Eq. (59) includes the required negative sign and is algebraically
consistent with the direct integral. The two displayed definitions disagree.
This audit does not establish which expression the implementation used.

## Research consequences

1. Do not use fractional power-law weighting, Jacobi/HiPPO projection,
   diagonalization, a multi-scale mode bank, or scan execution alone as a
   KSKBL novelty claim.
2. Keep a temporal weighting measure distinct from a Mercer kernel on
   sequences. If a future design uses an induced basis kernel, define its
   domain, positive-definiteness property, learning role, and inference-time
   effect explicitly.
3. For any fractional projection derivation, derive endpoint terms and
   operator domains before writing finite-dimensional matrix entries. Check
   integrability of every weighted inner product and define any regularization
   before asserting spectral or triangular structure.
4. Derive discretization coefficients by integrating the stated differential
   equation. Cross-check the main text, appendices, and implementation before
   using a recurrence or sign convention in an equivalence argument.
5. The identified source defects do not create a novelty opportunity. Any
   independently derived mechanism still needs its own task, kernel, causal
   computation, and prior-art screen. Do not reject a feature-space method
   solely because its authors do not use the word “kernel”; determine whether
   its specified feature map satisfies the project's operative-kernel rule.

## Reproducibility and limits

No FRACTAL code, data, figures, weights, or experiments were copied or used.
The paper's reported Long Range Arena results, numerical matrix tables,
training claims, and proofs were not reproduced. The isolated diagnostic
`research/diagnostics/verify_fractal_v1_equations.py` uses only the Python
standard library and evaluates the exact truncated integral for \(n=k=0\),
\(\alpha=0.5\). Running

```shell
.venv\Scripts\python.exe research\diagnostics\verify_fractal_v1_equations.py
```

reported values 17.2715728753, 197.1815728753, and 1997.1725728753 for
cutoffs \(10^{-2}\), \(10^{-4}\), and \(10^{-6}\), respectively. The same
run reported the direct-integral ZOH coefficient 0.0951625820 and the
main-text coefficient -0.0951625820 for \(A=1\), \(\Delta=0.1\), and
\(B=1\). This finite-cutoff witness corroborates the analytic divergence and
sign difference; it is not a substitute for the derivation, a quadrature
test, or evidence about the authors' implementation. This audit is not a full
independent reconstruction of the intended regularized fractional HiPPO
operator. Human source review remains required.
