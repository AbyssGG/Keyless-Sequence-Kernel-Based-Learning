# RNN signature-RKHS prior-art screen

## Status

This is a targeted prior-art screen, not a KSKBL candidate. It checks whether
representing a recurrent sequence model as a kernel method is already known,
and separates that representation result from an online kernel-state
algorithm. The official NeurIPS 2021 paper was inspected on 2026-12-05. No
third-party code, data, figures, or reported experiments were copied or
reproduced. Human review remains pending.

## Research question

Does interpreting a Keyless recurrent model as a positive-definite sequence
kernel, by itself, establish a new KSKBL mechanism?

No. Fermanian et al. show that, under stated regularity and norm assumptions,
the continuous-time limit of a large class of recurrent neural networks can
be represented as a linear functional of an augmented path signature in a
reproducing-kernel Hilbert space (RKHS). This is direct prior art for the
broad connection between key-free recurrence and kernel-based sequence
prediction. It is not a complete-model equivalence to an unspecified KSKBL
core.

## Mathematical mechanism in the source

Let \(X\) be a bounded-variation input path and \(\bar X\) the paper's
time-augmented path. Its normalized signature has tensor levels

\[
S(\bar X)=(1,\bar X^1,\bar X^2,\ldots)\in\mathcal T,
\]

where \(\mathcal T\) is the paper's square-summable Hilbert tensor space.
The induced signature kernel is

\[
K_{\mathrm{sig}}(X,Y)
=\langle S(\bar X),S(\bar Y)\rangle_{\mathcal T}.
\]

It is positive semidefinite by the feature-map identity: for any finite
sequences \(X_1,\ldots,X_m\) and real coefficients \(a_1,\ldots,a_m\),

\[
\sum_{i,j=1}^{m}a_i a_j K_{\mathrm{sig}}(X_i,X_j)
=\left\|\sum_{i=1}^{m}a_i S(\bar X_i)\right\|_{\mathcal T}^{2}\ge 0.
\]

The theorem is stated for the paper's residual recurrence
\(h_{j+1}=h_j+T^{-1}f(h_j,x_{j+1})\), with samples interpreted as regular
discretizations of continuous bounded-variation paths that start at zero and
have total variation at most \(L<1\). Assumption (A1) requires \(f\) to be
Lipschitz in its state and input. Assumption (A2) requires smoothness of the
associated CDE tensor field and square-summability of bounds on its
higher-order differential products. The paper gives a sufficient derivative
and weight-norm condition for feedforward RNNs with smooth activations. It
states that GRU and LSTM dynamics can be rewritten in the residual form, but
leaves verification of (A1) and (A2) beyond feedforward RNNs for future work.
Under (A1) and (A2), Theorem 1 gives an RKHS functional
\(\xi_{\alpha_\theta}(X)=\langle\alpha_\theta,S(\bar X)\rangle\)
such that the residual recurrent output obeys

\[
|z_T-\xi_{\alpha_\theta}(X)|
\le \|\psi\|_{\mathrm{op}}\frac{c_1}{T}.
\]

The bound is an approximation associated with the continuous-time limit and
Euler discretization; it is not an exact identity for every finite discrete
RNN, and it does not automatically cover an unconstrained discrete
transition. Its sequence-to-sequence extension represents each output using
a prefix signature with a corresponding discretization bound.

## Scope and adversarial comparison

- **Established component:** Signature features, their induced positive-
  definite path kernel, and linear prediction in the corresponding RKHS are
  prior art. Király and Oberhauser's signature-kernel work and KSKBL's K13
  audit already constrain claims that ordered path features or signature
  kernels alone are new.
- **Representation versus computation:** Fermanian et al. establish an
  RKHS representation and derive generalization and stability results; they
  also discuss RKHS-norm regularization. The theorem does not replace the
  recurrent update with a bounded-memory, streaming kernel-state algorithm.
  If an implementation uses the signature feature read directly for
  inference, that read passes the kernel-operationality test but remains
  signature-kernel prior art. If the kernel appears only as a post-hoc
  interpretation or training regularizer while inference runs the recurrent
  equation, it does not make that inference implementation kernel-driven.
  The KSKBL predicate depends on the implementation's exact computation graph.
- **Keyless scope:** The RNN formulation has no separate token-indexed
  query-to-key retrieval step. That fact makes it relevant to KSKBL's
  operational Keyless constraint, but does not make ordinary recurrence plus
  a post hoc kernel interpretation a distinct algorithm.
- **Kernel role:** A future KSKBL candidate must state whether its kernel
  changes the causal state update, state retention, or inference-time read.
  Merely observing that a recurrent state induces a feature map or a PSD
  inner product is insufficient; Tino's temporal feature-space analysis and
  the recurrent kernel-machine literature already cover such broad
  constructions.
- **No impossibility claim:** This screen does not rule out finite-state
  approximation, nonlinear readout, or another operative kernel mechanism.
  It does not establish equivalence between the source model and any KSKBL
  candidate.

## KSKBL research consequence

The broad claim “a Keyless recurrent sequence predictor can be described as a
kernel method” is established prior art. Fermanian et al.'s feature-space
prediction may itself count as a kernel read if implemented as stated. A
candidate must identify an inference-time kernel operator or
kernel-governed state law, define the sequence domain and positive-
definiteness conditions, and show a testable property beyond the
signature-RKHS representation, recurrent kernel machines, and the existing
signature-feature screens. It must also state whether its kernel is computed
operationally or only characterizes a function class.

No KSKBL candidate was opened, no originality status changed, and no core
code was added. K0–K16 remain rejected; Phase 1 is non-exhaustive, Phase 2 and
Phase 3 remain open, and Phases 4–6 remain incomplete.

## Primary source

- Adeline Fermanian, Pierre Marion, Jean-Philippe Vert, and Gérard Biau.
  2021. “Framing RNN as a Kernel Method: A Neural ODE Approach.” NeurIPS 2021,
  34, 3121–3134. The official proceedings paper was inspected for its
  signature-kernel definition, assumptions, representation theorem, and
  sequence-to-sequence extension.
  <https://proceedings.neurips.cc/paper_files/paper/2021/file/18a9042b3fc5b02fe3d57fea87d6992f-Paper.pdf>.
- Király and Oberhauser's sequence-kernel construction and related signature
  prior art are recorded in `PRIOR_ART.md`, `candidates/K13/DERIVATION.md`,
  and `ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md`.
