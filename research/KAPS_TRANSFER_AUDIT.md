# KAPS transfer equation audit

## Scope

This note audits the coefficient-transfer step in Kan Li and José C.
Príncipe's January 2025 arXiv v1 paper, *Spectral Eigenfunction
Decomposition for Kernel Adaptive Filtering*. The authors' 2026 journal
article is related, but the exact version relationship was not verified. The
publisher-indexed abstract and introduction for the journal article were
available; its full method equations were not accessible. No equation-level
claim below is attributed to the 2026 article.

The KAPS work is direct prior art for adaptive kernel feature subspaces and
online kernel filtering. This note does not claim complete-model equivalence
to a general causal neural sequence architecture.

## Preprint mechanism

For a dictionary \(D=(x_1,\ldots,x_n)\), let
\[
K_D=V\Lambda V^\top
\]
be its Gram eigendecomposition. The preprint defines the finite eigenmap
\[
\widetilde{\phi}_D(x)=\Psi_D k_D(x),\qquad
\Psi_D=\Lambda_m^{-1/2}V_m^\top,
\]
where \(k_D(x)=[k(x_1,x),\ldots,k(x_n,x)]^\top\), and \(V_m,\Lambda_m\)
contain the selected eigenvectors and eigenvalues. This is a data-dependent
finite empirical kernel-PCA/Nyström coordinate map. LMS or RLS then learns a
linear filter in these coordinates.

The preprint updates the dictionary Gram eigensystem through rank-one
modifications. Its Algorithm 4 transports the filter vector by taking a
right-inverse preimage in the old eigenmap, then either zero-padding the new
dictionary coordinate or approximating it with a nearest-neighbor kernel
value (Eqs. 31–38 and Algorithm 4). The eigensystem update builds on
established symmetric-eigenproblem and incremental kernel-PCA methods.

## Exact counterexample to function preservation

Use the positive-semidefinite linear kernel \(k(x,z)=xz\), initial dictionary
\(D_1=(1)\), and one retained eigenfunction (\(m=1\)). Then
\[
K_1=[1],\quad \lambda_1=1,\quad v_1=[1],\quad \Psi_1=[1],\quad
\widetilde{\phi}_{D_1}(x)=x.
\]
Let the old filter weight be \(w=1\), so its predictor is
\(f_1(x)=w\widetilde{\phi}_{D_1}(x)=x\). Add \(x_2=2\). The new Gram matrix
and leading eigenpair give
\[
K_2=\begin{bmatrix}1&2\\2&4\end{bmatrix},\quad
\lambda'_1=5,\quad
v'_1=\frac{1}{\sqrt{5}}\begin{bmatrix}1\\2\end{bmatrix},\quad
\Psi_2=\frac{1}{5}\begin{bmatrix}1&2\end{bmatrix}.
\]
For every query \(x\), the updated feature remains exactly the same:
\[
\widetilde{\phi}_{D_2}(x)
=\Psi_2\begin{bmatrix}k(1,x)\\k(2,x)\end{bmatrix}
=\frac{1}{5}(x+4x)=x
=\widetilde{\phi}_{D_1}(x).
\]

The preprint's right-inverse formula gives the old preimage coordinate
\(k_w=1\). Under its zero-padding option, Algorithm 4 produces
\[
w'=\Psi_2(:,1)k_w=\frac{1}{5},\qquad
f_2(x)=w'\widetilde{\phi}_{D_2}(x)=\frac{x}{5}.
\]
Thus, the feature map is unchanged while the transferred predictor changes
from \(x\) to \(x/5\). For the nearest-neighbor option, the nearest old
dictionary point to \(2\) is \(1\), so the algorithm substitutes
\(k(1,1)=1\) for the missing exact coordinate \(k(2,1)=2\). The resulting
padded vector is \([1,1]^\top\), giving \(w'=3/5\) and \(f_2(x)=3x/5\).

This is an algebraic counterexample to exact function preservation by the
two inspected transfer choices. It does not show that the online LMS/RLS
filter is unusable, and it does not invalidate other KAPS approximation
claims. It shows that the weight transport described in this preprint is
approximate in this case, rather than an exact change of coordinates. The
inspected transfer passage states no bound for this discrepancy. Whether the
2026 journal version changed the transfer rule remains unresolved.

## Resource and sequence-model boundary

For a dictionary of size \(n\) and retained dimension \(m\), a query feature
requires \(n\) kernel evaluations and multiplication by an \(m\times n\)
eigenmap. The downstream LMS/RLS parameter update may be \(O(m)\), but that
is not the full query feature-construction cost. The eigendecomposition is
over an \(n\times n\) Gram matrix. The preprint reports \(O(n^2)\) work for
secular-root calculation and \(O(n^3)\) work and \(O(n^2)\) memory for a
full eigenvector update. Novelty selection controls dictionary growth but
still compares a new sample with dictionary elements.

The paper learns a scalar-response adaptive filter over kernel features of
input samples, which may be time-embedded observations. Its online filter
parameters and sample dictionary do not, by themselves, define a fixed-size
causal state update over arbitrary token histories. The work occupies
adaptive RKHS subspace updates and kernel-filter coefficient transport, but
does not establish a keyless sequence-kernel core under the project's
definition.

## Disposition

- Prior-art classification: direct component overlap for adaptive kernel
  eigenspaces and online filtering; no complete-model equivalence claimed.
- Transfer finding: the preprint's zero-padding and nearest-neighbor transfer
  choices do not preserve the predictor in the explicit linear-kernel
  example.
- Version limit: the 2026 journal article's full equations were not
  inspected. Do not attribute this counterexample to its final version
  without review.
- KSKBL disposition: no candidate was created or admitted. K8 remains
  rejected for its own missing task-level gap and permutation-invariant
  empirical-mean state.
- Reproduction: this is a symbolic finite-dimensional derivation. No code,
  test, experiment, or external result was reproduced.

## Sources

- Kan Li and José C. Príncipe. 2025. [Spectral Eigenfunction Decomposition
  for Kernel Adaptive Filtering](https://arxiv.org/abs/2501.08989), arXiv
  v1. Full HTML reviewed, including Eqs. 18–38 and Algorithms 1–5. Its exact
  version relation to the 2026 journal article was not verified.
- Kan Li and José C. Príncipe. 2026. [Online filtering in kernel adaptive
  principal subspace](https://doi.org/10.1016/j.sigpro.2026.110552).
  Publisher-indexed abstract and introduction reviewed; full method equations
  were unavailable in this audit.
- Fredrik Hallgren and Paul Northrop. 2018. [Incremental kernel PCA and the
  Nyström method](https://arxiv.org/abs/1802.00043), arXiv:1802.00043v1.
  Full HTML reviewed; this paper provides direct prior art for incremental
  kernel-PCA eigensystem updates and incremental Nyström approximation.
- J. R. Bunch, C. P. Nielsen, and D. C. Sorensen. 1978. [Rank-one
  modification of the symmetric eigenproblem](https://doi.org/10.1007/BF01396012).
  Metadata and its cited role in the Hallgren–Northrop and Li–Príncipe papers
  were checked; the original full text was not reviewed.
