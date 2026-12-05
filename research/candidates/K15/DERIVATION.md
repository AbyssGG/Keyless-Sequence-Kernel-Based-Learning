# K15: Circular predictive moments and a kernel embedding

## Status

**Rejected as a KSKBL core.** The proposed task has a precise causal
prediction problem, but its update is Bayesian filtering in Fourier
coordinates and its displayed kernel weights only rescale the state. No
task-level advantage over existing circular filters or core learning
mechanism is established. The prior-art comparison below is a scoped
mechanism-family overlap, not full-model equivalence. Human review is
pending. No K15 model implementation or learning experiment was run. A
standalone numerical witness checks the stated prior-class counterexample;
its scope and output are recorded in
`research/diagnostics/circular_moment_witness.py` and `PHASE_STATUS.md`.

## Problem and assumptions

Let a hidden circular phase evolve deterministically as
\(\theta_t=(\theta_{t-1}+\omega)\bmod2\pi\), with a specified \(\omega\).
Given \(\theta_t\), independently draw \(X_t\in\{-1,+1\}\) with
\[
 P(X_t=x\mid\theta_t)=\tfrac12(1+x\varepsilon\cos2\theta_t),
 \qquad 0<\varepsilon<1.
\]
The target is next-observation log loss after a causal history. A fixed
state should maintain relevant information about the posterior phase without
retrieving past values by token address. The general prior density is not
restricted to a finite Fourier family.

## Derivation

For the posterior after time \(t\), let
\(m_{k,t}=\mathbb E[e^{ik\theta_t}\mid X_{1:t}]\). Prediction rotates each
moment: \(m^-_{k,t}=e^{ik\omega}m_{k,t-1}\). Multiplying the predicted
density by the observation likelihood and normalizing gives
\[
 m_{k,t}=\frac{m^-_{k,t}+(x\varepsilon/2)
 (m^-_{k+2,t}+m^-_{k-2,t})}
 {1+(x\varepsilon/2)(m^-_{2,t}+m^-_{-2,t})}.
\]
The denominator is positive because the likelihood is at least
\((1-\varepsilon)/2\). The next-positive-bit probability is
\(\tfrac12[1+\varepsilon\operatorname{Re}(e^{2i\omega}m_{2,t})]\).

For fixed \(K\geq2\) and positive weights \(w_k\),
\[
 k_K(\theta,\theta')=1+2\sum_{k=1}^K
 w_k\cos(k(\theta-\theta'))
\]
is positive semidefinite: its explicit real feature is
\((1,\sqrt{2w_k}\cos k\theta,\sqrt{2w_k}\sin k\theta)_{k=1}^K\).
The posterior mean embedding contains the corresponding weighted real and
imaginary Fourier moments. With all \(w_k>0\), these weights are invertible
coordinate scalings. The stated filter and decoder can be expressed entirely
in the unweighted moments, so this construction does not establish a
load-bearing kernel-dependent causal operator.

## Nonclosure counterexample

For any \(K\geq2\), choose \(\omega=0\), \(0<a\leq1/2\), and two valid
initial densities
\[
 p_\pm(\theta)=\frac{1\pm2a\cos((K+2)\theta)}{2\pi}.
\]
Their moments agree for all \(|k|\leq K\); their \(K+2\) moments are
\(\pm a\). After the same observation \(x=+1\), the normalization factors
are equal and the resulting \(K\)-th moments differ by \(\varepsilon a\).
Thus no update depending only on the retained moments through order \(K\)
can be exact for both allowed priors. For \(K=2\), the two posteriors also
give different next-bit probabilities. This is an unrestricted-prior
counterexample; it does not prove that both priors arise from distinct
histories of a single fixed initial process.

A truncated implementation needs an explicit closure approximation. A naive
Fourier truncation may lose nonnegativity; no approximation-risk bound,
stable positive update, training algorithm, finite-precision guarantee, or
parallel algorithm is established here. The retained moments have \(O(K)\)
real coordinates; this does not account for parameters, precision, training
activations, or actual hardware cost.

## Adversarial comparison and decision

Pfaff, Kurz, and Hanebeck's [*Multimodal Circular Filtering Using Fourier
Series*](https://publikationen.bibliothek.kit.edu/1000051023) (Fusion 2015)
already studies recursive circular filtering with finite Fourier
representations and uses coefficients of the square root of a density to
preserve nonnegativity. Its representation and general filter are not
asserted identical to the specific moment recurrence above. It is direct
prior art for the problem and frequency-domain filtering family, including
the positivity and truncation concerns. The primary paper and institutional
record were inspected; its experiments were not reproduced.

The finite positive-definite kernel is standard feature geometry, and its
weights can be removed by invertible rescaling. The required finite update
is not closed for the stated unrestricted prior class. K15 is therefore
rejected before core implementation. A future proposal must specify a
restricted reachable posterior family or an approximation with a quantified
prediction-risk guarantee, and show a kernel role that cannot be removed by
a coordinate change. This record does not exclude other circular sequence
models or establish that all possible methods have been searched.
