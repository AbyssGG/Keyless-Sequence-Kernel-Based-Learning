# Gaussian age-kernel rank boundary

## Scope

This note derives a finite-feature capacity constraint for the Gaussian
age kernel considered in K16. It also identifies an exact bounded-age
count-state implementation of K16's empirical estimator. Neither result is
a new sequence-learning algorithm or a general impossibility theorem for
nonlinear recurrent states.

## Kernel and rank result

Let the age domain be \(\mathbb{N}_0\), let \(\gamma>0\), and define

\[
k_\gamma(a,b)=\exp(-\gamma(a-b)^2).
\]

For distinct ages \(a_1,\ldots,a_m\) and any real coefficients
\(c_1,\ldots,c_m\), the Gaussian Fourier identity gives

\[
\begin{aligned}
\sum_{i,j=1}^{m}c_i c_j k_\gamma(a_i,a_j)
&=\frac{1}{2\sqrt{\pi\gamma}}
  \int_{\mathbb{R}} e^{-\omega^2/(4\gamma)}
  \left|\sum_{i=1}^{m}c_i e^{i\omega a_i}\right|^2
  \,d\omega.
\end{aligned}
\]

The integrand is nonnegative and the weight is strictly positive. If the
integral is zero, then the exponential polynomial
\(p(\omega)=\sum_i c_i e^{i\omega a_i}\) vanishes for every real
\(\omega\). Its derivatives of orders \(r=0,\ldots,m-1\) at zero satisfy

\[
\sum_{i=1}^{m} c_i (i a_i)^r=0.
\]

The coefficient matrix is a Vandermonde matrix on the distinct ages, so it
is nonsingular. Therefore \(c_i=0\) for every \(i\). Every finite Gram
matrix on distinct ages is strictly positive definite and has rank \(m\).
This is the standard strict-positive-definiteness property of the Gaussian
radial basis kernel; Micchelli gives a Fourier-based strict-positivity
argument for Gaussian distance matrices.

Suppose a feature map
\(\phi:\mathbb{N}_0\to\mathbb{R}^{H}\) represented this kernel exactly:

\[
k_\gamma(a,b)=\langle\phi(a),\phi(b)\rangle
\quad\text{for all }a,b\in\mathbb{N}_0.
\]

For any \(m\) distinct ages, the Gram matrix would factor as
\(\Phi^\top\Phi\), so its rank would be at most \(H\). Choosing
\(m=H+1\) contradicts the rank-\(m\) result. Thus the Gaussian age kernel
has no exact finite-dimensional feature map on the unbounded integer age
domain.

If age is externally capped at \(A_{\max}\), the domain contains only
\(A_{\max}+1\) points. Its Gaussian Gram matrix is strictly positive
definite, so the minimum exact feature dimension is \(A_{\max}+1\): a
Cholesky factor gives an embedding in that dimension, and full rank rules
out a smaller one.

## Exact bounded-age statistics for K16

For transitions \((a_i,z_i)\), with event indicator \(z_i\in\{0,1\}\), and
a fixed age cap \(A_{\max}\), define

\[
E_r=\sum_i \mathbf{1}\{a_i=r\}z_i,\qquad
R_r=\sum_i \mathbf{1}\{a_i=r\},\qquad
0\leq r\leq A_{\max}.
\]

Then the K16 kernel estimate can be evaluated exactly as

\[
\widehat h(a+1)=
\frac{\sum_{r=0}^{A_{\max}} k_\gamma(a,r)E_r}
     {\sum_{r=0}^{A_{\max}} k_\gamma(a,r)R_r},
\]

whenever the denominator is positive. Each new transition updates only
\(E_a\) and \(R_a\). This is an exact online implementation for the capped
age domain. After \(n\) observations, it stores \(2(A_{\max}+1)\) scalar
counters, each at most \(n\), so the table uses
\(O(A_{\max}\log(n+1))\) bits. It is \(O(A_{\max})\) machine words in a
word-RAM model whose word width is at least \(\lceil\log_2(n+1)\rceil\).
Each observation updates two counters in constant word operations. A
prediction uses \(O(A_{\max})\) kernel evaluations and arithmetic operations,
assuming fixed-cost scalar arithmetic; exact numeric bit complexity depends
on the chosen representation and precision. The number of counter slots is
independent of \(n\), but their bit width is not.

The count table is the standard sufficient statistic for a discrete
conditional event-rate estimate. It makes no distinct learning-rule or
kernel-estimation contribution. When age is unbounded, no fixed cap covers
all possible ages, and the Gaussian kernel's exact feature rank grows
without bound.

## Limits of the result

The rank argument rules out an exact finite-dimensional feature map for
this Gaussian kernel on all nonnegative integer ages. It does not rule out:

- finite-dimensional approximations with a stated error tolerance;
- exact models on a bounded age domain;
- kernels with finite rank on the chosen domain;
- nonlinear state encoders and decoders that do not factor this kernel
  through a finite-dimensional feature map;
- task-specific process assumptions that restrict reachable ages or
  sufficient statistics.

The result therefore cannot prove that every fixed-dimensional state fails
to reproduce K16's predictions. It only establishes the feature-rank
boundary and the exact memory cost of a capped count-table realization.

## Research disposition

This is a scoped Phase 2 design constraint for K16. It does not change K16's
Rejected status: recursive kernel hazard estimation and kernel-weighted
survival readouts remain established prior art. No KSKBL candidate, core
implementation, test suite, or learning experiment was created.

## Reference

- Charles A. Micchelli. 1986. “Interpolation of scattered data: Distance
  matrices and conditionally positive definite functions.”
  *Constructive Approximation* 2(1), 11–22.
  [https://doi.org/10.1007/BF01893414](https://doi.org/10.1007/BF01893414).
  The inspected primary full text is available at
  [Micchelli's paper PDF](https://pages.stat.wisc.edu/~wahba/stat860public/pdf1/micchelli.interpolation.86.pdf).
