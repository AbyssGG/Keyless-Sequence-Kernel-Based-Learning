# Tensor-power recurrent models and high-order causal state updates

## Scope

This screen covers Hejia Qiu, Chao Li, Ying Weng, Zhun Sun, Xingyu He, and
Qibin Zhao, “On the Memory Mechanism of Tensor-Power Recurrent Models,”
Proceedings of AISTATS 2021, PMLR 130:3682–3690. The official proceedings
page and full paper were inspected:
[proceedings record](https://proceedings.mlr.press/v130/qiu21a.html),
[full paper](https://proceedings.mlr.press/v130/qiu21a/qiu21a.pdf).

This is a scoped comparison of a recurrent-operator family, not a global
originality verdict. No new KSKBL candidate was opened or admitted.

## Core recurrence

For input \(x_t\in\mathbb{R}^{l}\), hidden state
\(h_{t-1}\in\mathbb{R}^{m}\), and concatenated vector
\(z_t=(x_t,h_{t-1})\), the paper defines a degree-\(p\) tensor-power
transition

\[
h_t=G\cdot z_t^{\otimes p},
\]

where \(G\) is an output tensor symmetric in its first \(p\) indices.
The paper omits bias in the theoretical model and says inhomogeneous terms
can be represented by padding constants. The empirical model adds a bias.
For \(p=1\), the transition is linear; \(p=2\) gives a quadratic recurrence.
The paper also factorizes the symmetric tensors and replaces the integer
degree with a learned real exponent in a multi-branch model.

This recurrence maintains a fixed-width hidden vector and consumes the
current input and previous state. It is operationally keyless under the
repository's no-token-address-read criterion. Its tensor \(G\) is a
transition parameter; the paper does not define it as a positive-definite
kernel on sequences or histories, and it does not give a Mercer-kernel
learning objective.

## Relation to K3 and K13 recurrence components

The K3 state update, in independent coordinates, is

\[
s_t=s_{t-1}+x_t,\qquad
A_t=A_{t-1}+s_{t-1}x_t^\top-x_ts_{t-1}^\top.
\]

Each output coordinate is a polynomial of degree at most two in
\((x_t,s_{t-1},A_{t-1})\). K13's order-two truncated-signature update is

\[
S_t^{(1)}=S_{t-1}^{(1)}+x_t,\qquad
S_t^{(2)}=S_{t-1}^{(2)}
  +S_{t-1}^{(1)}\otimes x_t+\tfrac12 x_t^{\otimes2}.
\]

Its coordinates are also polynomials of degree at most two in the current
input and previous state. For any output coordinate
\(f(z)=c+a^\top z+z^\top Qz\), take symmetric \(Q\) and define
\[
\tilde z=(1,z),\qquad
\tilde Q=\begin{bmatrix}c & a^\top/2\\a/2 & Q\end{bmatrix}.
\]
Then \(f(z)=\tilde z^\top\tilde Q\tilde z\). This is exactly a symmetric
degree-two tensor contraction; linear terms use the constant coordinate and
the constant term uses its square. Applying this construction to every
coordinate shows that both specified transition maps are representable as
restricted \(p=2\) tensor-power recurrent transitions when the hidden state
includes the displayed coordinates.

At the function-computation level, a degree-two tensor-power recurrence can
reproduce each transition and its linear readout. This establishes
containment of the state transition and sequence-to-output map; it does not
identify the papers' training algorithms. Qiu et al. do not define or
analyze the induced K3/K13 feature kernels as kernel-learning methods. This
embedding does not preserve parameter count. K3 and K13 use highly
structured coefficients, while a general tensor-power parameterization can
be much larger. K3 and K13 remain
rejected for their existing signature-kernel overlap; this comparison adds
recurrent-polynomial prior art rather than changing their status.

## Memory and stability results

The paper defines a noisy recurrent-network process
\(s_t=M\cdot s_{t-1}^{\otimes p}+\epsilon_t\). Under its stated
distributional and decoupling assumptions, Theorem 2 gives a
high-probability lower bound on \(p\) when the process has nonsummable
autocovariance. The bound depends on state dimension and the tensor
distribution; it is not an architecture-independent lower bound for all
sequence learners.

For the deterministic recurrence, Theorem 3 assumes \(p>1\) and a
nonzero state-only tensor block. It proves that the Jacobian norm is
unbounded over the full state/input domain, so the transition is not
globally Lipschitz with a uniform contraction constant. This does not prove
that every parameter choice, bounded-input trajectory, or bounded-state
implementation diverges. The paper's learned-degree empirical model and
reported comparisons were not reproduced here.

## Classification and consequences

- **Relation:** K3/K13 transitions are restricted members of the polynomial
  recurrence family. With the same linear readout, their sequence-to-output
  maps are contained in the degree-two tensor-power function class.
- **Kernel relation:** The tensor-power transition tensor is not a Mercer
  sequence kernel. The kernel-based requirement remains a separate gate.
- **Originality effect:** High-order polynomial recurrence, tensor-power
  interactions, learnable degree, and generic long-memory/stability claims
  cannot serve alone as KSKBL novelty claims. The paper does not establish
  equivalence to a complete KSKBL kernel-learning architecture.
- **Evidence limit:** This is an equation-level main-paper screen. The
  supplementary proofs and reported experiments were not independently
  reproduced, and no third-party code or data were used.

A future candidate must distinguish its kernel's domain and inference-time
role, its recurrence from the polynomial tensor-power family, its state and
parameter budgets, and a falsifiable capability under matched assumptions.
