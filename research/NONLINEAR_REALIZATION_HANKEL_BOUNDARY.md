# Ordinary Hankel rank and nonlinear sequence states

## Status

- **Record type:** Phase 1–2 mathematical boundary after P184.
- **Candidate:** None; K19 is not opened.
- **Disposition:** A direct counterexample shows that ordinary word-Hankel
  rank is not a state-dimension invariant for general nonlinear-readout
  recurrences. This elementary calculation is not claimed as a new theorem.
- **Human review:** Pending.
- **Scope:** Exact-real scalar state, deterministic recurrence, and scalar
  sequence readout. No finite-precision memory or learning claim follows.

## Question

P184 uses the Markov-parameter Hankel matrix for finite-dimensional linear
time-invariant (LTI) filters. Can its rank/minimal-dimension conclusion be
applied to nonlinear state recurrences or nonlinear readouts?

## Counterexample

Let the token space be the binary alphabet \(\{0,1\}\). For a word
\(w=(x_1,\ldots,x_T)\), define a scalar recurrent state and output by

\[
s_0=0,\qquad s_t=2s_{t-1}+x_t,\qquad f(w)=\exp(s_T^2).
\]

This is an exact one-dimensional state realization. It is order-sensitive:
\(s((0,1))=1\), while \(s((1,0))=2\), so their outputs differ.

Define the ordinary word-Hankel matrix by
\[
H_f(p,q)=f(pq),
\]
where \(pq\) denotes concatenation. Fix any positive integer \(n\), and
choose \(r=\lceil\log_2(n+1)\rceil\). For each
\(i,j\in\{1,\ldots,n\}\), let \(p_i\) be a binary representation of
\(i\) and let \(q_j\) be the length-\(r\) binary representation of
\(j\), padded on the left with zeros when needed. Then \(s(p_i)=i\),
\(s(q_j)=j\), and appending the \(r\)-token suffix gives
\(s(p_iq_j)=2^r i+j\). The resulting \(n\times n\) submatrix is
\[
H_{ij}=\exp((2^r i+j)^2)
=\exp(2^{2r}i^2)\exp(j^2)\exp(2^{r+1}ij).
\]
Removing nonzero row and column scale factors leaves
\[
M_{ij}=\exp(2^{r+1}ij)=z_i^j,
\qquad z_i=\exp(2^{r+1}i).
\]
The numbers \(z_i\) are distinct and nonzero. Factoring \(z_i\) from each
row reduces this determinant to a Vandermonde determinant, so
\[
\det(M)=\left(\prod_{i=1}^n z_i\right)
\left(\prod_{1\le i<k\le n}(z_k-z_i)\right)\ne0.
\]
Thus the ordinary word-Hankel matrix has rank at least \(n\) for every
positive integer \(n\), and therefore has infinite rank, despite the
one-coordinate recurrence.

## Interpretation and limits

The ordinary word-Hankel rank/minimal-dimension result is tied to a specified
linear realization class, such as linear weighted automata or LTI systems.
It is not a general lower bound on the number of coordinates in an arbitrary
nonlinear state realization. Nonlinear system theory uses class-dependent
realization notions and generalized Hankel constructions; for example,
Arbib and Manes treat linear, bilinear, automata, and other adjoint systems
in a generalized framework. The counterexample does not contradict those
results and does not show that generalized invariants are unavailable.

The scalar \(s_t\) is an exact integer-valued state, not a constant-bit
memory claim. For a binary stream of length \(T\), its value can require
\(T\) bits. State-coordinate count, numeric precision, and total persistent
storage must be reported separately.

The example specifies no positive-definite sequence kernel, kernel-dependent
learning rule, or resource-matched advantage. It is not a KSKBL candidate.
Its only use here is to prevent applying P184 outside the LTI/linear
realization assumptions. Any future nonlinear candidate still needs its own
operative kernel definition, learning objective, resource accounting, and
equation-level prior-art review.

## Prior art reviewed

- Arbib and Manes' 1980 paper defines generalized Hankel matrices for
  adjoint systems and states that its framework covers linear and bilinear
  systems, automata, and group systems. The SIAM publisher abstract and a
  1977 University of Massachusetts technical-report version were inspected.
  The full 1980 journal text was not available through the publisher page.
- Fliess' 1974 paper on Hankel matrices is cited in that work as a source for
  bilinear-system Hankel constructions; its full text was not inspected in
  this pass.
- Sussmann (1976) studies existence and uniqueness of minimal realizations
  for real-analytic nonlinear systems under stated manifold and complete-
  vector-field assumptions. The bibliographic record and abstract were
  inspected; the full text was not available in this pass.
- Kotta, Moog, and Tõnso (2018) study minimal realizations for a specified
  class of time-varying nonlinear systems. The publisher abstract and
  institutional bibliographic record were inspected; the full paper was
  not available in this pass.

This is a targeted boundary check, not a survey of nonlinear realization
theory and not evidence that the example's elementary recurrence is novel.

## Research disposition

Do not open K19 from this example. Preserve the P184 LTI result with its
stated scope. For future candidates, name the system class before selecting a
minimality invariant; distinguish exact-real state dimension from finite-bit
storage; and compare the complete transition and readout, not just a Hankel
rank or a kernel representation. No code, tests, experiments, or performance
measurements were added or run. K0–K18 remain rejected as KSKBL cores; Phase 1
and Phase 3 remain open, and Phases 4–6 remain incomplete.

## References

- Michael A. Arbib and Ernest G. Manes. 1980. “Generalized Hankel Matrices
  and System Realization.” *SIAM Journal on Mathematical Analysis*, 11(3),
  405–424. [DOI](https://doi.org/10.1137/0511038); [1977 author
  technical-report version](https://web.cs.umass.edu/publication/docs/1977/UM-CS-1977-010.pdf).
- Michael Fliess. 1974. “Matrices de Hankel.” *Journal de Mathématiques
  Pures et Appliquées*, 53, 197–224. Bibliographic reference as cited by
  Arbib and Manes; the full text was not inspected.
- Hector J. Sussmann. 1976. “Existence and Uniqueness of Minimal
  Realizations of Nonlinear Systems.” *Mathematical Systems Theory*, 10(1),
  263–284. [DOI](https://doi.org/10.1007/BF01683278).
- Ülle Kotta, Claude H. Moog, and Maris Tõnso. 2018. “Minimal Realizations
  of Nonlinear Systems.” *Automatica*, 95, 207–212.
  [DOI](https://doi.org/10.1016/j.automatica.2018.05.007).
