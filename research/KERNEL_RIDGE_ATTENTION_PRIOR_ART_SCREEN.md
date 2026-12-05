# Kernel ridge attention prior-art screen

## Review status

- Review date: 2026-12-05.
- Source: arXiv:2611.23896v1, posted 2026-11-18.
- Scope: equation-level review of the full arXiv HTML, including the local
  ridge update, kernel interpretation, block maps, complexity, and reported
  experiments.
- Disposition: direct prior art for recurrent kernel ridge regression,
  covariance-guided writes, a product content-time kernel, and associative
  block computation. It passes the narrow test of not retaining an explicit
  per-token key-value cache, but its exact function-level query-to-key
  regression read does not pass KSKBL's full operational Keyless criterion.
- Implementation and results: no source code was copied or run. No reported
  experiment was reproduced. This is a scoped prior-art classification, not
  an originality certification or a complete-model equivalence claim.

## Research question

Does Kernel Ridge Attention (KRA) occupy a sequence-learning mechanism that a
future KSKBL candidate might otherwise describe as a new recurrent kernel
memory with covariance-aware writes, selective forgetting, and parallel block
updates? Which parts overlap, and does its read operation satisfy the
project's Keyless requirement?

## Mechanism in the primary source

The paper defines one head with feature dimension \(D=2m\) and value
dimension \(d_v\). Causal projections produce query, key, and value vectors
\(q_t,k_t,v_t\). A shared learned Fourier feature map for queries and keys
gives
\[
  a_t=\phi_\Omega(k_t),\qquad b_t=\phi_\Omega(q_t),\qquad
  \phi_\Omega(z)=\frac{1}{\sqrt m}
  \begin{bmatrix}\cos(\Omega z)\\\sin(\Omega z)\end{bmatrix}.
\]
The finite feature inner product
\[
  \kappa_\Omega(z,z')=\phi_\Omega(z)^\top\phi_\Omega(z')
\]
is positive semidefinite by construction. The learned finite feature map
defines this finite-rank kernel exactly; its connection to a stationary
Fourier kernel is an approximation motivation, not a claim that the finite
map equals an infinite-dimensional target kernel.

A learned positive content rate \(\rho_t\) sets
\[
  \delta_t=e^{-\rho_t},\qquad u_t=\sum_{j=1}^t\rho_j.
\]
For \(\lambda>0\), the recurrent state consists of regression coefficients
\(\Theta_t\in\mathbb{R}^{D\times d_v}\) and covariance
\(P_t\in\mathbb{R}^{D\times D}\). The prediction and rank-one observation
update start from \(\Theta_0=0\) and \(P_0=\lambda^{-1}I\) and are
\[
\begin{aligned}
  \bar\Theta_t&=\delta_t\Theta_{t-1},\\
  \bar P_t&=\delta_t^2P_{t-1}+(1-\delta_t^2)\lambda^{-1}I,\\
  z_t&=\bar P_t a_t,\qquad s_t=1+a_t^\top z_t,\\
  G_t&=z_t/s_t,\qquad e_t=v_t-\bar\Theta_t^\top a_t,\\
  \Theta_t&=\bar\Theta_t+G_te_t^\top,\\
  P_t&=\bar P_t-z_tz_t^\top/s_t,\\
  o_t&=\Theta_t^\top b_t.
\end{aligned}
\]
The paper derives the write as the unique minimizer of a local regularized
least-squares problem. Its covariance is the inverse regularized feature
information matrix: \(P_t^{-1}=\bar P_t^{-1}+a_ta_t^\top\). The OU prediction
contracts old coefficients and moves covariance toward the stationary prior,
so forgetting also restores write capacity.

## Kernel interpretation and parallel computation

Conditioned on the realized feature and content-rate paths, the paper defines
the prefix Gram matrix and query-to-prefix cross-covariance
\[
  C_{ij}=a_i^\top a_j e^{-|u_i-u_j|},\qquad
  d_{t,i}=b_t^\top a_i e^{-(u_t-u_i)}.
\]
For the value rows \(V_{1:t}\), the recurrent output is exactly
\[
  o_t^\top=d_t^\top(C_{1:t,1:t}+\lambda I)^{-1}V_{1:t}.
\]
The content Gram is positive semidefinite, and the OU exponential covariance
is a positive-definite temporal kernel. Their entrywise product is
positive semidefinite by the Schur product theorem. The paper also derives a
time-varying least-squares objective whose minimizer matches the recurrent
filter.

### Independent verification of the dual read

Fix the feature and clock paths as deterministic design inputs in an
auxiliary Gaussian model. For one value channel, let
\(g(u)\in\mathbb{R}^D\) be a zero-mean stationary Gaussian OU state with
\[
  \operatorname{Cov}(g(u_i),g(u_j))=
  \lambda^{-1}e^{-|u_i-u_j|}I_D.
\]
Model each observed value as \(v_i=a_i^\top g(u_i)+\epsilon_i\), where the
noise variables are independent \(N(0,1)\) and independent of the OU process,
and let the query output be
\(o_t=b_t^\top g(u_t)\). Then the observation covariance and
query-observation cross-covariance are
\[
  \operatorname{Cov}(V_{1:t})=I_t+\lambda^{-1}C,
  \qquad
  \operatorname{Cov}(o_t,V_{1:t})=\lambda^{-1}d_t^\top.
\]
The Gaussian conditional-mean formula gives
\[
  \mathbb{E}[o_t\mid V_{1:t}]
  =\lambda^{-1}d_t^\top(I_t+\lambda^{-1}C)^{-1}V_{1:t}
  =d_t^\top(C+\lambda I_t)^{-1}V_{1:t}.
\]
Independent latent states give the same result for each value channel. The
OU Markov prediction and linear Gaussian observation update yield the
displayed \((\Theta_t,P_t)\) recurrence by the Kalman update, so this
derivation checks the paper's recurrent/dual identity for the stated initial
state. It need not hold in this form for arbitrary incoming recurrent states.
The auxiliary model treats the realized design as fixed: in the network,
features, clock, and values are functions of the input, so this calculation
does not assert that the network's actual conditional data distribution is
the Gaussian model. It is a mathematical check, not an independent
implementation or experimental reproduction.

For parallel training, the covariance state is summarized by composable
Riccati block maps; the coefficient state uses affine block maps. The paper
derives explicit joint adjoints and uses scans over block summaries. The
source explicitly relates the Riccati composition to the associative Bayesian
filtering framework of Särkkä and García-Fernández (preprint 2019; journal
publication 2021). Thus associativity and scan execution are established
computational tools; the particular KRA block statistics and adjoints are
method-specific derivations, not evidence that a generic scan is a new
sequence mechanism or a Keyless readout.

## Keyless classification and overlap

KRA does not retain an explicit token-by-token Transformer KV cache. Its
core recurrent regression state contains \(\Theta_t\) and \(P_t\), and its
implemented read is \(o_t=\Theta_t^\top b_t\); it does not need to
materialize a token-indexed key table or the dense prefix Gram matrix at
inference. It therefore passes the narrow storage test of having no explicit
per-token key-value cache.

Proposition 2 nevertheless proves an exact dual read using the current query
map \(b_t\), historical key maps \(a_i\), their kernel cross-covariances
\(d_{t,i}\), the key Gram matrix \(C\), and the historical values. The
primal state is a compressed representation of the same fitted key-value
function. The repository's full operational test excludes equivalent
query-conditioned retrieval, so this function-level read does not qualify as
Keyless. This classification concerns the represented operator; it does not
claim that the implementation materializes \(C\), \(d_t\), or token-indexed
addresses during inference. A recurrent implementation or the absence of a
Transformer key-projection matrix alone does not change that classification.
This classification uses KRA's specified key features and value regression;
the mere existence of an arbitrary dual expansion is not by itself sufficient
to classify every kernel read as key-addressed retrieval.

The screen does not claim that KRA is mathematically identical to KSKBL as a
complete architecture; no KSKBL core has been admitted for such a comparison.
It does establish substantial prior art against generic proposals for:

- learned finite kernel features on query and key paths;
- fixed-size recurrent kernel ridge regression;
- covariance-guided rank-one memory writes;
- content-dependent OU-style forgetting with covariance recovery;
- a product of a content kernel and an exponential temporal kernel;
- exact recurrent/dual kernel-ridge equivalence;
- associative covariance and coefficient block maps with explicit adjoints.

A future KSKBL candidate must specify a genuinely Keyless read and a
kernel-dependent causal computation that is not a relabeling or small
reparameterization of these KRA components. Deleting or changing a query or
key projection would not establish such a distinction.

## Complexity and experimental evidence

For one head, the source states recurrent update work
\(O(D^2+Dd_v)\) and state size \(D^2+Dd_v\) scalars. Projection, Fourier
feature, convolution, and output costs are additional. Thus the persistent
state is independent of prefix length for fixed dimensions, but its memory
is quadratic in feature width and it is not a minimal-computation result.

The paper's six-layer model has 6 heads per layer, \(D=d_v=64\), and reports
1,179,648 bytes for its covariance and regression matrices plus 41,472 bytes
for convolution history, or 1.164551 MiB. These are author-reported,
source-checked figures, not measurements made in this repository.

The controlled language-modeling run uses one model seed, approximately 100M
training tokens, 2,048-token windows, and eight RTX 5090 GPUs. The source
reports KRA at 88.00 perplexity and 25.41% natural rare-repeat top-1. It also
reports a 31.77 ms eight-GPU step and 1.03M tokens/s, versus 27.97 ms and
1.17M tokens/s for Gated DeltaNet in its stated setup. At 4K/8K prefixes it
reports 1.165 MiB persistent state for KRA, versus 0.615 MiB for Gated
DeltaNet and 36/72 MiB for Transformer++. These comparisons are configuration
specific; the study used one training seed, and none of the results was
reproduced here. They do not establish KSKBL performance.

## Research disposition

KRA is a strong, recent adjacent mechanism and should be included in every
future audit of kernelized recurrent memory. It is not a KSKBL candidate
because its exact regression read is query-to-key addressed under the
repository's definition. Its key-based structure also makes it materially
different from an unspecified KSKBL core, so this screen does not assert
complete-model equivalence. No new candidate, implementation, test, or
experiment was created. Phase 1 remains in progress; Phase 3 remains open;
Phases 4–6 remain incomplete. Human review remains pending.

## Primary source

Haowei Chen, Yichen Wang, and Congfu Xu, “Kernel Ridge Attention: Nonlinear
Memory with Selective Forgetting,” arXiv:2611.23896v1, posted 2026-11-18.
[Full primary text](https://arxiv.org/html/2611.23896). The review inspected
Sections 2–5 and Appendices A–E, including Eqs. 1–35, the sequential
algorithm, experimental setup, timing/state accounting, and numerical
validation summary. The paper is labeled CC BY-NC-ND 4.0 on arXiv; no code,
figures, or paper text was copied.

## Related scan framework

Simo Särkkä and Ángel F. García-Fernández, “Temporal Parallelization of
Bayesian Smoothers,” *IEEE Transactions on Automatic Control* 66(1),
299–306 (2021), DOI 10.1109/TAC.2020.2976316. The 2019 preprint and the
peer-reviewed journal record establish associative filtering and smoothing
operators evaluated with prefix scans. KRA cites this framework for its
Riccati-map composition. This is prior art for the general associative
filtering/scan principle, not a claim that the full KRA equations are
identical to the Bayesian smoother.
