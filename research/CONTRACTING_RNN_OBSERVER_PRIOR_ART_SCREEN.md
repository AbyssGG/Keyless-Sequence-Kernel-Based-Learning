# Contracting recurrent observers and sequence-memory boundaries

## Scope

This screen reviews Andrieu et al., “Provable State Estimation with
Recurrent Models,” arXiv:2611.09217v1 (submitted 2026-11-06). The arXiv
record lists NeurIPS 2026. The source is relevant to the project's stability
and state-information questions. It is not proposed as a KSKBL algorithm.

## Mechanism and assumptions

The paper models an autonomous physical system and its observation as
\[
\dot{x}=f(x),\qquad o=h(x),
\]
and drives a latent recurrent observer by
\[
\dot{z}=\kappa g_\Omega(z,o),\qquad \hat{x}=\gamma_\Omega(z).
\]
The latent vector field is required to be uniformly contracting on a compact
operating set. For a shared observation path, the continuous latent
trajectories contract exponentially. Under additional differential
observability of the physical system, a latent-dimension condition, injective
input-to-dynamics maps, and a local filter-rank condition, Theorem 3.7 proves
that the induced state-to-latent map is injective with a Lipschitz left
inverse. The paper also gives a residual-RNN Euler discretization and a
sampling-step condition for its tunability result.

These are sufficient conditions for supervised physical-state estimation.
The theorem proves existence of suitable parameters; the paper notes that
enforcing its rank condition during training is nontrivial. The model is
deterministic and relies on system-specific observability. Its high-gain
analysis also trades faster transient convergence against decoder complexity
and a larger disturbance floor.

## Relation to the contraction–recall bound

For a recurrent update \(s_{t+1}=F(s_t,u_{t+1})\), assume the same-input
contraction bound
\[
\|F(s,u)-F(s',u)\|\leq q\|s-s'\|,\qquad 0<q<1,
\]
and an \(L\)-Lipschitz readout. Two states exposed to the same next \(k\)
inputs satisfy
\[
\|s_{t+k}-s'_{t+k}\|\leq q^k\|s_t-s'_t\|,
\qquad
|r(s_{t+k})-r(s'_{t+k})|\leq Lq^k\|s_t-s'_t\|.
\]
On a state set of diameter \(R\), the output distinction is at most
\(LRq^k\), which tends to zero. Thus this assumption set cannot preserve a
fixed positive output margin for an arbitrarily delayed bit after an
otherwise identical suffix.

The observer result does not contradict this bound. Its contraction
comparison holds when two latent states receive the same observation path.
Different physical states generally produce different observation paths;
differential observability is precisely an assumption that the observations
and their derivatives retain information about the physical state. Its
injective map therefore does not show that a contracting recurrent model can
recall arbitrary payloads after a shared, uninformative token suffix.

For a one-dimensional scope check, let \(\dot{x}=0\), \(o=x\), and
\(\dot{z}=\kappa(o-z)\). Then
\[
z(t)=o+(z(0)-o)e^{-\kappa t},\qquad T_\kappa(x)=x.
\]
The observer forgets its initial latent value for each fixed observation,
while different constant physical states drive it with different
observations and have distinct limiting states. This elementary example
illustrates observability-driven estimation; it is not a sequence-memory
mechanism or an originality claim.

## KSKBL and originality assessment

The stated observer recurrence uses no query-to-past-token retrieval. The
paper does not define a positive-definite kernel on ordered input histories,
use a kernel feature operator in its inference-time state update, or specify
a kernel-dependent learning rule. Its target is physical-state estimation
under an observable deterministic dynamical system, not generic stochastic
sequence prediction. It is therefore adjacent recurrent-state and
stability prior art, not an operational Kernel-Based KSKBL mechanism.

No equation-level equivalence to K0–K18 is established. The paper narrows the
scope of contraction and information-retention arguments; it does not
establish novelty for a kernelized observer or any KSKBL candidate. No
candidate was opened, and no code, test, experiment, source result, figure,
or dataset was reproduced. Human originality review remains pending.

## Primary source

- Vincent Andrieu, Pauline Bernard, Lucas Brivadis, Laurent Praly, and
  Christian Wolf, “Provable State Estimation with Recurrent Models,”
  [arXiv:2611.09217v1](https://arxiv.org/abs/2611.09217). Inspected the full
  52-page arXiv PDF, including Theorems 3.4, 3.7, and 5.3, Assumptions 3.1,
  3.2, 3.5, and 3.6, the residual-RNN discretization, limitations, and the
  experimental setup. The reported experiments were not reproduced.
