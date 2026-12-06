# Kernel causal-state prior-art screen

## Review status

This is a prior-art and design-boundary audit, not a new candidate. It does
not change the rejected status of K0–K11, establish a KSKBL algorithm, or
certify global originality. The source review was performed on 2026-12-05.
No source code was copied or run, and no experiment was performed.

## Research question

Can a causal sequence learner maintain and update a useful kernel-defined
predictive state with fixed, data-independent storage, without retrieving
token-indexed historical contents or querying a growing library of past
training windows?

This question is deliberately narrower than “can kernels represent sequence
histories?” Sequence kernels, predictive-state representations, reproducing
kernel Hilbert space (RKHS) causal states, recurrent kernel models, and kernel
filters already answer that broad question in multiple ways. The unresolved
part would have to identify a specific process family, permitted
continuation set, state budget, learning objective, and measurable capability
or approximation guarantee. Those
items have not yet been fixed, so this is not a candidate mechanism.

Generalized Residual Closure (GRC) is an additional adjacent boundary, not a
solution to this open question. Its finite Hankel–Schur section relates
registered past and future tests and explicitly connects the result to
predictive-state, spectral system-identification, and weighted-automata
methods. Its positive-semidefinite stable–plastic operator acts on response
residuals, while its callable relation “kernel” is not a Mercer function on
prefix pairs in the inspected equations. GRC is a broad continual-learning
framework, not a specified KSKBL sequence predictor. This source does not
narrow the missing task/process/resource contract enough to open a candidate.
See P212 and `GENERALIZED_RESIDUAL_CLOSURE_PRIOR_ART_SCREEN.md`.

## Established kernel causal-state mechanism

Let h denote an observed history and let P_h be its conditional law over a
specified future variable Y. Assume that the relevant conditional laws
exist and that the feature maps are Bochner integrable. For a
positive-definite kernel k_Y with feature map φ_Y into an RKHS, the
conditional mean embedding is

\[
\mu_h = \mathbb{E}_{Y\sim P_h}[\phi_Y(Y)].
\]

If k_Y is characteristic on the relevant family of future laws, equality of
these embeddings identifies equality of those laws. The induced state
similarity

\[
k_{\mathrm{pred}}(h,h') = \langle \mu_h,\mu_{h'}\rangle_{\mathcal{H}_Y}
\]

is positive definite by the feature inner-product construction. Brodu and
Crutchfield define predictive-equivalence causal states and represent them
in an RKHS this way. Their 2022 paper also develops causal-state evolution
and prediction through an estimated evolution operator.

For finite observations (x_i, y_i), their empirical estimator includes

\[
G^X_{ij}=k_X(x_i,x_j),\qquad
\alpha(x)=(G^X+\gamma I)^{-1}K_X(x),
\]

and

\[
\widehat{\mu}_x=\sum_{i=1}^{N}\alpha_i(x)\,k_Y(y_i,\cdot).
\]

Here x_i are past windows, y_i are associated future windows, and K_X(x)
contains the kernel comparisons between the current past x and the stored
past windows. Thus the empirical estimate uses a sample-dependent basis and
query-to-window kernel evaluation. It is not an O(1)-storage streaming
algorithm as written. This observation is about the empirical estimator; it
does not negate the conceptual causal-state representation or the
continuous-time state-evolution model in the 2022 paper.

Jurgens and Brodu's 2025 paper develops the empirical kernel causal-state
algorithm and diffusion coordinates for predictive structure. Its stated
scope focuses on estimating and analyzing the causal-state set; it explicitly
leaves inference of the empirical causal-state dynamics for future work in
the reported applications. Its finite-sample state coordinates are based on
the empirical sequence set, so low-dimensional diffusion coordinates are
not by themselves a proof of an exact, fixed-size recurrent closure.

## Adversarial comparison with KSKBL

The following are already occupied mechanisms or claims:

1. Defining a state as the conditional distribution of future observations.
2. Embedding that distribution in an RKHS with a characteristic kernel.
3. Comparing predictive states with the induced RKHS inner product or
   maximum mean discrepancy (MMD).
4. Treating predictively equivalent histories as the same causal state.
5. Evolving causal-state representations and using them for prediction.
6. Estimating states by kernel comparisons with stored past/future samples.

A candidate that sets s_t to the characteristic embedding of the conditional
law of the entire future given H_t, updates that law by conditioning on the
next observation and shifting the future where regular conditional laws
exist, and reads conditional expectations from the same RKHS state has the
established predictive-state semantics. A finite-horizon target alone does
not guarantee this shifting closure. A finite feature approximation, neural
parameterization, alternate notation, or PyTorch implementation does not
alone make the state mechanism distinct.

This is not a claim that the complete kernel ε-machine is identical to a
neural next-token layer. The 2022 work is a process-discovery and causal-state
framework with its own assumptions and estimators. A KSKBL proposal could
differ in its learning objective, process family, online update, error
criterion, or resource guarantee. Each such difference would need an explicit
mathematical comparison; merely adding a trainable transition or imposing a
fixed state budget would not establish a substantive contribution.

The project-specific Keyless test also needs careful application. The
conceptual causal-state update does not require token-addressed historical
Key/Value retrieval. However, the empirical estimator compares a current
history window with a stored set of training histories and constructs a
state from associated future samples. That is sample-support retrieval, not
the Transformer's token-indexed KV cache, but it must be disclosed and
separately assessed under the repository's no-address rule. Calling either
form “Keyless” without describing its read operation is insufficient. The
empirical support-window coefficients are not a Transformer key/value (KV)
cache, but they do constitute kernel lookup over training windows.

## Adjacent fixed-dimensional kernel predictive filters

Hefny, Downey, and Gordon's 2018 AAAI Conference on Artificial Intelligence
paper, “Predictive State Representation with Random Fourier Features”
(RFF-PSR), constructs predictive states for controlled
dynamical systems as conditional distributions of future observations given
future actions. It combines random Fourier features (RFFs), kernel
embeddings, moment matching, and local optimization. Hefny et al.'s 2018
International Conference on Machine Learning paper, “Recurrent Predictive
State Policy” (RPSP), then uses an RFF-PSR as a recursive filter in a
differentiable recurrent policy. Its state extension is linear,
its state conditioning uses kernel Bayes rule, and its filter can be
optimized through prediction error with backpropagation through time. The
reported implementation uses a finite RFF representation followed by
principal component analysis (PCA); the paper reports feature dimensions
between 10 and 30 for its experiments.

Under the project's operational Keyless rule, these recursive filters do
not retrieve token-indexed historical contents by querying token addresses.
They are direct prior art for fixed-dimensional, kernel-feature,
predictive-state sequence computation and for training such a recurrent
filter. A proposal that reuses predictive future features, extension and
conditioning, and prediction-error training would have substantial
mechanism overlap.

The comparison remains scoped. These papers study controlled systems and
partially observable reinforcement learning, condition on future actions,
and use a finite k-step predictive target and their own feature construction.
They are not asserted equivalent as complete models to an unconstrained
next-token neural sequence layer. That difference defines a comparison
requirement, not an originality claim. A KSKBL proposal must identify a
task-level capability beyond these predictive-state filters and demonstrate
it under matched horizon, state dimension, parameter budget, and learning
objective.

## Recurrent kernel machines for sequence modeling

Liang, Wang, Li, Henao, and Carin (NeurIPS 2019) derive a recurrent kernel
machine (RKM) directly as a sequence model. Their memory-cell form is

\[
c_t = \widetilde{X}x_t + q_\theta(c_{t-1}),\qquad
h'_t = q_\theta(c_t),\qquad y_t = A h'_t.
\]

The paper defines a Mercer kernel through an implicit feature map and uses
the recursive memory cell to evaluate a kernel on causal sequence features.
For a language model, the output is used to predict the next word. The paper
also adds feedback and dynamic gates to derive RKM-LSTM and RKM-CIFG. The
authors report word-level language-model perplexity on Penn Treebank and
WikiText-2. Those experiments were not reproduced in this repository.

Under the project's operational Keyless criterion, the RKM memory cell
recursively carries a fixed-dimensional state and does not retrieve
token-indexed historical values by comparing a current query with stored
token addresses. Its learned kernel filters and recurrent state are still
material parts of the algorithm; they must not be described as a mere
Key-projection deletion. This is direct prior art for keyless recurrent
kernel sequence learning and next-token prediction.

The finding is not full-model equivalence to any unspecified KSKBL model.
The RKM paper establishes a substantial mechanism-family boundary. Any
candidate must be compared equation by equation against its kernel
construction, memory update, feedback, and readout. Changing the pointwise
function, adding gates, or changing projections is not by itself a
task-level distinction. No new task gap or K12 candidate is inferred from
this paper.

## Candidate disposition

No K12 candidate is opened. This screen identifies a direct prior-art
boundary, not a new operator. The generic direction “kernelized predictive
state with causal state evolution” is not available as an originality claim.
The remaining research question is to identify a constrained sequence task
where a kernel-dependent update has a provable or measurable advantage over
kernel ε-machines, RFF-PSR/RPSP, recurrent kernel machines, finite-state
predictors, recurrent kernel filters, and existing sequence-kernel models.
A fixed-dimensional state or support-free feature map alone is not a gap
because these methods already occupy that mechanism family in their stated
settings. No such task-level gap, operator, theorem, implementation, or
learning result is established here.

Phase 1 remains in progress. Phase 2 remains in progress. Phase 3 remains
open. Phases 4–6 remain incomplete.

## Primary sources checked

- Nicolas Brodu and James P. Crutchfield, “Discovering causal structure with
  reproducing-kernel Hilbert space ε-machines,” Chaos 32, 023103 (2022),
  DOI: 10.1063/5.0062829. The primary full text was inspected for the
  predictive-equivalence definition, RKHS causal-state embedding, state
  evolution, and prediction procedure.
- Alexandra M. Jurgens and Nicolas Brodu, “Inferring Kernel ε-Machines:
  Discovering Structure in Complex Systems,” Chaos 35, 033162 (2025),
  DOI: 10.1063/5.0242981; arXiv:2410.01076. The primary full text was
  inspected for the empirical estimator, sample-window kernel lookups,
  diffusion coordinates, and stated scope of the dynamics.
- Ahmed Hefny, Carlton Downey, and Geoffrey J. Gordon, “An Efficient,
  Expressive and Local Minima-Free Method for Learning Controlled Dynamical
  Systems,” AAAI 2018, DOI: 10.1609/AAAI.V32I1.11773. The primary proceedings
  paper and the RFF-PSR algorithm were inspected.
- Ahmed Hefny, Zita Marinho, Wen Sun, Siddhartha Srinivasa, and Geoffrey
  Gordon, “Recurrent Predictive State Policy Networks,” ICML 2018, PMLR
  80:1949–1958. The primary proceedings paper and supplement were inspected
  for the state update, kernel Bayes conditioning, RFF feature construction,
  and differentiable training path.
- Kevin J. Liang, Guoyin Wang, Yitong Li, Ricardo Henao, and Lawrence Carin,
  “Kernel-Based Approaches for Sequence Modeling: Connections to Neural
  Methods,” NeurIPS 2019. The primary full text was inspected for the
  recursive memory-cell equation, Mercer-kernel construction, feedback and
  gating variants, and language-modeling scope.

The papers' experiments were not reproduced. The conclusions above are
equation- and scope-level screening findings, not a complete model
equivalence proof and not a global novelty search. Human review remains
pending.

## K14 follow-up: predictive-law quotient kernel

K14 tests the finite-alphabet future-law version of the question above. It
uses the explicit kernel

\[
  k_{\mathrm{cyl}}(y,y')=\sum_{n\ge 1}2^{-n}
  \mathbf{1}\{y_{1:n}=y'_{1:n}\}
\]

and embeds a conditional future law by its weighted cylinder probabilities.
This is a valid characteristic embedding of future laws on the stated
finite-alphabet path space. Its state semantics are the predictive
equivalence relation already used in kernel ε-machines. Its exact causal
update is conditioning on the observed symbol and shifting the cylinder
index, which is the same class of predictive-state evolution studied by
kernel causal-state methods and HSE-PSRs. The candidate's particular cylinder
kernel is not asserted identical to the kernels used in those estimators;
the complete algorithms are not asserted equivalent. The Gaussian
kernelization is a standard Schoenberg transform and adds no distinct update
or learning objective.

The representation is countably infinite. For any finite cutoff m, the
even/odd parity pair on m+1 binary symbols gives identical states through
horizon m but different exact post-observation states. Thus K14 has no exact
finite-horizon closed update for unrestricted processes. It is rejected
before implementation. The derivation, parity proof, and complexity analysis
are recorded in `candidates/K14/DERIVATION.md`; P105 records the recurrence
trap. No test or experiment was run.

## Additional boundary: kernel scoring of output paths

The broader objective axis is also occupied. Path-space scoring rules based
on signature features, prequential scoring-rule training of generative
forecasters, and signature-kernel scores over full future paths have direct
primary-source precedents. The reviewed signature-kernel forecaster uses a
sliding observation window and a generative U-Net; its score is applied to
future output paths rather than a fixed-size causal hidden-state update.
This is direct objective/path-kernel overlap, not complete-model equivalence.
It rules out using only a signature-kernel path loss or prequential sequence
objective as a KSKBL originality claim. Any surviving candidate must
distinguish its causal state computation from these works and from the
recurrent-kernel and predictive-state prior art already listed here. Details
and equation-level scope are in `PREQUENTIAL_KERNEL_SCORE_SCREEN.md`.

## HSE-PSR equation-level follow-up

Boots, Gordon, and Gretton's HSE-PSR directly defines a predictive state as
the conditional embedding operator
`S(h_t) = C_(T_O,T_A|h_t) C_(T_A,T_A|h_t)^(-1)` (Eq. 17). It extends the
test embeddings using the current action and applies kernel Bayes' rule to
condition on the current observation (Eqs. 20–22). In the infinite-RKHS
Gram-matrix implementation, the state is represented by coefficients over
training histories; Eqs. 56–57 recursively update these coefficients and
the represented state. The source also describes finite, low-dimensional
RKHS realizations, so the sample-growing storage caveat applies to the
empirical infinite-RKHS representation, not universally to every variant.

This closes the generic claim “kernel-embedded predictive state with a
causal observation update” as a novelty argument. The paper's controlled
system setting and operator estimation are not asserted equivalent to a
general KSKBL next-token model. Its Gram support is sample-history lookup,
which differs from Transformer token-addressed KV retrieval and must be
reported separately. See `PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md` for
equations, scope, and comparison limits.

## K14 follow-up: exact base-kernel prior art

A separate search for the candidate's shared-prefix feature formula found
Hamzi and Hutter (2026, Eq. 16), which defines a native positive-semidefinite
prefix-tree kernel by summing \(2^{-|u|}\) over shared prefixes. This matches
K14's base cylinder-path kernel formula, except that K14 omits the empty
prefix (a constant-one term) and extends the sum to infinite paths. This is
exact component-level overlap, not full-model equivalence. It reinforces the
K14 rejection independently of the predictive-state overlap above. See
[the publisher article](https://www.mdpi.com/1099-4300/28/9/1005) and the
candidate record.

K14's inter-law distance is also the usual MMD under this prefix kernel:
\(\|\mu_h-\mu_{h'}\|^2=\operatorname{MMD}_{k_{\mathrm{cyl}}}^2(P_h,P_{h'})\).
The outer Gaussian is a standard radial kernel on that Hilbert embedding.
This follows the MMD identity in Gretton et al. (2012),
[official JMLR paper](https://jmlr.org/papers/v13/gretton12a.html); it is not
a new predictive-state or learning update.
