# Stable kernel sequence prediction and contraction screen

**Date:** 2026-12-05
**Status:** Targeted prior-art screen; no candidate registered
**Review type:** AI-assisted equation-level review of primary preprint text,
with publication metadata cross-checked against institutional records

## Research question

Would a causal kernel sequence predictor with a recurrent history state and
explicit stability or contraction constraints provide a distinct KSKBL
mechanism?

The screen asks this before opening a candidate. It does not assume that
kernel-based stability learning is equivalent to a KSKBL architecture, and it
does not treat different application labels as mathematical differences.

## Sources reviewed

### Kernel learning directly on sequence histories

Yongkang Huo, Thomas Chaffey, and Rodolphe Sepulchre, “Kernel Modeling of
Fading Memory Systems,” *IEEE Transactions on Automatic Control* 71(3),
2046–2052 (2026), [DOI 10.1109/TAC.2025.3621991](https://doi.org/10.1109/TAC.2025.3621991);
the inspected primary text is arXiv:2403.11945v4 (13 Nov 2025),
[arXiv record](https://arxiv.org/abs/2403.11945) and
[full text](https://arxiv.org/html/2403.11945). Publication details were
cross-checked against institutional metadata.

The paper represents a time-invariant causal operator by its memory
functional \(F\), which maps the entire past input to the current output. It
equips the past-input domain with a fading-memory-weighted Hilbert norm,
defines a positive-definite kernel on that history space, and learns \(F\)
with regularized least squares. The representer form is a sum of kernel
sections centered at training histories. The work also derives conditions
under which Lipschitz regularization of the learned functional enforces an
incremental small-gain property. It explicitly enables temporal simulation
by evaluating the current output from the past input.

This is direct prior art for keyless kernel-based sequence prediction from
causal histories. It is the closest reviewed work to the broad KSKBL
description “kernel-based learning on sequences.” It does not provide the
project's fixed-size recurrent state: each evaluation is defined over the
past-history function space and the representer expansion depends on stored
training histories. A finite-state, support-independent streaming
realization would be a materially different resource objective, but would
need its own derived update, approximation guarantee, and comparison against
reservoir kernels and recurrent kernel sequence models.

### Recursive temporal kernel from a quantum reservoir

Ce Wang, “Emergent Recursive Kernels in Quantum Reservoir Computing,”
[arXiv:2610.34430v1](https://arxiv.org/abs/2610.34430), posted 2026-10-25.
The [primary arXiv HTML](https://arxiv.org/html/2610.34430) was inspected.
For a fixed input-coupling map and an
independently sampled Haar unitary reused through the stream, the paper
derives, at fixed history length in the large-reservoir-dimension limit,

\[
\kappa_t = b(u_t,v_t) + a(u_t,v_t)\kappa_{t-1},
\qquad \kappa_0=0,
\]

where the local functions \(a\) and \(b\) are positive-semidefinite kernels
derived from the input-dependent quantum channel. The resulting sequence
kernel has a scalar recursive evaluation requiring \(O(L)\) operations per
pair of length-\(L\) histories once the local coefficients are available.
For finite reservoir dimension, the paper reports an \(O(D^{-1})\)
root-mean-square approximation error for fixed history length; the constants
may depend on the history length. The paper also gives a finite-dimensional
quantum-reservoir state and linear readout. Its exact finite-device update is

\[
M_t=V[J_{u_t}+\Psi_{u_t}(M_{t-1})]V^{\dagger},\qquad M_0=0,
\]

where \(M_t=D\rho_t-I_D\) is a traceless Hermitian \(D\times D\) matrix,
\(J_u=\Psi_u(I_D)-I_D\), and \(\Psi_u\) is the input-dependent channel
induced by the fixed writer. Thus the physical reservoir is a fixed-size,
causal, support-independent state realization at fixed \(D\), with at most
\(D^2-1\) real state coordinates. A linear readout of this state is also a
primal finite-feature predictor; the supplement reports a \(p=D^2\)
coordinate solver and dense classical simulation cost \(O(LD^3)\). This is
direct prior art for kernelized finite-state sequence learning. It is not a
trainable classical neural transition, and the paper does not establish
equivalence to an unspecified KSKBL core. The \(D^2-1\) count is a state
coordinate dimension; a finite-bit memory bound additionally requires a
specified numeric precision or quantization model.

The exact finite-device sequence kernel is
\(k_{D,L}(u,v)=\operatorname{Tr}(M_L(u)M_L(v))/D\), the normalized
Hilbert–Schmidt inner product of the two terminal states. A learned linear
readout therefore uses the corresponding state-feature kernel at inference,
not only during training.

For dense feature matrix \(X\in\mathbb{R}^{n\times p}\), the supplement
gives leading primal training cost \(O(np^2+p^3)\) and dual sample-kernel
cost \(O(n^2p+n^3)\). A trained primal readout predicts from one feature
vector without retaining training histories; a dual prediction evaluates
the query against retained supports. These solver choices implement the
same ridge predictor but have different resource costs.

The paper's separate finite feature expansion of the Haar-limit kernel is
\(\Phi_t=\phi_b(u_t)\oplus[\phi_a(u_t)\otimes\Phi_{t-1}]\),
\(\Phi_0=0\). If the local feature ranks are \(r_b,r_a\), its width obeys
\(p_t=r_b+r_ap_{t-1}\). For the generic ranks reported in the supplement,
\(r_b=2,r_a=3\), hence \(p_t=3^t-1\), or 6,560 coordinates at \(t=8\).
This supports a primal readout independent of training supports for a fixed
history length, but feature construction and primal readout width grow as
\(O(3^L)\); it does not give a bounded-width streaming state for unbounded
sequences.
Therefore the earlier blanket statement that Wang lacks a
support-independent predictor is incorrect. The support-indexed cost applies
to the dual kernel-ridge implementation, not to every readout or to the
finite-dimensional quantum reservoir.

This is direct prior art for recursive positive-definite temporal kernels
with input-dependent retention and injection. It is not dismissed because
its derivation uses quantum-reservoir assumptions: the evaluated recursive
kernel is a classical scalar recurrence. A future candidate that uses this
recurrence or a parameter specialization must establish its exact
relationship before implementation. The quantum model, its asymptotic
assumptions, finite-dimensional state realization, finite-dimensional error,
and kernel readout are not assumed equivalent to every possible KSKBL
architecture.

**Overlap classification.** Under the stated fixed-writer, independent-Haar,
fixed-length limit, the paired-history scalar recurrence is the same
mechanism and is a direct overlap. The exact finite quantum-reservoir model
meets the repository's broad necessary criteria: it is causal, learns a
readout with a positive-definite state kernel that affects inference, and
does not retrieve token-addressed values through query-key comparisons.
Thus the broad project descriptor “Keyless Sequence Kernel-Based Learning”
is already occupied by prior art. Reproducing its state/readout system would
overlap substantially; no complete-model equivalence can be assigned to a
future KSKBL core until its transition, parameterization, and training rule
are specified.

### Stable nonlinear kernel predictors

Matteo Scandella, Michelangelo Bin, and Thomas Parisini, “Kernel-Based
Learning of Stable Nonlinear Systems,” arXiv:2409.10212v2, 2025,
[arXiv record](https://arxiv.org/abs/2409.10212) and
[full text](https://arxiv.org/html/2409.10212). The paper was published online
in *IEEE Transactions on Automatic Control* on 2026-07-13,
[DOI 10.1109/TAC.2026.3713076](https://doi.org/10.1109/TAC.2026.3713076).
The mechanism equations below were inspected in the arXiv HTML. Publication
metadata was checked against institutional publication records; the final
publisher-formatted text was not independently equation-audited.

The paper learns a nonlinear finite-lag predictor from input and output
windows. With model order \(m\), its predictor has the form

\[
\hat y_t = f(y_{t-m:t-1}, u_{t-m:t}),
\]

and iterative use of that predictor yields a shift-register state-space
model. Stability conditions are imposed through a viable set of kernel
hyperparameters and a constrained RKHS regularized least-squares problem.
For the scalar formulation shown in the paper, the constraint has the form

\[
\min_{f\in\mathcal H(k_\eta)}
\sum_i \left(f(\bar z_i)-\bar y_i\right)^2
+ \beta \lVert f\rVert_{k_\eta}^2
\quad\text{subject to}\quad
m\lVert f\rVert_{k_\eta}^2 \leq \chi < 1.
\]

The paper derives conditions for BIBS, ISS, and incremental variants,
including \(\delta\)BIBS and \(\delta\)ISS. Its stability mechanism is
therefore more than merely choosing a familiar kernel: the kernel viability
conditions and an RKHS norm bound jointly constrain the learned predictor.
The model class is a nonlinear system-identification predictor with finite
input/output lag windows. Its online state is a shift register; the kernel
expansion evaluates the learned predictor against its support data.

### Kernel identification of causal, nonexpansive operators

Henk J. van Waarde and Rodolphe Sepulchre, “Kernel-based models for system
analysis,” arXiv:2110.11735 (2021),
[arXiv record](https://arxiv.org/abs/2110.11735) and
[full text](https://arxiv.org/html/2110.11735); published in *IEEE
Transactions on Automatic Control* 68(9), 5317–5332 (2023),
[DOI 10.1109/TAC.2022.3218944](https://doi.org/10.1109/TAC.2022.3218944).
The primary full text was inspected.

This work learns causal input-output operators in an operator-valued RKHS.
It gives kernel conditions under which regularized least-squares solutions
are causal and nonexpansive. A scattering transformation reduces general
incremental integral quadratic constraints to a small-incremental-gain
problem. The result is direct prior art for kernel-based causal operator
learning with stability and incremental gain properties. It is not a
specified finite-dimensional recurrent neural sequence layer.

### State-space fading memory and classical approximation

Gustave Bainier, Antoine Chaillet, Rodolphe Sepulchre, and Alessio Franci,
“State-space fading memory,” arXiv:2603.23814v2 (24 Apr 2026),
[arXiv record](https://arxiv.org/abs/2603.23814) and
[full text](https://arxiv.org/html/2603.23814v2). The authors' institutional
record lists the paper as accepted by *IEEE Transactions on Automatic
Control*. The paper defines a state-space fading-memory inequality using a
decaying memory kernel and proves that global \(\delta\)ISS implies
semi-global input-to-state fading memory for time-invariant systems with
equibounded inputs and compact initial-state sets. It also applies the
approximation results of Boyd and Chua to obtain LTI state-space dynamics
with a nonlinear readout for such systems.

Stephen Boyd and Leon O. Chua, “Fading Memory and the Problem of
Approximating Nonlinear Operators with Volterra Series,” *IEEE Transactions
on Circuits and Systems* 32(11), 1150–1171 (1985),
[Stanford record and paper](https://stanford.edu/~boyd/papers/fading_volterra.html).
Their discrete-time result approximates time-invariant fading-memory
operators over bounded input sets by finite-window nonlinear moving-average
operators with polynomial readouts. These results establish that fading
memory, stability-to-fading-memory implications under conditions, and
finite-dimensional or finite-window approximation are not new KSKBL
mechanisms.

## Comparison and scope

| Mechanism | Established overlap | Not established by the reviewed work |
| --- | --- | --- |
| Huo et al. | Kernel learning of the causal memory functional on a fading-memory Hilbert space, kernel-history evaluation at inference, and incremental small-gain regularization | A finite-size recurrent state with support-independent streaming cost |
| Wang | Input-conditioned scalar recurrence for a positive-definite kernel over paired histories; an exact finite-dimensional quantum-reservoir state with linear readout; an explicit Haar feature recursion and primal solver | A trainable classical neural transition or a bounded-width feature state for unbounded sequence length; equivalence to an unspecified KSKBL core |
| Scandella et al. | Finite-lag causal sequence prediction, kernel regression, recurrent shift-register simulation, and stability constraints on learned nonlinear dynamics | Equivalence to an unspecified KSKBL core whose kernel determines a bounded compressed state update; support-independent decode cost |
| van Waarde and Sepulchre | Kernel-based learning of causal input-output operators under nonexpansiveness and incremental dissipativity constraints | A fixed-size recurrent hidden state or a token-level neural sequence architecture |
| Bainier et al. and Boyd–Chua | State-space fading-memory relations, stability implications under stated assumptions, and finite-dimensional or finite-window approximation of fading-memory operators | A kernel-defined, fixed-size, differentiable streaming update with bounded per-token compute |
| Camps-Valls et al. | Fixed multi-tap gamma-filter state, kernel-SVM readout over filtered histories, and composite kernels for cross-scale nonlinear interactions | A support-independent learned readout or a KSKBL computation graph; see `KERNEL_GAMMA_FILTER_SCREEN.md` |
| Tuia et al. (2011) | RKHS-valued gamma-filter state and recursively computed per-tap Gram kernels, inspected from author-posted full text | The exact changes in the 2014 journal follow-up; finite tap count does not imply a finite-dimensional numeric state |
| Van Vaerenbergh et al. (2017) | Corrected per-tap recursive Gram equation and batch/online adaptive combination of those time-scale kernels | A fixed-size, support-independent neural recurrence or full-model equivalence to KSKBL |

Consequently, a learned kernel functional over past sequence histories, an
RKHS predictor with kernel-history readout, input-conditioned scalar
recurrence for a sequence kernel, or the addition of generic stability
constraints is not a distinct mechanism claim. These are established
mechanism families. Huo et al. is direct prior art for the kernel-history
readout; Wang is direct prior art for recursive paired-history kernel
evaluation; Scandella et al. is close prior art for finite-lag kernel
prediction with stability constraints; van Waarde and Sepulchre cover causal
operator learning with incremental properties. None is shown to be fully
equivalent to a future KSKBL core whose kernel induces a trainable,
fixed-size online state update, because no such candidate computation graph
has been specified.

The project’s Keyless admission test must still be applied to exact storage
and read equations. In the Scandella model, the active sequence history is a
fixed-lag shift register, not a token-addressed key/value cache. Its
kernel-expansion support vectors are training examples, not the live token
history. This distinction prevents both errors: classifying every kernel
support evaluation as token-key retrieval, or treating finite-lag kernel
prediction as a new KSKBL core.

## A scoped contraction-versus-recall constraint

The following elementary estimate is a design constraint, not a new theorem
or an originality result.

Let a deterministic recurrent state satisfy

\[
s_{t+1}=F(s_t,x_{t+1}), \qquad s_t\in S,
\]

where the reachable set \(S\) has finite diameter \(R\). Suppose that for
every common input \(x\), the transition is uniformly contractive in state:

\[
\lVert F(s,x)-F(s',x)\rVert \leq q\lVert s-s'\rVert,
\qquad 0\leq q<1.
\]

Suppose the readout \(g(s,x)\) is \(L\)-Lipschitz in state for each fixed
input. Consider two histories that differ at one token and then receive the
same \(k\)-token suffix. Their post-difference states lie in \(S\), so their
state distance is at most \(R\). Applying the contraction inequality once
per common suffix token gives

\[
\lVert s_{t+k}-s'_{t+k}\rVert \leq q^k R.
\]

The readout difference is therefore bounded by

\[
|g(s_{t+k},x)-g(s'_{t+k},x)| \leq Lq^kR.
\]

For finite \(L\), \(R\), and \(q<1\), this upper bound tends to zero. Thus a
globally, uniformly contractive bounded-state system with a Lipschitz readout
cannot retain a lag-independent positive output margin for an arbitrarily
old single-token distinction. This is a special-case recurrence estimate
within the broader fading-memory framework of Boyd and Chua and the
state-space fading-memory literature. It is not a new result. The estimate
does not rule out finite-horizon recall, task-dependent shrinking margins,
nonuniform or input-dependent contraction, noncontractive memory directions,
unbounded state, direct skip paths, or discontinuous readouts. It also does
not imply that BIBS stability and strict incremental contraction are
interchangeable.

## Research disposition

- Do not use strict global contraction as an unqualified KSKBL objective if
  the target task requires nonvanishing sensitivity to arbitrarily delayed
  tokens.
- State the stability notion explicitly. BIBS, ISS, incremental stability,
  nonexpansiveness, and uniform strict contraction have different
  implications.
- Do not register a candidate based only on combining RKHS regression,
  a memory functional on sequence histories, recurrent state, and stability
  regularization.
- Compare any scalar sequence-kernel recurrence against the
  positive-definite recursion of Wang (2026) and the temporal-kernel families
  already screened; a matching update cannot be presented as a new KSKBL
  mechanism.
- Compare multiscale recursive states and kernel interactions against the
  gamma-filter family before proposing a kernel over history scales. The
  2014 recursive RKHS filter requires full-text review before exact
  equivalence or difference can be determined. See
  `KERNEL_GAMMA_FILTER_SCREEN.md`.
- A future memory claim must specify the delay range, state precision or
  robustness model, output margin, and state budget. It must be compared
  against information-theoretic memory bounds, fading-memory approximation
  results, and existing selective, reservoir-kernel, and recurrent-kernel
  sequence mechanisms before a new update is derived.

No K16 was opened. No code, tests, datasets, experiments, or third-party
implementations were added or used. No originality or performance claim is
made. Phase 1 remains targeted and non-exhaustive; Phases 2–3 have no
admitted candidate, so Phases 4–6 remain incomplete.
