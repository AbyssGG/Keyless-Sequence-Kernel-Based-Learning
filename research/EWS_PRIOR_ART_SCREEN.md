# Exponentially weighted signature prior-art screen

## Source and access

Alexandre Bloch, Benjamin Walker, Joël Mouterde, Sam Morley, Samuel N.
Cohen, and Terry Lyons, “Extending SSMs with the Exponentially Weighted
Signature,” [arXiv:2603.19198v3](https://arxiv.org/abs/2603.19198), revised
September 30, 2026. The complete [arXiv HTML](https://arxiv.org/html/2603.19198)
was inspected, including the main definition, state equation, related work,
and comparison with exponentially fading memory (EFM) and Volterra
signatures. No code, data, figures, or reported results were copied or
reproduced.

## Mathematical mechanism

Let (X) be a bounded-variation path, (A\in\mathbb{R}^{m\times m}) a
generator, (B\in\mathbb{R}^{m\times d}) a lift, and \(\theta(X)_t\) a
causal clock. For each truncation level (n\), the exponentially weighted
signature (EWS) is

\[
S_{A,B}(X;\theta)^{(n)}_{s,t}=
\int_{s<t_1<\cdots<t_n<t}
\big(e^{-(\theta_t-\theta_{t_1})A}B\,dX_{t_1}\big)\otimes\cdots\otimes
\big(e^{-(\theta_t-\theta_{t_n})A}B\,dX_{t_n}\big).
\]

Its state solves the linear controlled differential equation on tensor
algebra

\[
dS=-\Lambda_A S\,d\theta+S\otimes B\,dX,\qquad S_{s,s}=1,
\]

where \(\Lambda_A\) acts level-wise by applying \(A\) to each tensor
factor. Truncating at depth \(q\) gives a finite state of dimension
\(\sum_{n=0}^{q}m^n\). The paper proves a modified Chen identity, which
supports associative parallel scans. It also establishes that ordinary
signatures are recovered when \(A=0,B=I\), EFM is recovered for a positive
diagonal \(A\), identity lift, and time clock, and depth one is a state-space
model. The paper gives closed-form conversions for linear time-invariant
SSMs, Mamba channels, and Mamba-2 heads. Its learnable clock and higher
signature levels add path-dependent weighting and ordered nonlinear
interactions.

For any fixed parameters and finite truncation, define the explicit path
feature \(\phi_q(X)=S_{A,B}(X;\theta)^{\leq q}_{0,T}\). Then

\[
k_q(X,Y)=\langle\phi_q(X),\phi_q(Y)\rangle
\]

is a positive-semidefinite kernel by the feature-map Gram identity, with
rank at most \(\sum_{n=0}^{q}m^n\) on any finite set of paths. This kernel
interpretation is an independent mathematical consequence of the explicit
feature map; the paper presents EWS as a learnable sequence layer with a
linear readout, not as pairwise dual kernel regression. Its learned feature
state is nevertheless directly kernel-equivalent under the project's
feature-map criterion.

## Relation to KSKBL

- **Keyless operation:** The EWS state is built from the causal path prefix.
  Its stated equations do not store token-indexed address vectors or retrieve
  token values by current-query comparison. It therefore satisfies the
  project's operational Keyless criterion at the state-operator level.
- **Sequence-kernel overlap:** Under finite truncation, the EWS feature map
  itself defines a PSD kernel on paths and drives the sequence representation
  and readout. Thus the broad design “learned, memory-weighted, ordered
  high-order path features with a kernel-equivalent linear learner” is
  established prior art. A new KSKBL claim cannot rest on calling this feature
  map a kernel, learning the generator or clock, adding higher signature
  orders, or deriving a scan from its concatenation law.
- **Scope difference:** EWS is not asserted to be a pairwise kernel-regression
  algorithm. A finite tensor truncation grows exponentially in truncation
  depth when the lifted dimension exceeds one. This leaves possible
  distinctions in a specified bounded-state learning problem, but neither
  difference alone establishes a new KSKBL mechanism.
- **Resource boundary:** Exact depth-\(q\) state width is
  \(\sum_{n=0}^{q}m^n\). The source enables parallel scans but does not make
  this width independent of truncation depth. Its implementation is JAX and
  its reported hardware is an NVIDIA H100; neither its code nor those
  measurements were used as KSKBL implementation or Intel-first evidence.

## Adversarial conclusion

Treat EWS as direct prior art for causal, keyless, learnable memory-weighted
path signatures, higher-order ordered interactions, fixed-truncation tensor
states, causal clocks, kernel-equivalent feature readouts, and associative
parallel scans. This is a mechanism-family overlap, not a finding that EWS
and every possible KSKBL model are equivalent. A candidate must identify a
specific sequence-learning problem and a falsifiable property not supplied
by EWS, recurrent signature-feature Gaussian processes, recurrent kernel
machines, or the other screened sequence-kernel methods. K0–K13 dispositions
are unchanged; no new candidate or originality claim follows from this
screen.

## References

- Bloch, Alexandre, Benjamin Walker, Joël Mouterde, Sam Morley, Samuel N.
  Cohen, and Terry Lyons. 2026. “Extending SSMs with the Exponentially
  Weighted Signature.” arXiv:2603.19198v3.
  https://arxiv.org/abs/2603.19198
- Abi Jaber, Eduardo, and Thomas Sotnikov. 2025. “Exponentially Fading
  Memory Signatures.” arXiv:2507.03700.
  https://arxiv.org/abs/2507.03700
- Hager, Paul P., Fabian N. Harang, Luca Pelizzari, and Samy Tindel. 2026.
  “The Volterra Signature.” arXiv:2603.04525v2.
  https://arxiv.org/abs/2603.04525
