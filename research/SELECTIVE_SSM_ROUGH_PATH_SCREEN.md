# Selective SSM rough-path theory screen

## Source and scope

Nicola Muca Cirone, Antonio Orvieto, Benjamin Walker, Cristopher Salvi, and
Terry Lyons, “Theoretical Foundations of Deep Selective State-Space Models,”
NeurIPS 37 (2024),
[DOI 10.52202/079017-4041](https://doi.org/10.52202/079017-4041),
[official paper](https://proceedings.neurips.cc/paper_files/paper/2024/file/e6231c5f46598cfd09ff1970524e0436-Paper-Conference.pdf).
This screen inspected the paper's Linear CDE formulation, Theorems 4.1–4.3,
Corollary 4.4, Proposition 4.5, signature expansion, and experiment setup.
Reported results and released code were not reproduced.

This review tests whether input-controlled state dynamics, rough-path
interactions, or a random recurrent feature kernel could supply an unoccupied
KSKBL core mechanism. It is a prior-art screen, not a candidate proposal.

## Mathematical mechanism

The paper writes a family of selective sequence recurrences as a Linear
Controlled Differential Equation (CDE):
\[
dZ_t^X=\sum_{j=1}^{d_\omega}A_j Z_t^X\,d\omega_t^{X,j}
            +B\,d\xi_t^X,
\qquad Z_0^X=Z_0.
\]
Here \(\omega^X\) and \(\xi^X\) are continuous path transforms of the input
trajectory and serve as state-transition and input gates. The state is
causal and finite-dimensional for a fixed hidden width. The paper maps S4 and
Mamba-style recurrences into this framework under the respective gate choices.

The state has a signature expansion. With \(I\) ranging over words in gate
channels and \(A_I\) the corresponding ordered matrix products, the paper
derives
\[
Z_t^X=
\sum_I A_I Z_0\,\operatorname{Sig}(\omega^X)_{0,t}^{(I)}
+\sum_{i=1}^{d_\xi}\sum_I A_I B_i
  \int_0^t\operatorname{Sig}(\omega^X)_{s,t}^{(I)}\,d\xi_s^{X,i}.
\]
This is a linear combination of ordered iterated-integral features of the
gated path, not a new signature construction. The paper's diagonal closure
reduces to endpoint and pairwise transformed-input terms; its dense case has
strictly greater closure in the stated setting. Chaining diagonal CDEs can
recover the theorem's target class when chain length and hidden widths are
large enough.

Theorem 4.2 shows, under Theorem 4.1's compact path-domain and gate
assumptions (including time and squared-time gate channels), that random
matrices with entries \(A_{j,ab}\sim\mathcal{N}(0,1/N)\) and
\(Z_{0,a},B_{ab}\sim\mathcal{N}(0,1)\) admit a final linear readout
approximating each target in the specified functional class with probability
tending to one as hidden width \(N\) grows. This is a target-wise
approximation statement, not a finite-width universal guarantee or a
sequence-length/compute bound. The authors explicitly connect the result to
reservoir computing and kernel methods.

## Induced kernel interpretation

For fixed recurrent parameters \(\theta\), including a fixed random draw,
define a feature on path-time pairs by
\[
\varphi_\theta(X,t)=Z_t^X\in\mathbb{R}^{N},\qquad
K_\theta((X,t),(X',t'))=
\langle Z_t^X,Z_{t'}^{X'}\rangle_2.
\]
For any finite set \(u_1,\ldots,u_m\) of path-time pairs and coefficients
\(c_1,\ldots,c_m\),
\[
\sum_{i,j=1}^m c_i c_j K_\theta(u_i,u_j)
=\left\|\sum_{i=1}^m c_i\varphi_\theta(u_i)\right\|_2^2\geq 0.
\]
Thus each fixed finite-state CDE feature map induces a positive-semidefinite,
finite-rank kernel. This is an independent feature-map consequence of the
paper's state equation; it is not presented as a new kernel by the authors.
Positive definiteness does not imply characteristicness, and the kernel
inherits the information losses of the chosen state feature.

More generally, every map from prefixes to a finite-dimensional vector
induces a PSD Gram function by the same identity. Therefore the induced CDE
kernel is a valid interpretation of its state features, but the identity
alone does not turn a CDE recurrence into an explicit kernel computation.
Unlike a purely post-hoc Gram definition, the paper analyzes random CDE state
features and a trained linear readout, and explicitly connects this setup to
kernel methods and reservoirs. This makes it strong feature-kernel family
prior art. The induced-kernel identity alone does not establish a new kernel
update algorithm or complete-model equivalence. KSKBL's kernel-core gate must
distinguish a model-specified kernel-derived update or readout from a Gram
function defined after an arbitrary state map. The formal project-specific
scope rule and proof are in `FOUNDATIONS.md`.

## Relation to KSKBL

- **Keyless under the project definition:** The state is updated from the
  current input and prior state; the reviewed recurrence does not store
  token-indexed addresses for query-based retrieval.
- **Sequence-kernel feature:** Under the repository's feature-map criterion,
  the state induces a PSD kernel on causal path prefixes. A trainable linear
  readout uses this finite feature state at inference time. This is direct
  mechanism-family overlap with keyless recurrent sequence-kernel features.
- **Different source framing:** The paper presents selective SSMs, Linear
  CDEs, reservoir features, and rough-path expressivity; the finite-rank
  kernel formula above is an explicit mathematical inference from its state
  feature map, not a claim about the authors' terminology.
- **No complete-model equivalence:** This does not make every KSKBL
  architecture equivalent to Mamba or a Linear CDE. It rules out novelty
  claims based solely on causal input-controlled linear state evolution,
  signature-mediated higher-order interactions, random fixed recurrent
  features with a linear readout, or their generic kernelization.
- **Resource limits:** Dense state matrices require costs beyond a simple
  linear-in-sequence-length description: direct dense matrix-vector updates
  cost \(O(d_\omega N^2)\) per step at hidden width \(N\), before gate and
  solver costs. Diagonal transitions reduce this term to \(O(d_\omega N)\)
  but have a narrower function class in the stated theorem; chaining can
  restore expressivity at the cost of additional depth and computation. No
  KSKBL hardware or performance conclusion follows from the paper.

## Adversarial conclusion

This is strong prior art for causal, fixed-state, input-controlled path
features; signature-series expressivity of linear CDE states; diagonal versus
dense transition expressivity; and random-reservoir feature readouts. Under
KSKBL's current operational definitions, an induced state-feature kernel
places the broad “keyless recurrent sequence kernel plus learned readout”
category within existing research. A new candidate must specify a different
kernel-dependent operator or a task/resource theorem beyond these results,
signature kernels, recurrent kernel machines, and predictive-state methods.
No KSKBL candidate was opened, and no originality conclusion was assigned to
an unspecified complete model.

The paper's stated experiments were inspected as source claims only. No code,
data, figures, or reported results were copied or reproduced.
