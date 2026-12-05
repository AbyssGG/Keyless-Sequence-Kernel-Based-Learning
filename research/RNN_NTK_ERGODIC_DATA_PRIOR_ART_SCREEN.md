# Recurrent neural network NTK limits on ergodic data

## Scope

This screen covers Samuel Chun-Hei Lam, Justin Sirignano, and Konstantinos
Spiliopoulos, “Kernel Limit for a Class of Recurrent Neural Networks Trained
on Ergodic Data Sequences,” arXiv:2308.14555v4, revised 2026-01-14. The
official abstract and HTML full text were inspected:
[arXiv record](https://arxiv.org/abs/2308.14555),
[version 4 full text](https://arxiv.org/html/2308.14555v4).

This is a scoped prior-art comparison, not a global originality verdict.
No KSKBL candidate was opened or admitted by this screen.

## Mathematical object studied

The paper studies a recurrent neural network trained online on a Markovian
data process. Its simplified hidden-layer recurrence (using the paper's
notation) is

\[
S_{k+1}^{i,N} = \sigma\!\left((W_k^i)^\top X_k +
  \frac{1}{N}\sum_{j=1}^{N} B_k^j S_k^{j,N}\right),
\qquad
\hat{Y}_k^N = \frac{1}{N^\beta}\sum_{i=1}^{N} C_k^i S_{k+1}^{i,N}.
\]

The simplification assumes equal columns in the recurrent weight matrix.
Parameters are updated by online stochastic gradient descent using
one-step truncated backpropagation through time in the analyzed algorithm.
Thus the forward sequence state is still formed by an explicit RNN
transition that consumes the previous hidden state.

For the width-and-training limit, the paper defines a random linear
functional on test functions,

\[
g_k^N(h) = \frac{1}{N^\beta}\sum_{i=1}^{N} C_k^i h(W_k^i),
\]

and derives the bilinear form

\[
\mathcal{K}_{\lambda}(h,\varsigma) =
\int \left[h(w)\varsigma(w) + \mu_{c^2}
  \nabla h(w)^\top \nabla\varsigma(w)\right]\lambda(dw).
\]

For a data state \(H=(x,z,y,u)\), define
\(\varsigma_{x,u}(w)=\sigma(w^\top x+u)\). Theorem 3.3 gives the limiting
output-functional evolution, in weak form, as

\[
g_t(h) = -\alpha\int_0^t\int_{\mathcal{X}}
  \left[g_s(\varsigma_{x,u})-y\right]
  \mathcal{K}_{\lambda}(h,\varsigma_{x,u})\,\mu(dH)\,ds,
\qquad g_0(h)=0.
\]

Under the paper's assumptions, the authors identify
\(\mathcal{K}_{\lambda}\) as a neural tangent kernel (NTK) arising from
parameter-update linearization. It describes training dynamics in the
infinite-width limit; it does not replace the RNN's inference-time hidden
state transition.

## Similarity analysis

The work is relevant prior art for recurrent-network training theory, online
learning on correlated/ergodic sequences, mean-field limits, and NTK-type
training dynamics. The displayed \(\mathcal{K}_{\lambda}\) is symmetric and
positive semidefinite as a bilinear form on its test-function domain when
\(\mu_{c^2}\geq 0\): for any finite set \(h_i\) and real coefficients
\(a_i\),

\[
\sum_{i,j}a_i a_j\mathcal{K}_{\lambda}(h_i,h_j) =
\int\left(\sum_i a_i h_i(w)\right)^2\lambda(dw) +
\mu_{c^2}\int\left\|\sum_i a_i\nabla h_i(w)\right\|^2\lambda(dw)
\geq 0.
\]

It is therefore incorrect to dismiss it as a mere matrix called a kernel.
Its mathematical domain and role are nevertheless different from a KSKBL
inference-time sequence kernel that must determine the causal state
formation, transition, or readout under the definitions in the project's
foundations.

The paper's forward state update remains an RNN recurrence with learned
recurrent parameters. The NTK enters the limiting parameter-training
equation, not a new keyless kernel-based inference operator. Accordingly,
this is **partial mathematical component overlap** and a boundary case for
the word “kernel”; it is not equation-level equivalence to a KSKBL candidate.
No candidate-specific equivalence claim can be made because no candidate
was compared here.

## Evidence and limits

- Inspected the official arXiv version 4 abstract, model equations, online
  training setup, Theorem 3.3, and its limiting kernel equation (3.12).
- The paper assumes a simplified recurrent-weight structure and specific
  regularity, initialization, contraction, and ergodicity conditions.
- Its asymptotic and training claims were not independently proved or
  reproduced in this screen.
- No source code, dataset, figures, or reported experimental results were
  used.
- The arXiv page identifies v4 as a revision responding to reviewers; this
  screen does not infer a publication venue or peer-review status beyond the
  metadata visible on that page.
- This targeted comparison cannot establish the absence of other relevant
  work or certify originality.

## Research consequence

Any KSKBL proposal that invokes an NTK, a function-space kernel, or an
infinite-width training limit must specify whether that object changes the
inference-time sequence operator or appears only in the optimization
analysis. A training kernel alone does not satisfy the project's
Kernel-Based core requirement. Conversely, shared use of a valid kernel
object does not by itself make an otherwise distinct sequence operator
equivalent to this paper.
