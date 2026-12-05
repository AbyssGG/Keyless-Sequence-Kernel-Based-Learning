# Algebraically periodic RNN prior-art screen

## Scope and source

This screen examines Kostadin Yotov, “Algebraically Periodic RNN Cells with
Algebraic-Metric Stabilization—Trainable Exact Finite-Order Kernels via
Orthogonal Conjugation,” *Mathematics* 14(23), 4494 (2026), published
2026-12-05, [doi:10.3390/math14234494](https://doi.org/10.3390/math14234494).
The publisher's full text was inspected on 2026-12-05. This is a targeted
mechanism-family comparison, not a global originality search or a reproduction
of the paper's experiments.

## Mechanism reconstructed from the paper

The article calls the recurrent matrix `W` a “recurrent kernel.” Its central
constraint is exact finite algebraic order,
\[
W^k=I,
\]
for a selected architectural period `k`. In an autonomous linear recurrence,
this makes operator powers periodic. The paper explicitly distinguishes this
operator identity from periodicity of a nonlinear, input-driven hidden-state
trajectory.

For a base matrix `P` with `P^k = I`, the AP-D family uses a positive
diagonal similarity transform `D^(-1) P D`. The AP-Q family uses an
orthogonal conjugation
\[
W(\varphi)=Q(\varphi)P Q(\varphi)^\top,
\]
where `Q` is parameterized by Givens rotations. When `P` is orthogonal,
AP-Q preserves finite order, orthogonality, unit spectral norm, and the base
matrix's spectrum. The standard cell remains
\[
h_t=\tanh(Wh_{t-1}+Ux_t+b),\qquad \hat y_t=Vh_t+c.
\]
The constrained recurrent operator therefore runs inside a fixed-width causal
state recurrence and does not retrieve token-indexed past values.

## KSKBL comparison

The paper is direct prior art for trainable fixed-state RNNs whose recurrent
operator is constrained to an exact finite-order similarity class, including
orthogonal-conjugacy parameterizations and preservation of a chosen operator
spectrum. Do not claim those structural constraints or their basic similarity
proofs as a KSKBL contribution without a substantive distinction.

The word “kernel” has a different meaning from the project's definition. In
the inspected equations, the object called a recurrent kernel is a matrix
operator `W`; the paper does not specify a symmetric function on a declared
domain with positive-semidefinite finite Gram matrices, nor an RKHS feature
map that materially participates in the inference-time sequence operator.
Thus the paper supplies no Mercer sequence kernel under the KSKBL audit
contract. The RNN is keyless in the operational sense that it updates a
fixed-width state without token-addressed retrieval, but Keyless alone does
not satisfy KSKBL's Kernel-Based gate.

This is not complete-model equivalence to KSKBL: no admitted KSKBL core exists
for such a comparison, and AP-RNN is a constrained recurrent baseline rather
than a kernel-based learning mechanism under the project definition. The
article's finite-order structure is still relevant if a future candidate
proposes exact cyclic/finite-order state transport, orthogonal conjugation,
Givens parameterization, or a spectral-conjugacy inductive bias.

The publisher reports task-dependent experimental results and explicitly
states that finite order does not ensure a universal forecasting advantage.
Those experiments were not reproduced in this repository and are not evidence
about KSKBL.

## Design constraints recorded

- Distinguish a recurrent matrix called a “kernel” from a positive-definite
  Mercer/RKHS kernel by its domain, symmetry, Gram-matrix condition, and role.
- Compare proposed finite-order state operators and invariant-preserving
  conjugacies with AP-D and AP-Q before claiming a structural contribution.
- Keep the nonlinear driven-state trajectory separate from powers of the
  recurrent linear operator; `W^k = I` alone does not imply
  `h_(t+k) = h_t` in a general driven nonlinear cell.
- Do not transfer the paper's empirical results to KSKBL.

## Review disposition

This screen records component-level prior art and a precise terminology
boundary. It opens no KSKBL candidate and makes no originality certification.
No code, tests, data, or experiments were added or run. Human review remains
pending.
