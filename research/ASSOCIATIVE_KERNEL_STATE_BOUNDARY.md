# Associative kernel-state composition boundary

## Status

This is a Phase 2 design-constraint note, not a KSKBL candidate. It derives
the exact composition condition required by a particular prefix-scan
formulation and gives a scoped counterexample to fixed-degree polynomial
closure for one nonlinear recurrent-kernel transition. The algebra is
standard and no theorem novelty is claimed. No K17 was opened.

## Research question

What additional representation is needed to turn a tokenwise recurrent-kernel
transition into an exact associative prefix scan with chunk summaries whose
size is independent of sequence length?

The requirement combines four separate properties:

1. The transition reads only the current token and recurrent state.
2. A positive-definite kernel materially affects the inference-time
   transition or its chunk-summary action.
3. The online state has a fixed dimension independent of token count.
4. Parallel training preserves the tokenwise recurrence through an
   associative composition of chunk summaries.

This is a closure question, not an asserted novelty gap. Recurrent kernel
machines already provide fixed-width causal kernel recurrences; exponentially
weighted signatures provide truncated path-feature states with a modified
Chen identity for associative scans; and Volterra signatures provide
kernel-weighted ordered path features and a Volterra-Chen composition law.
Random Fourier signature features also provide fixed-state causal kernel
approximations at a fixed truncation order. These mechanisms differ in their
state spaces, objectives, and complexity, so this note does not claim full
model equivalence among them. Their presence rules out treating the broad
combination "keyless history + a sequence kernel + finite state + scan" as a
new contribution by itself. The remaining question here is only the exact
closure requirement for a specified left-to-right recurrence.

## Exact chunk-composition condition

Let \(\mathcal X\) be an input space and \(\mathcal S\) a state space. For
each token \(x\in\mathcal X\), let \(T_x:\mathcal S\to\mathcal S\) be a
deterministic causal transition. For a word
\(w=(x_1,\ldots,x_n)\), define

\[
F_w=T_{x_n}\circ\cdots\circ T_{x_1},\qquad F_\epsilon=I.
\]

For words \(u\) followed by \(v\), the induced maps satisfy

\[
F_{uv}=F_v\circ F_u.
\]

This identity is associative because function composition is associative.
It does not imply that a chunk map has a compact representation.

An exact prefix-scan implementation with fixed-size chunk summaries needs a
summary space \(\mathcal M\), an associative operation \(\star\), an identity
\(e\), and an action \(\rho:\mathcal M\times\mathcal S\to\mathcal S\) such
that

\[
\begin{aligned}
\eta(\epsilon)&=e,\\
\eta(uv)&=\eta(u)\star\eta(v),\\
\rho(\eta(w),s)&=F_w(s),\\
\rho(a\star b,s)&=\rho(b,\rho(a,s))
\end{aligned}
\]

for all words and reachable states. The final identity fixes scan order:
combine the summary for the left chunk before the right chunk. These
conditions are sufficient for the scan to reproduce the sequential state.
They are necessary for this particular exact scan-summary formulation, not
for every possible parallel algorithm. The summary dimension and its
precision must be counted separately.

For an affine transition \(T_x(s)=A_xs+b_x\), the summary \((A,b)\) is
closed:

\[
(A_1,b_1)\star(A_2,b_2)
= (A_2A_1,\;A_2b_1+b_2).
\]

This is the established affine-map scan. A dense \(H\)-state summary stores
\(H^2+H\) scalars per prefix; elementwise or structured transitions can
reduce that cost under their assumptions. This identity is not a new
sequence mechanism or kernel contribution.

## Nonlinear kernel-recurrence witness

Liang et al. define the recurrent kernel memory cell

\[
c_t=\widetilde Xx_t+q_\theta(c_{t-1}),\qquad
h'_t=q_\theta(c_t),\qquad y_t=Ah'_t,
\]

where \(c_t\in\mathbb R^j\) and \(q_\theta\) acts pointwise. This is direct
prior art for keyless recurrent kernel sequence prediction. For a fixed
model width \(j\), its online state is fixed-size. The nonlinear recurrence
is sequential as written; a scan requires a compact representation of
composed transition maps. See
`KERNEL_CAUSAL_STATE_SCREEN.md` and `PREFIX_SCAN_SCREEN.md`.

A scoped witness uses the scalar polynomial kernel
\(k(u,v)=(uv)^2\), which is positive definite because it is the feature
inner product \(\phi(u)\phi(v)\) for \(\phi(u)=u^2\). In the RKM notation
\(k(u,v)=q(uv)\), this gives the kernel profile \(q(a)=a^2\) and Mercer
kernel \(k(u,v)=(uv)^2\) on \(\mathbb R\). For the one-dimensional memory
update, set \(\widetilde Xx_t=x_t\), giving

\[
T_x(c)=x+c^2.
\]

Take scalar tokens \(x_t\in\mathbb R\), and let
\(P_0(c)=c\) and \(P_{t+1}(c)=x_{t+1}+P_t(c)^2\). If \(P_t\) is monic
of degree \(2^t\), then \(P_t^2\) is monic of degree \(2^{t+1}\), and
adding \(x_{t+1}\) does not change its leading term. By induction,
\(\deg P_t=2^t\) for every token sequence. Therefore no polynomial summary
with a fixed maximum degree represents all of these composed maps exactly.
The standard-library diagnostic
`diagnostics/verify_quadratic_composition_degree.py` checks this recurrence
with exact integer coefficients for finite lengths.

This witness rules out only representing every composed map in this family
by a polynomial in the incoming state whose maximum degree is fixed
independently of sequence length. Since any scalar state \(s\) is reachable
from initial state zero by one token \(x=s\), chunk composition must act on
the full scalar state domain for this input domain. The result does not rule
out other exact encodings, non-polynomial summaries, restricted input sets,
approximation, or different state transitions. It is not a lower bound for
all fixed-dimensional summaries and is not a KSKBL mechanism.

## Adversarial prior-art assessment

- **Recurrent kernel machines.** The 2019 RKM already defines a causal,
  kernel-dependent recurrent state and next-word prediction. Its nonlinear
  memory recurrence is sequential as written. The paper's state width \(j\)
  is a model dimension, not the number of observed tokens.
- **Exponentially weighted signatures.** Bloch et al. define causal,
  memory-weighted ordered path features, a finite tensor state at a chosen
  truncation depth, and a modified Chen identity that enables parallel scan.
  Their explicit feature map also induces a positive-semidefinite sequence
  kernel. This is strong prior art for the broad kernel/sequence/state/scan
  combination, but not asserted equivalent to the RKM transition or to an
  unspecified KSKBL model.
- **Volterra signatures.** Hager et al. define kernel-weighted ordered path
  features, a Volterra-Chen concatenation identity, and an induced
  positive-definite path kernel. Their exponential-kernel cases admit a
  tensor-algebra state-space ODE. This occupies a closely related path-kernel
  mechanism family, without establishing complete-model equivalence.
- **Random Fourier signature features.** Tóth et al. provide finite,
  streaming sequence-feature approximations whose feature inner products are
  positive-semidefinite kernels. Fixed truncation gives fixed state with
  truncation-dependent resource cost. This is additional prior art for
  keyless causal kernel features and streaming, not an exact equivalence to
  the nonlinear RKM witness.
- **Affine recurrent scans.** Associative composition of affine maps is
  established. Reparameterizing this scan or adding a post-hoc PSD
  state kernel does not create a distinct KSKBL operator.
- **Prefix-scannable models.** Yau et al. cover associative scans and fixed
  tree semantics for non-associative aggregators. A fixed tree can change
  the result of the original left fold, and their online tree state may grow
  logarithmically with the number of chunks. Their use of “state kernel”
  means a transition map, not a positive-definite kernel.
- **Finite groups and weighted automata.** These provide established
  finite-dimensional or finite-state composition representations. K12 and
  the automata screens already record this overlap.
- **Kernel ridge attention.** KRA has associative block maps, but its
  function-level prediction involves query-to-history kernel reads and does
  not pass the repository's strict Keyless rule. See
  `KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`.

The search is non-exhaustive. These comparisons establish neither global
novelty nor impossibility for the conjunction of resource constraints.
Nonlinear parallel-training methods also show that failure of this particular
summary formulation is not a general barrier to parallel training; see
`NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md`. This audit does not
identify a residual capability that is both absent from the cited works and
established by a KSKBL candidate.

## Research consequence

Do not infer fixed-size parallelizability from associativity of function
composition alone. Any future candidate must exhibit its chunk-summary
encoding, associative operator, exact action on the recurrent state, kernel
validity and inference-time role, and bit/compute cost as a function of
sequence length. It must then be compared against RKM, PSM, affine scans,
weighted automata, finite-group composition, KRA, EWS, Volterra signatures,
fixed-state signature-feature approximations, DEER, ParaRNN, and tree-defined
nonlinear recurrences before implementation. Separate exact chunk-summary
scans from iterative parallel solves and models that change the recurrence's
tree semantics.

No such operator is established here. Phase 2 remains open; no candidate or
KSKBL model code was added, and Phases 3–6 remain incomplete. A separate
diagnostic script records the scoped degree check.

## References

- Kevin J. Liang, Guoyin Wang, Yitong Li, Ricardo Henao, and Lawrence Carin.
  2019. “Kernel-Based Approaches for Sequence Modeling: Connections to
  Neural Methods.” NeurIPS 2019.
  [Proceedings paper](https://proceedings.neurips.cc/paper_files/paper/2019/file/7e9e346dc5fd268b49bf418523af8679-Paper.pdf).
- Alexandre Bloch, Benjamin Walker, Joël Mouterde, Sam Morley, Samuel N.
  Cohen, and Terry Lyons. 2026. “Extending SSMs with the Exponentially
  Weighted Signature.” arXiv:2603.19198v3.
  <https://arxiv.org/abs/2603.19198>.
- Paul P. Hager, Fabian N. Harang, Luca Pelizzari, and Samy Tindel. 2026.
  “The Volterra Signature.” arXiv:2603.04525v2.
  <https://arxiv.org/abs/2603.04525>.
- Csaba Tóth, Harald Oberhauser, and Zoltán Szabó. 2025. “Random Fourier
  Signature Features.” *SIAM Journal on Mathematics of Data Science*, 7(1),
  329–354. <https://doi.org/10.1137/23M1620478>.
- Morris Yau, Sharut Gupta, Valerie Engelmayer, Kazuki Irie, Stefanie
  Jegelka, and Jacob Andreas. 2026. “Sequential Parallel Duality in Prefix
  Scannable Models.” ICLR 2026. See the official source record in
  `PREFIX_SCAN_SCREEN.md`.

DEER, ParaRNN, GTF-DEER, and tree-defined nonlinear models are screened
separately in `NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md`. Their
parallelization mechanisms are not a compact summary representation for the
original transition and do not specify a KSKBL Mercer-kernel core.
