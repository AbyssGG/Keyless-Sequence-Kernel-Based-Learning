# Innovation-driven Kalman gain as selective-state prior art

## Status and scope

- **Screen date:** 2026-12-05.
- **Candidate status:** K0–K18 remain rejected. No K19 or later candidate was
  opened.
- **Disposition:** direct mechanism-family prior art for innovation-driven,
  uncertainty-motivated modulation of recurrent state transitions. Neither
  source specifies an operative positive-definite sequence kernel. This is
  not complete-model equivalence to a KSKBL candidate.
- **Human review:** pending. The review of the innovation-to-gain claim below
  is a scoped equation-level counterexample, not a reproduction of either
  paper's experiments.

## Sources reviewed

1. Lei Wang, Xin Tan, Mingwei Wang, and Ying Zhang, “KOSS:
   Kalman-Optimal Selective State Spaces for Long-Term Sequence Modeling,”
   arXiv:2512.16723v1 (2025), later published in *Information Sciences*,
   vol. 745, article 123421 (2026), DOI
   [`10.1016/j.ins.2026.123421`](https://doi.org/10.1016/j.ins.2026.123421).
   The arXiv v1 full HTML and the publisher article preview were inspected.
   The publisher's full text was not accessible in this review.
2. Xin Tan, Lei Wang, Mingwei Wang, and Ying Zhang, “KOSLM: A
   Kalman-Optimal Hybrid State-Space Memory Network for Long-Term Time Series
   Forecasting,” *Applied Sciences*, vol. 15, no. 23, article 12684 (2025),
   DOI [`10.3390/app152312684`](https://doi.org/10.3390/app152312684).
   The publisher-hosted full text was inspected, including the LSTM-to-SSM
   rewrite, innovation/gain equations, and gain ablation description.

## Mechanisms in the papers

For a linear-Gaussian state estimator, KOSS begins with the standard
measurement update and optimal gain

\[
\hat h_t=\hat h_t^-+K_t(x_t-C\hat h_t^-),\qquad
K_t=P_t^-C^\top(CP_t^-C^\top+R)^{-1}.
\]

It differentiates a continuous-time measurement update and writes the state
equation as

\[
\dot{\hat h}=A_K(t)\hat h+B_K(t)x(t)+K(t)\dot x(t),
\]

with \(A_K\) and \(B_K\) depending on the gain and the fixed dynamics and
observation matrices. It then approximates \(\dot K\approx0\), proposes an
innovation-driven parameterization \(K(t)=\phi(\operatorname{Innov}(t))\),
uses a global Fourier transform to estimate input derivatives, and describes
a segment-wise scan. The paper reports numerical studies; none were
reproduced here.

KOSLM first rewrites the LSTM cell state as a time-varying state-space update

\[
C_t=A_tC_{t-1}+B_tz_t.
\]

It defines an innovation from the current candidate input and predicted
state, learns a gain with a sigmoid MLP,

\[
\operatorname{Innov}_t=z_t-M_tA_{t-1}C_{t-1},\qquad
K_t=\phi_\theta(\operatorname{Innov}_t),
\]

and modulates the transition and write matrices as

\[
A_t=(I-K_tM_t)A,\qquad B_t=K_t.
\]

This establishes prior art for innovation-conditioned, gain-modulated
recurrent state updates. KOSS and KOSLM share this mechanism family, but this
screen does not assert that their complete models, objectives, or numerical
implementations are equivalent.

## KSKBL comparison

- **Kernel:** the reviewed equations contain no positive-definite kernel on
  histories or recurrent states, no RKHS feature map, and no kernel-dependent
  state or prediction operator. Mentions of a convolution “kernel” do not
  supply an RKHS kernel. The sources therefore do not pass the project's
  Kernel-Based admission test.
- **Keyless:** the described state updates use the current input, a recurrent
  state, and an innovation; they do not read token-indexed historical values
  by current-query comparison. Their equations are compatible with the
  project's operational Keyless condition. This classification does not
  certify uninspected implementations.
- **Sequence learning:** KOSLM targets long-horizon time-series forecasting.
  KOSS reports forecasting and selective-copying tasks. These are relevant
  sequence-learning mechanisms, but neither supplies a Mercer sequence
  kernel or establishes a generic KSKBL layer.
- **Causality and streaming:** KOSS's spectral derivative is explicitly
  computed from a DFT over the entire sequence, and the paper describes it as
  having a global receptive field and \(O(N\log N)\) cost. That calculation
  can depend on later samples within the transform window. It may be valid
  when the full window is already observed for a forecasting task, but it
  does not by itself establish strict per-token causal streaming. A KSKBL
  comparison must use a prefix-only derivative or disclose this distinction.
- **Equivalence:** no complete KSKBL candidate is admitted for comparison.
  The overlap is with uncertainty/innovation-driven state modulation, not
  with a defined KSKBL kernel operator.

## Mathematical check: innovation alone does not identify the exact gain

The identity \(\nu=C e^-+v\) does not, by itself, permit exact pointwise
identification of the prior error covariance or optimal Kalman gain from one
realized innovation across covariance regimes. A scalar counterexample
shows the limitation.

Let \(C=1\), \(R=1\), and let the prior error be Gaussian,
\(e^-\sim\mathcal N(0,P^-)\), independently of \(v\sim\mathcal N(0,1)\).
Then

\[
\nu=e^-+v,\qquad K^*(P^-)=\frac{P^-}{P^-+1}.
\]

For \(P^-_1=1\), the exact gain is \(1/2\); for \(P^-_2=4\), it is
\(4/5\). In both regimes, \(\nu\) has a Gaussian density that is positive
for every real value, so the two innovation laws are mutually absolutely
continuous. No deterministic function \(\phi:\mathbb R\to\mathbb R\) of
one innovation value alone can recover both different oracle gains with
probability one across these regimes. For a fixed known linear-Gaussian
system, the exact gain is instead determined by the covariance Riccati
recursion and system matrices, not by the realized innovation alone.

For a direct contradiction, suppose \(\phi\) equals \(1/2\) almost surely
under the first innovation law. Mutual absolute continuity then makes
\(\phi=1/2\) almost surely under the second law as well, where exactness
would require \(\phi=4/5\). Thus exact recovery fails across the two regimes.

This counterexample does not show that innovation is useless or that a
trained map cannot predict a gain under a restricted data distribution. It
shows that the displayed relation \(K=\phi(\nu)\) is not a general exact
derivation of the covariance-dependent Kalman gain. Exact optimality across
regimes requires additional information, such as the covariance/noise regime
or a proved history-dependent sufficient state. An empirical gain
approximation should be described as such and evaluated on held-out regimes.

## Adversarial conclusion

Do not claim innovation-driven or uncertainty-motivated recurrent selection
as a new broad mechanism. KOSLM and KOSS already occupy that direction.
Their state updates do not constitute an operative Mercer sequence kernel,
so the screen neither closes nor validates the narrower kernel-dependent
KSKBL research question. Any candidate must derive its kernel's role
independently, state all information available to its gain/update, and prove
the exact claim made about uncertainty or optimality.

No third-party code, data, figures, or reported results were copied or
reproduced. No tests or experiments were run. No originality claim is made.
