# History-space shift-append prior-art screen

## Status and scope

- **Screen date:** 2026-12-05.
- **Candidate status:** K0–K16 remain rejected as KSKBL cores; no K17 was opened.
- **Finding:** Direct prior art for predicting non-Markovian dynamics from explicit history states while transporting already-known history slices exactly.
- **Classification:** Mechanism-family prior art for finite-window history evolution. It is not a positive-definite sequence-kernel learner and is not a complete-model equivalent to an unspecified KSKBL algorithm.
- **Human review:** Pending.

## Primary source

Lennon J. Shikhman, “HS-FNO: History-Space Fourier Neural Operator for Non-Markovian Partial Differential Equations,” arXiv:2605.09523v2 (2026), submitted 2026-05-10 and last revised 2026-05-12.

- [Official arXiv record](https://arxiv.org/abs/2605.09523)
- [Official full text](https://arxiv.org/html/2605.09523)
- [Code repository linked by the paper](https://github.com/lennonshikhman/hs-fno)

The official v2 full text was inspected for its history-state definition, operator decomposition, discrete shift-append rule, training objective, computational claim, finite-dimensional proposition, experiments, and limitations. The implementation, data, and reported results were not independently inspected or reproduced.

## Mathematical mechanism

For delay horizon \(\tau>0\) and spatial function space \(X\), the paper uses the history state

\[
  u_t(\theta,x)=u(t+\theta,x),\qquad
  \theta\in[-\tau,0],\quad x\in\Omega,
\]

with state space \(\mathcal{H}_\tau=C([-\tau,0];X)\). For a step \(0<\Delta t\leq\tau\), the already observed part evolves by the exact identity

\[
  u_{t+\Delta t}(\theta,\cdot)
  =u_t(\theta+\Delta t,\cdot),
  \qquad \theta\in[-\tau,-\Delta t].
\]

The learned map \(P_\Theta\) predicts only the newly exposed future slice. The complete update is

\[
  G_\Theta(u_t;\mu,\tau,\Delta t)
  =\operatorname{ShiftAppend}\left(
    u_t,P_\Theta(u_t,\mu,\tau,\Delta t)
  \right).
\]

On a discrete history grid with \(M+1\) slices and a one-grid-step update, this reduces to

\[
  S(h_0,\ldots,h_M)=(h_1,\ldots,h_M,\Phi(h_0,\ldots,h_M)),
\]

where \(\Phi\) is the next-slice map. Thus the first \(M\) output slices are copies of known inputs; only the final slice is learned. The paper's supervised objective compares the assembled history update with a reference solver and also considers optional rollout and semiflow-consistency losses.

## Comparison with the KSKBL contract

| Property | HS-FNO | KSKBL implication |
| --- | --- | --- |
| Sequence domain | A delay-PDE history segment on a fixed interval, discretized as a history field. | Direct prior art for explicit finite-window history as a predictive state. |
| Update | Exact shift of known slices plus a learned future-slice predictor. | Exact history transport and appending new information are not sufficient originality claims. |
| Kernel | The predictor is a Fourier neural operator over history and spatial coordinates. The paper does not define a Mercer kernel on sequence prefixes or an RKHS kernel update/read. A spatial interaction kernel in a benchmark equation belongs to the simulated system, not to the HS-FNO sequence-learning mechanism. | Does not meet KSKBL's operative positive-definite sequence-kernel gate. Fourier spectral convolution must not be relabeled a Mercer sequence kernel without a separate PSD construction. |
| Memory | Stores and processes an explicit history window; state/input size depends on history resolution and horizon. | Differs from a fixed-width summary of an unbounded token prefix. The KSKBL fixed-state goal is not itself evidence of novelty. |
| Cost claim | Predicts one new spatial slice rather than all \(M+1\) history slices, reducing output dimension and final-layer cost. The predictor still receives the history field. | Do not restate the output-dimension reduction as a demonstrated reduction in full-model latency or in the cost of processing history. |
| Learning task | Supervised neural-operator surrogate for delay and memory-driven PDE evolution. | Different domain and objective from general token sequence learning; no complete-model equivalence is established. |

HS-FNO narrows the design space: a proposal that explicitly stores a finite history window and applies shift-append cannot claim that update organization as new. A compact fixed-size state whose specified Mercer kernel materially changes the causal update or read would have a different resource contract, but it would still need comparison with recurrent kernel machines, path/signature kernels, kernel analog forecasting, kernel state-space models, and online kernel-operator learning. Substituting a kernel regressor for \(P_\Theta\) alone would be a combination of known components, not an originality argument.

## Adversarial assessment

**Developer case.** HS-FNO addresses a concrete non-Markovian PDE problem by separating deterministic history transport from prediction. Its explicit window and Fourier-operator predictor do not define a learned fixed-size kernel state for arbitrary token prefixes.

**Reviewer case.** Generic claims to history-aware prediction, exact shifting of retained history, appending a predicted slice, or reducing the learned output to only newly exposed information overlap this source. The result is also adjacent to kernel analog forecasting on delay coordinates, which already establishes kernel-based prediction from finite history covariates. A KSKBL claim must state its kernel domain, positive-definiteness, inference-time role, state bound, and learning objective, then show a property that is not just HS-FNO's explicit window with a different predictor.

**Decision.** Record HS-FNO as direct prior art for finite-window shift-append history evolution and adjacent prior art for non-Markovian sequence prediction. Do not classify it as a Mercer sequence-kernel algorithm or as exactly equivalent to a KSKBL candidate. No candidate was opened, and no originality disposition changed.

## Limitations

- This is a targeted screen, not an exhaustive search of delay equations, history-space operators, or sequence models.
- The source is an arXiv preprint; peer-review status was not verified.
- The reported experiments and code were not independently reproduced or audited.
- The comparison is scoped to the published mathematical specification, not every possible FNO or kernel-operator implementation.
- This screen provides no global originality certification.
