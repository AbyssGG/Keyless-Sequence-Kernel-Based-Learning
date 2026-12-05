# Dynamical Kernel Attention prior-art screen

## Scope and source

This screen examines Peter Racioppo, *Dynamical Kernel Attention: Estimating
the Present from a Record of the Past*, arXiv:2610.24026v2, submitted
2026-10-16 and revised 2026-11-17. The official arXiv abstract and v2 full
HTML text were inspected on 2026-12-05. The source is an arXiv preprint; this
record does not claim peer-reviewed publication. See the [v2 full text](https://arxiv.org/html/2610.24026v2)
and [arXiv record](https://arxiv.org/abs/2610.24026).

## Mechanism reconstructed from the paper

The paper models a latent state with a stable linear stochastic differential
equation (SDE),
\[
dx(t)=Ax(t)\,dt+G\,dW(t),\qquad
z_j=C(x(t_j)+\varepsilon_j).
\]
For lag \(\delta_{ij}=t_i-t_j\), the deterministic transport is
\(\Phi_{ij}=e^{A\delta_{ij}}\), and the forcing covariance \(V(\delta)\)
satisfies the differential Lyapunov equation
\[
\dot V=AV+VA^\dagger+Q,\qquad V(0)=0.
\]
Under a stationary prior with covariance \(V_\infty\), conditioning a
transported past token on the current state gives the observation coefficient
\[
H_{ij}=I-V_{ij}V_\infty^{-1},\qquad
\Sigma_{ij}=H_{ij}V_{ij}+\Phi_{ij}R\Phi_{ij}^\dagger.
\]
For its isotropic head, the paper sets \(A=-\mu I+i\Omega\), giving
\(E[i,j]=e^{-\mu\delta_{ij}}\), \(h_{ij}=E[i,j]^2\), and a lag-dependent
conditioned covariance \(\Sigma_n[i,j]\). In the rotated query/key frame, the
residual contains
\[
\|R_{qk}[i,j]\|^2=
\|K_j\|^2+E[i,j]^2\|Q_i\|^2-
2E[i,j]\operatorname{Re}(\widetilde Q_i^\dagger\widetilde K_j).
\]
The robust Student-t version uses logits
\[
L[i,j]=-\log\Sigma_n[i,j]
-\tau(\nu_s+1)\log\!\left(1+
\frac{\|R_{qk}[i,j]\|^2}{\nu_s d\,\Sigma_n[i,j]}\right)
+M_{\leq}[i,j].
\]
The value path forms a weighted sum over prior token values and applies a
proximity update with a null/prior slot; in the paper's notation,
\[
\Delta V_i=
\frac{\widetilde\Phi_i^+\odot\sum_{j\leq i}a_{ij}E[i,j]\widetilde V_j
-S_iV_i}{\gamma^{-2}+S_i},\qquad
S_i=\sum_{j\leq i}a_{ij}h_{ij}.
\]
The model uses learned query, key, value, and output projections. Every query
compares against prior token keys; the causal score and value operations are
pairwise over sequence positions.

## What the theory establishes, and under what assumptions

For a stable head with \(\mu>0\), stationary prior, bounded values
\(\|V_j\|\leq B\), and at most one key per integer lag, Proposition 2 bounds
the change in the head update after evicting keys at lag at least \(T\):
\[
\|\Delta V_i-\Delta V_i^{(T)}\|
\leq B\,\theta(3+\theta)e^{-\mu T},\qquad
\theta=\frac{1}{c_h(1-e^{-\mu})}.
\]
This is an explicit, input-uniform cache-eviction bound for that attention
update. Proposition 1's bounded-evidence comparison is stated for model-drawn
data and unit robust weights; the cache-window theorem has its own assumptions
listed above. These are not claims of constant-size recurrent-state
representation. The authors state that DKA's forgetting is a property of token
evidence, while its implementation still stores and reads tokens until they
are evicted.

The v2 preprint reports 6-layer, 19.4M-parameter language models trained on
WikiText-103 with 512-token contexts and evaluated through 8192 tokens. It
reports one training run per model; the reported standard errors are paired
over test blocks and do not include between-run variation. The experiments
were not reproduced in this repository.

## KSKBL comparison

DKA is substantial prior art for deriving content and positional attention
weights from a stationary latent stochastic process, for an abstaining
null-slot update, for bounded per-head evidence, and for parameter-derived
cache-eviction bounds. These components must not be claimed as KSKBL novelties
without a more specific distinction.

The complete DKA mechanism does not meet the repository's strict Keyless
criterion: its Algorithm 1 explicitly creates \(Q,K,V\), computes
query-to-past-key scores, and retrieves past values. Its full-sequence training
and evaluation form pairwise position interactions; the authors describe two
\(N\times N\) matrix products and a FlashAttention-style tiled implementation.
The cache-window theorem can bound an approximate retained window for fixed
error and bounded values, but it does not turn the read into a query-free
recurrent state update. This is not complete-model equivalence to KSKBL.

The term “kernel” in DKA does not establish a Mercer sequence kernel under the
project definition. The inference scores are query/key- and lag-dependent,
causally masked pairwise weights; the paper does not define a symmetric
positive-definite Gram function on sequence histories or prove the score
matrix PSD. This classification concerns the displayed attention operator;
it does not rule out constructing a separate PSD kernel from some of its
features.

## Design constraints recorded for future candidates

- Do not equate bounded attention evidence or cache eviction with a
  support-independent causal state or with Keyless computation.
- Compare any latent-dynamics-derived similarity, robust content score,
  null-slot update, or content-independent lag bound against DKA and its
  stated assumptions.
- Audit the exact inference graph. A query-to-token-key read remains
  query-addressed after its cache is pruned to a finite window.
- Verify symmetry and finite-Gram positive semidefiniteness on the declared
  sequence domain before describing an attention score as a Mercer kernel.
- Do not transfer DKA's language-model results to KSKBL or treat them as
  independently reproduced evidence.

## Review disposition

This is a targeted prior-art screen, not a candidate and not a global novelty
search. It records direct component-level prior art and a distinct full-model
boundary. No KSKBL candidate was opened, no code or test was added, and no
experiment was run. No originality certification is made; human review
remains pending.
