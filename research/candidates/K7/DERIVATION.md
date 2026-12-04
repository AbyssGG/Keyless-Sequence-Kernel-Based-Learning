# K7: Hellinger-quantized predictive filtering

## Status and provenance

- Research date: 2026-12-05.
- Status: Rejected as a KSKBL core before implementation.
- Similarity classification: The Bayesian filtering update and finite-state
  recursive quantization are substantially equivalent to established
  quantized-filter constructions. Replacing their quantizer metric with a
  Hellinger-derived metric is a metric substitution, not a demonstrated new
  sequence-learning mechanism.
- Human review: Pending.
- Implementation, tests, and experiments: None. The candidate stopped at the
  mathematical and prior-art gates.
- Research record: Added in the K7 audit snapshot; see `research/PROVENANCE.md`.

K7 is a rejected research record, not an approved algorithm or an originality
claim.

## Problem and hypothesis

The motivating question is whether a causal predictor can retain a finite,
recursively updateable belief state while controlling next-symbol prediction
error under a finite state budget. This makes the memory precision and the
loss from feeding quantized beliefs back into future updates explicit.

The hypothesis was to represent a belief by a codebook selected using the
Hellinger geometry, then use that quantized belief for both the next-symbol
readout and the next Bayesian update. A positive-definite similarity on
beliefs is easy to define, but it does not by itself give a new sequence
kernel, a stable filter, or a learned architecture. Those properties would
need separate derivations.

## Mathematical setup

Consider a known hidden Markov model with hidden state in \(\{1,\ldots,m\}\),
a finite observation alphabet \(\mathcal{Y}\), transition matrix \(P\),
and strictly positive emission probabilities. Let \(D_y\) be the diagonal
emission matrix for observation \(y\). Use row-vector predictive beliefs

\[
u_t(i)=\Pr(S_{t+1}=i\mid Y_{1:t}).
\]

For any observation with positive probability, the exact update and next
observation law are

\[
p_u(y)=uD_y\mathbf{1},\qquad
\Psi_y(u)=\frac{uD_y}{uD_y\mathbf{1}}P.
\]

A finite-codebook recursion would choose \(z_0=u_0\) and update

\[
z_{t+1}=Q_{\mathcal{C}}(\Psi_{Y_{t+1}}(z_t)),\qquad
\widehat p_t(y)=z_tD_y\mathbf{1},
\]

where \(Q_{\mathcal{C}}\) maps beliefs to a finite codebook \(\mathcal{C}\).
This is a well-defined finite-state predictor when the codebook and
transitions are fixed. It is not, by itself, a trainable neural sequence
architecture.

One proposed quantizer geometry uses

\[
k_{\mathrm{H}}(u,v)=\sum_{i=1}^{m}\sqrt{u_i v_i}
 =\langle\sqrt{u},\sqrt{v}\rangle,\qquad
d_{\mathrm{H}}^2(u,v)=2(1-k_{\mathrm{H}}(u,v)).
\]

The kernel is positive semidefinite because \(u\mapsto\sqrt{u}\) is an
explicit feature map into \(\mathbb{R}^m\). The squared distance is the
corresponding Euclidean feature distance. This establishes only a standard
kernel fact about probability vectors. It does not establish contraction of
\(\Psi_y\), an error bound for repeated Hellinger quantization, or a
sequence-learning benefit.

## Mathematical properties and unresolved claims

For strictly positive \(P\), the predictive beliefs after an update lie in
the convex hull of the rows of \(P\), a compact subset of the positive
simplex. Feng and Meng (2026) use Hilbert's projective metric

\[
d_{\mathrm{Hil}}(u,v)=\max_i\log\frac{u_i}{v_i}
 -\min_i\log\frac{u_i}{v_i}
\]

on this set. For

\[
\Delta(P)=\log\max_{i,j,k,l}\frac{P_{ik}P_{jl}}{P_{il}P_{jk}},
\qquad \kappa=\tanh\frac{\Delta(P)}{4}<1,
\]

Birkhoff contraction gives

\[
e_{t+1}\leq \kappa e_t+\eta,
\]

where \(e_t=d_{\mathrm{Hil}}(z_t,u_t)\), and the quantizer has Hilbert-metric
rounding radius at most \(\eta\) on the positive filter image. The first
term follows from Birkhoff contraction; the additive term follows from the
quantizer radius and the triangle inequality. Choosing
\(\eta=(1-\kappa)\varepsilon\) bounds this Hilbert state error by
\(\varepsilon\) uniformly over time. Their regular
log-odds grid has at most

\[
K\leq 1+\left(1+\left\lceil\frac{2L}{\eta}\right\rceil\right)^{m-1},
\qquad L=\log\frac{p_{\max}}{p_{\min}},
\]

labels, including a separate exact-initial-state label. For deterministic
autoregressive generation with uniform word log-probability tolerance
\(\varepsilon\) through horizon \(T\), their construction uses
\(\eta=(1-\kappa)\varepsilon/T\), reflecting error accumulation across
generated symbols. These equations cover a substantial part of K7's
proposed memory-and-error objective; they do not assert the same bound for
every possible aggregate loss.

K7 did not prove the corresponding one-step contraction or uniform additive
error recursion for a Hellinger-nearest quantizer. The compactness of the
filter image alone does not imply the claimed contraction. No such
Hellinger error theorem is claimed here.

The metric substitution also fails a simple nonexpansion check. Take two
hidden states, transition matrix

\[
P=\begin{pmatrix}999/1000&1/1000\\1/1000&999/1000\end{pmatrix},
\]

and binary emissions with probabilities of observation \(y=1\) equal to
\(1/10\) and \(9/10\) in states 0 and 1, respectively; let the probabilities
of \(y=0\) be their complements. If \(p\) is the prior probability of state
1, then after observing \(y=1\) and transitioning, the new probability of
state 1 is

\[
f(p)=\frac{1}{1000}+\frac{998}{1000}\frac{9p}{1+8p}.
\]

At \(p=1/100\), \(f(p)=101/1200\) and \(f'(p)=2495/324\). The local
expansion factor for the Hellinger distance is

\[
|f'(p)|\sqrt{\frac{p(1-p)}{f(p)(1-f(p))}}
 =\sqrt{\left(\frac{2495}{324}\right)^2
   \frac{14256}{110999}}
 \approx 2.7597>1.
\]

The factor follows by differentiating the Euclidean feature
\((\sqrt{1-p},\sqrt p)\), so sufficiently close beliefs around this point
are separated more after the same observation. The filter image is the
interval \([1/1000,999/1000]\), which contains the base point and its nearby
perturbations; all transition and emission probabilities are positive. Thus
the fixed-observation filter is not globally nonexpansive, or contractive,
in this Hellinger distance under these assumptions. This refutes a direct
transfer of the Hilbert-metric contraction argument. It does not rule out a
different bound under additional assumptions, but K7 supplies none.

The exact update costs \(O(m^2)\) arithmetic per observed token for dense
\(P\), and the next-observation readout costs \(O(m|\mathcal{Y}|)\) if all
symbols are scored. A naive nearest-codeword search adds \(O(|\mathcal{C}|m)\)
work per update. A full regular grid over the simplex can require a number
of codewords exponential in \(m-1\). If \(P\) and the emissions are learned,
the induced filter transitions depend on those parameters; K7 gives no
training procedure for maintaining a valid finite transition table while
parameters and codebook change. The Hellinger kernel does not remove these
costs. No asymptotic advantage over established filtering or quantization
methods was established.

The mechanism is keyless only in the narrow sense that it does not form
query-key token comparisons. Its internal state is an HMM belief. It is
kernel-based only if the belief kernel is made part of a learning rule; using
the kernel merely to choose a quantizer would not establish the project's
sequence-kernel learning requirement.

## Adversarial prior-art comparison

Feng and Meng's 2026 preprint *Recursive Memory for Prediction and Generation*
defines the same predictive-belief filter \(\Psi_y\), rounds that filter
after each observation, proves a finite recursive prediction guarantee for
positive-transition HMMs, and separately analyzes accumulated generation
loss. Their Appendix A.4 reuses the filter quantizer for a deterministic
finite-state generator. When K7 uses their Hilbert metric, its defining
recursion is the same construction. When it uses the Hellinger metric, only
the quantizer geometry changes; the Bayesian state, observation readout, and
recursive finite-codebook principle remain the same. K7 provides no new
capability that would justify that substitution as a core contribution.

Chen, Chang, and Mehta's 2026 PMLR paper *Differentiable Filtering for
Learning Hidden Markov Models* (Belief Net) represents the exact forward HMM
filter as a structured causal neural network and learns initial, transition,
and emission parameters by next-observation prediction loss. Training the K7
HMM parameters with the same loss while adding the established finite filter
quantization would mechanically combine known mechanisms.

Pagès and Pham's 2005 work on optimal quantization for nonlinear filtering
with discrete-time observations is earlier prior art for finite-grid filter
approximation and filtering error analysis. Yoon and Kim's 2026 preprint on
finite reliability representations explicitly warns that fixed-observation
Bayesian updates should not be presumed globally contractive on arbitrary
beliefs. These sources further rule out treating finite belief grids or an
unproved Hellinger contraction as a distinct contribution.

**Decision: Rejected as a KSKBL core before implementation.** The central
filter-and-quantize mechanism is substantially equivalent to established
recursive quantized filtering. The Hellinger kernel is a standard feature map
and no candidate-specific stability theorem, learning principle, or
resource-conditioned capability was established. This is a scoped
literature judgment, not a claim that every metric-specific variant has been
exhaustively searched.

## Sources reviewed

1. Pengbin Feng and Chunlei Meng. 2026. [*Recursive memory for prediction
   and generation*](https://arxiv.org/abs/2611.13760), arXiv:2611.13760v1,
   submitted 2026-11-10. The official arXiv HTML was inspected, including
   Sections 2–4, Theorems 3.1–3.3 and 4.1–4.3, and Appendices A.1, A.4, and
   D. The source provides the filtering equations, Hilbert-metric contraction,
   recursive rounding, state-count bounds, and prediction-versus-generation
   distinction. Preprint; not independently reproduced.
2. Reginald Zhiyan Chen, Heng-Sheng Chang, and Prashant G. Mehta. 2026.
   [*Differentiable Filtering for Learning Hidden Markov
   Models*](https://proceedings.mlr.press/v331/chen26c.html), Proceedings of
   the 8th Learning for Dynamics and Control Conference, PMLR 331,
   1035–1054. The official PMLR record and abstract were inspected; the
   source describes the causal forward-filter network and next-observation
   training objective.
3. Gilles Pagès and Huyên Pham. 2005. [*Optimal quantization methods for
   nonlinear filtering with discrete-time
   observations*](https://doi.org/10.3150/bj/1130077599), *Bernoulli* 11(5),
   893–932. The Project Euclid full-text PDF was accessed. It studies
   quantization-grid approximations to recursively computed filters and
   associated error estimates.
4. Hyung-Jin Yoon and Hunmin Kim. 2026. [*Finite Reliability
   Representations: Noise-Calibrated Belief-Space Covers for Reliable
   Decision-Making*](https://arxiv.org/abs/2607.04019), arXiv:2607.04019.
   The official arXiv abstract was inspected. It distinguishes fixed-observation
   filtering from other belief transitions and cautions against assuming
   global contraction; full text was not inspected in this pass.

This was a targeted primary-source screen, not an exhaustive literature or
patent search. No implementation, test, or learning experiment was run for
K7.
