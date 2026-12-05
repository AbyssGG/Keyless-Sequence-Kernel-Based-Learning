# Kernelized LPV subspace identification: prior-art screen

## Status

- **Date:** 2026-12-05.
- **Disposition:** Adjacent prior art for kernel-assisted identification of
  affine-scheduled state-space sequence models.
- **Candidate status:** No KSKBL candidate opened.
- **Originality:** No novelty certification. Human review remains pending.
- **Access:** The publisher record and abstract were inspected. The article
  body was inspected through an Academia.edu-hosted copy; publisher full-text
  access was restricted. Its experiments were not reproduced.

## Model and identification problem

Verdult and Verhaegen (2005) study linear parameter-varying (LPV) and bilinear
state-space identification. Their discrete-time model has the form
\[
x_{k+1}
= A
\begin{bmatrix}
x_k\\
p_k\otimes x_k
\end{bmatrix}
+ B
\begin{bmatrix}
u_k\\
p_k\otimes u_k
\end{bmatrix}
+ K
\begin{bmatrix}
e_k\\
p_k\otimes e_k
\end{bmatrix},
\qquad
y_k=Cx_k+Du_k+e_k,
\]
where \(u_k\) is the control input, \(p_k\) is a time-varying scheduling
vector, \(e_k\) is disturbance, and \(\otimes\) is the Kronecker product.
This gives static affine dependence of the system matrices on the
scheduling vector.

The identification procedure constructs block data matrices from input,
output, and scheduling sequences. These matrices grow rapidly with the block
order. The authors use kernel matrices to avoid materializing the expanded
data matrices, recover a state sequence up to a similarity transform, and
then estimate the LPV state-space matrices.

In the notation of the article, the relevant Gram matrix is
\[
Z^\top Z = Z_X^\top Z_X + Z_\eta^\top Z_\eta.
\]
The kernel procedure solves the underdetermined least-squares identification
problem through this sample-indexed Gram matrix. The paper also relates
Tikhonov regularization to a least-squares support vector machine. This is
kernel-assisted training-time system identification.

## Comparison with the KSKBL core criterion

The identified model has an affine-scheduled recurrent state and can be
evaluated with fixed state during inference. The kernel matrix is the Gram
matrix of the high-dimensional regression columns used by the identification
solve; it reconstructs the model from a finite dataset. The deployed
inference equations are the estimated LPV state-space matrices and do not
evaluate the sample Gram matrix against the training data.

This is therefore prior art for:

- kernel-matrix evaluation of high-dimensional LPV and bilinear identification
  regressors;
- regularized reconstruction of a state sequence and state-space parameters;
- affine scheduling dependence in a causal state-space model.

It is not established as complete-model equivalence to a KSKBL neural
sequence learner. The systems-identification objective, disturbance model,
state recovery procedure, and finite-sample cost differ. A KSKBL proposal
cannot claim novelty from kernelizing LPV/bilinear system identification or
from affine-scheduled state matrices alone. A candidate would still need an
inference-time kernel role that satisfies the project's operational
Kernel-Based and Keyless definitions.

The article's kernel Gram matrix is sample-indexed and has quadratic storage
in the number of identification samples if materialized. The paper's
computational goal is to avoid the much larger exponentially expanding
feature matrices; it does not establish constant-state online inference cost
for the identification algorithm.

## Literature record

Vincent Verdult and Michel Verhaegen. 2005. “Kernel Methods for Subspace
Identification of Multivariable LPV and Bilinear Systems.” *Automatica*
41(9), 1557–1565.
[DOI: 10.1016/j.automatica.2005.03.027](https://doi.org/10.1016/j.automatica.2005.03.027).

The publisher abstract supports the purpose and high-level kernel-matrix
method. Equations 1–8 and the conclusion were checked in the hosted article
copy for the state model, Gram-matrix use, regularized least-squares
formulation, and state-sequence reconstruction. The authors' reported
simulation results were not independently reproduced.

This is a targeted prior-art screen, not a complete search or originality
certification.
