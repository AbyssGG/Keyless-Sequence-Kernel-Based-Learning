# Kernel recurrent systems and KRTRL prior-art screen

## Status

This is a targeted, equation-level prior-art screen, not a global search or an
originality certification. It records relevant work on recurrent state
transitions represented in reproducing kernel Hilbert spaces (RKHSs) and
trained with online recurrent gradients. No KSKBL candidate was opened or
compared at complete-model level. No equivalence class is assigned to a
nonexistent KSKBL core.

## Source and scope

Pingping Zhu, *Kalman Filtering in Reproducing Kernel Hilbert Spaces*, PhD
dissertation, University of Florida, 2013, Appendix E, pp. 135–144. The
[full dissertation](https://ufdcimages.uflib.ufl.edu/UF/E0/04/53/86/00001/ZHU_P.pdf)
was inspected, including Eqs. E-1–E-23, Algorithm E-1, the stated complexity,
and the appendix conclusion.

The screen concerns the Kernel Recurrent System (KRS) and its Kernel
Real-Time Recurrent Learning (KRTRL) procedure. It does not assess the
dissertation's other RKHS Kalman-filter contributions.

## Mechanism reconstructed from the equations

Let \(s_i\in\mathbb{R}^{n_s}\) be the recurrent state and
\(u_i\in\mathbb{R}^{n_u}\) the current input. The dissertation embeds state
and input into RKHSs \(\mathcal{H}_s\) and \(\mathcal{H}_u\), then uses the
product space \(\mathcal{H}_{su}=\mathcal{H}_s\otimes\mathcal{H}_u\):

\[
\psi(s,u)=\phi_s(s)\otimes\phi_u(u),\qquad
s_{i+1}=W_H^\top\psi(s_i,u_i),\qquad y_i=W_m s_{i+1}.
\]

The paper uses Gaussian state and input kernels. The product-feature
construction implies

\[
\langle\psi(s_j,u_j),\psi(s_i,u_i)\rangle
=k_s(s_j,s_i)\,k_u(u_j,u_i).
\]

By its representer expansion, the transition weights at time \(i\) are
represented on supports accumulated from earlier state-input pairs:

\[
\Psi_i=[\psi(s_0,u_0),\ldots,\psi(s_{i-1},u_{i-1})],\qquad
W_H=\Psi_i C_i,\quad C_i\in\mathbb{R}^{i\times n_s}.
\]

Consequently, the transition can be written as

\[
s_{i+1}=C_i^\top q_i,\qquad
(q_i)_j=k_s(s_j,s_i)k_u(u_j,u_i),\quad 0\leq j<i.
\]

This identity follows from the tensor-product feature inner product and the
paper's representer form. It exposes a current-query-to-historical-support
kernel evaluation; it is not a Transformer QKV equation, but it is also not
evidence that the mechanism passes this project's stricter Keyless criterion.

KRTRL differentiates an instantaneous squared-error objective and propagates
sensitivities through the recurrent kernel transition. The paper writes the
derivative recursion in Eqs. E-15–E-18 and the coefficient update in
Eqs. E-20–E-23. New support coordinates are appended to \(\Psi_i\) and
\(C_i\). The sensitivity matrices \(M_{k,i}\) also have a time-indexed
support dimension. This is online recurrent learning over a growing
kernel expansion, not a fixed-resource streaming learner.

## Resource accounting

The numeric hidden state has fixed width \(n_s\), but that width is not the
whole algorithm state:

* The coefficient matrix \(C_i\) has shape \(i\times n_s\).
* The support set \(\Psi_i\) contains \(i\) state-input feature sections;
  a kernel implementation must retain their finite-dimensional centers or
  equivalent support data.
* For each of the \(n_s\) state-weight components, \(M_{k,i}\) has shape
  \(n_s\times i\). The sensitivity collection therefore stores
  \(O(n_s^2 i)\) scalars.
* The dissertation states per-step KRTRL complexity
  \(O(n_s n_y i+n_s^2 i)\), assuming its matrix \(D_i\) is diagonal.

With fixed dimensions and no pruning, summing that per-step bound through
\(T\) online updates gives \(O(T^2)\) total update work. This is a direct
sum of the reported per-step bound, not a separate empirical result. At
inference with a frozen model, support-dependent storage and query cost still
depend on the number of retained training supports; they are not bounded
independently of that count. The thesis's fixed-width \(s_i\) must therefore
not be reported as a constant-size total recurrent state.

## Adversarial comparison with the project contract

| Property | Finding | Scope |
| --- | --- | --- |
| Causal sequence processing | Yes | State update uses \((s_i,u_i)\) to produce \(s_{i+1}\). |
| Positive-definite kernel in the inference operator | Yes | Product of the state and input Gaussian kernels determines the RKHS transition. |
| Learning | Yes | KRTRL applies an online gradient update to the recurrent kernel system. |
| Fixed-width numeric hidden vector | Yes | \(s_i\in\mathbb{R}^{n_s}\). |
| Fixed total memory independent of stream length | No | Support and coefficient dimensions grow with the sample index; the sensitivity matrices also grow. |
| Fixed per-step work independent of support count | No | The reported work is linear in the sample index. |
| Strict project Keyless criterion | Not a clear pass | The transition evaluates the current state-input pair against a support set indexed by prior samples. It has no Transformer QKV projections, but the kernel support read is query-conditioned. Human review is required for any future mapping of this boundary to a candidate. |
| Complete-model equivalence to KSKBL | Not assessed | No admitted KSKBL core currently exists for a full equation-to-equation comparison. |

The conservative classification is **direct mechanism-family prior art** for
kernel-dependent recurrent state transitions and online recurrent learning.
The screen does not establish complete-model equivalence to a generic KSKBL
architecture. It does rule out claims that either ingredient, by itself, is
a new mechanism. It also supplies a concrete counterexample to equating
fixed numeric state width with fixed total memory.

## Research constraints derived from the screen

Any later candidate that uses RKHS expansions over past states, state-input
pairs, or sample supports must compare its complete transition and learning
equations with KRS/KRTRL. It must account separately for numeric state,
support centers, coefficients, sensitivity storage, and support-dependent
inference work. A bounded dictionary alone is not a distinct contribution;
fixed-budget kernel learning is established prior art. A candidate would
need a separately motivated property and a mathematical account of its
approximation, update, and resource guarantees.

## Limits

The source equations and stated complexity were reviewed. The dissertation's
reported experiments and stability discussion were not reproduced. No source
code, data, figures, or experimental claims were used. The literature search
is targeted and non-exhaustive. This screen does not establish global
novelty, legal clearance, or complete-model equivalence to a KSKBL candidate.

## Reference

Pingping Zhu. *Kalman Filtering in Reproducing Kernel Hilbert Spaces*. PhD
dissertation, University of Florida, 2013. Appendix E, “Kernel Recurrent
System Trained by Real-Time Recurrent Learning Algorithm,” pp. 135–144.
[Institutional full text](https://ufdcimages.uflib.ufl.edu/UF/E0/04/53/86/00001/ZHU_P.pdf).
