# K1 candidate review: predictive sufficiency under memory constraints

## Record

- Research date: 2026-12-04.
- Candidate family: K1, with hypotheses K1-A, K1-B, and K1-C.
- Status: Rejected as a KSKBL core proposal.
- Mathematical similarity: K1-A is substantially equivalent at the
  predictive-kernel-state principle to established Hilbert-space predictive
  state representations. K1-B restates predictive rate-distortion and the
  past-future information bottleneck. K1-C is the established predictive
  equivalence-class state.
- Human review: Pending.
- Related Git commit: unavailable; this checkout has no Git metadata.
- Source code provenance: the diagnostic in this directory was written for
  this audit. It does not implement or adapt a published model.
- Experiment: an exact finite-distribution counterexample was executed on
  CPU; it tests a claimed state-closure property, not model quality.

No K1 hypothesis is accepted as original. The notation below is an independent
derivation record, not a claim that these mathematical ideas are new.

## Failure inherited from K0

K0 was not rejected because it was too simple or because the code resembled a
paper. Its state update

    s_t = λ ⊙ s_(t-1) + x_t

is exactly a diagonal linear time-invariant state-space recurrence and a
rescaled simple exponential smoother. More decisively, it is the n = 1,
identity-input-map specialization of the String Kernel NN recurrent module of
Lei et al. (2017), including a learned constant-decay vector. Its tied-scalar
decay case also lies in the linear memory update of Liang et al. (2019).
These are equation-level and parameter-map relationships, not textual
similarities. The K0 code and tests only verify the rejected recurrence.

The root error was to treat a low-cost constraint as though it selected a new
mathematical mechanism. It did not. K1 therefore starts from the prediction
problem and information capacity, not from a modified decay formula.

## Research problem

At time \(t\), a predictor observes history \(H_t\) and must summarize whatever
part of that history is needed to predict a future block \(F_t\). Keeping all
of \(H_t\) is exact but its storage grows with sequence length. A fixed tensor
shape alone does not define a finite information budget: a real-valued scalar
can encode arbitrarily many discrete values under unrestricted precision and
discontinuous maps.

The mathematical problem is therefore not simply “find a state with H
coordinates.” It is to define a process class, a prediction loss, a state
capacity model (including precision or coding rate), and an update/read rule
that preserves enough predictive information under the stated resource
constraint.

### Hypotheses

1. Exact finite-horizon hypothesis: preserve the conditional law of a
   length-\(m\) future block.
2. Bounded-information hypothesis: minimize predictive risk subject to a
   limit on the information retained about history.
3. Exact all-horizon hypothesis: identify histories that induce the same
   law over every finite future block.

Each hypothesis below yields a well-defined object. The audit determines
whether that object supplies a new computation mechanism.

## Working mathematical definitions

Let \(X_t\) be an observation on a measurable space and
\(\mathcal{F}_t=\sigma(X_1,\ldots,X_t)\). A history-conditioned predictor is
the regular conditional law of future observations given \(\mathcal{F}_t\).
For deterministic sequences, the corresponding requirement is that outputs
depend only on the prefix.

For a measurable future-block space \(\mathcal{X}^m\), let \(k_m\) be a
positive-definite kernel with feature map \(\phi_m\). Given conditional law
\(Q_{h}^{(m)}=\mathcal{L}(X_{t+1:t+m}\mid H_t=h)\), define

    μ_h^(m) = E[φ_m(X_(t+1:t+m)) | H_t = h].

The expectation is assumed Bochner integrable. If \(k_m\) is characteristic
over the relevant conditional laws, the embedding is injective on those laws.

## K1-A: characteristic-kernel embedding of a finite future

### Derivation from the stated property

The target property is equality of all predictions for the next \(m\)
observations. For a characteristic kernel, an RKHS mean embedding is an
injective representation of a probability law. Thus the conditional mean map
\(μ_h^{(m)}\) preserves exactly the length-\(m\) future law:

    μ_h^(m) = μ_(h')^(m)
        iff Q_h^(m) = Q_(h')^(m).

The forward direction follows from characteristicness. The reverse direction
follows because equal probability laws have equal expectations of every
integrable feature map. This proves finite-horizon predictive sufficiency
under the stated assumptions; it does not prove sufficiency for longer
horizons.

### Counterexample to a closed update from this state alone

Consider one finite-alphabet process in which the first observed symbol is a
context marker \(C\in\{0,1\}\). Conditional on \(C=0\), the next two binary
observations are equal and each pair 00 or 11 has probability \(1/2\).
Conditional on \(C=1\), they are opposite and each pair 01 or 10 has
probability \(1/2\). At the two histories \(C=0\) and \(C=1\), the next
observation has the same marginal law. In row-major order, the pair laws are

    Q_0 = [[1/2, 0], [0, 1/2]]
    Q_1 = [[0, 1/2], [1/2, 0]].

Both have the same first-symbol marginal \((1/2, 1/2)\). On the binary
alphabet, the delta kernel \(k(a,b)=1[a=b]\) is positive definite and
characteristic; its mean embedding is exactly that probability vector.
Therefore both histories have the same one-step predictive embedding
\(μ^{(1)}=(1/2,1/2)\).

After observing the same first symbol 0, the conditional second-symbol laws
are respectively \((1,0)\) and \((0,1)\). A deterministic update map whose
only inputs are \((μ^{(1)}, X_{t+1})\) receives identical inputs in the two
contexts and must return the same next state. That next state cannot be
sufficient for both different continuation laws. A randomized update also
cannot solve this: conditioned on the same state and observation, its output
law is the same in both contexts.

This counterexample establishes a precise limitation: a marginal embedding
of one future block is not, in general, closed under observation-conditioned
state update. A valid recursive state needs additional joint or conditional
information, or a restricted process assumption.

The executable construction is in
research/candidates/K1/finite_horizon_counterexample.py. The tests in
tests/test_k1_finite_horizon_counterexample.py check exact normalization,
embedding equality, and the continuation mismatch. The run on 2026-12-04
passed five tests on CPU. This verifies the finite counterexample only.

### Adversarial prior-art comparison

The representation principle is already present in predictive state
representations (PSRs): state is a set of predictions of future observable
tests. Kernel embeddings extend that representation to continuous spaces.
Boots, Gordon, and Gretton define a Hilbert-space embedded PSR state as a
conditional embedding operator from future observation tests to future action
tests. They use kernel Bayes' rule for state filtering. Downey et al. define
PSR states as conditional expectations of future-observation features and
give both a kernel-embedding PSR update and a bilinear neural update.

Fukumizu et al. (2013) derive the kernel Bayes update for posterior mean
embeddings and apply it to nonparametric state-space filtering; Xu et al.
(2022) give an importance-weighted KBR estimator and recursive Kernel Bayes
Filter. These are concrete latent-Markov filtering examples, not a general
closure rule for K1's unrestricted future marginal. See P198 and
`KERNEL_BAYES_FILTER_PRIOR_ART_SCREEN.md`.

The present finite-horizon mean map is a restricted representation of the
same predictive-law object. It does not supply a new update rule. Replacing
the full conditional operator with a feature vector is a restriction, not a
new principle. Adding a finite feature approximation would introduce an
additional approximation choice but would not resolve this overlap.

### Exact restricted mapping to HSE-PSR

The state-level relationship is exact under a precise specialization. Treat
an uncontrolled process as a controlled one with singleton action
\(a_*\), set \(\phi_A(a_*)=1\), and choose the HSE-PSR observation test to be
the same length-\(m\) future block with the same feature map \(\phi_m\).
Then its population conditional covariance operators satisfy

    C_(Y,A|h) = E[φ_m(Y) ⊗ 1 | H=h]
    C_(A,A|h) = E[1 ⊗ 1 | H=h] = 1.

Consequently, evaluating the HSE-PSR state operator on the only action
feature gives

    W_(Y|A,h) 1
      = C_(Y,A|h) C_(A,A|h)^(-1) 1
      = E[φ_m(Y) | H=h]
      = μ_h^(m).

This is a restricted representation-level equivalence, not full algorithm
equivalence. HSE-PSR additionally learns test-extension operators and applies
kernel Bayes' rule to update the state after each observed action and
outcome. K1-A supplies only the marginal finite-block embedding, which the
counterexample above shows is not recursively closed in general. The identity
is for population operators; regularized empirical estimators need not be
exactly equal. The derivation and source equations are recorded in
`../../PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md`.

**Decision for K1-A:** Rejected as an original KSKBL mechanism. The
state is an exact restricted specialization of the HSE-PSR representation
under the conditions above, and the proposed marginal state is not
recursively closed in general. This does not establish complete-algorithm
equivalence.

## K1-B: bounded-memory predictive compression

### Derivation from the resource constraint

Let \(H\) denote the past, \(F\) a discrete future target with finite
conditional entropies, and \(Z\) a learned code computed from \(H\), so
\(Z-H-F\) is a Markov chain. Under optimal log-loss prediction from \(Z\),
the expected loss is \(H(F\mid Z)\). The loss using the full history is
\(H(F\mid H)\). The excess predictive loss is

    H(F | Z) - H(F | H) = I(H; F | Z).

This follows from the Markov condition \(I(Z;F\mid H)=0\). A rate measure for
the code is \(I(H;Z)\), measured in the chosen information unit. A
bounded-memory formulation is therefore

    minimize_Z I(H; F | Z)
    subject to I(H; Z) <= R and Z - H - F.

Equivalently, for a Lagrange multiplier β, it minimizes

    I(H; F | Z) + β I(H; Z),

or maximizes \(I(Z;F)-βI(H;Z)\) up to a constant independent of \(Z\).

If an implementation also requires a streaming transition, it needs an
additional constraint \(Z_{t+1}=U(Z_t,X_{t+1})\), with an explicit state
precision or coding model. The static information objective alone does not
derive \(U\).

### Adversarial prior-art comparison

The objective is the established predictive rate-distortion (PRD) / past-future
information bottleneck objective. Still's 2014 paper explicitly treats
predictive inference as lossy compression of the past under predictive
information, and also develops recursive schemes. Hahn and Futrell's 2019
Neural PRD estimates this trade-off from sequence data using neural encoders
and predictors. In the zero-distortion limit, the relation to causal states
is also established.

The objective identity can be written directly. Since \(Z-H-F\) is a
Markov chain, \(I(Z;F\mid H)=0\), and the chain rule gives

    I(H; F | Z) = I(H; F) - I(Z; F).

Therefore minimizing \(I(H;F\mid Z)+\beta I(H;Z)\) is equivalent, up to the
constant \(I(H;F)\), to maximizing \(I(Z;F)-\beta I(H;Z)\). This is the
predictive rate-distortion / information-bottleneck objective used by NPRD
under a matching finite-block target. It is an objective equivalence, not
equivalence of the recurrent models or sequence-state update rules.

The objective is therefore not a new KSKBL contribution. Constraining an
already-known objective to use a streaming neural state may be an engineering
problem, but no distinct update, invariant, or guarantee has been derived
here. Mutual information is also not interchangeable with a hard
device-independent byte, FLOP, or latency budget.

**Decision for K1-B:** Rejected as an originality claim. Any follow-up must
identify a new, rigorously defined resource model or a new algorithmic
solution with a theorem or falsifiable property not supplied by PRD, the
recursive past-future information bottleneck, or existing predictive-state
learning. As written, the objective also contains no kernel operator, so it
does not independently satisfy the project-specific Kernel-Based definition.

## K1-C: all-horizon predictive equivalence

Define two histories \(h\) and \(h'\) as predictively equivalent when, for
every finite horizon \(r\) and measurable event \(A\subseteq\mathcal{X}^r\),

    P(X_(t+1:t+r) ∈ A | H_t = h)
      = P(X_(t+1:t+r) ∈ A | H_t = h').

The equivalence class \([h]\) preserves every finite-horizon prediction.
Any deterministic sufficient statistic must not merge histories with
different future laws, so its partition refines this predictive equivalence
partition. The quotient is therefore the coarsest exact predictive
representation, up to probability-zero and regular-conditional versions.
Under standard support conditions, appending an observed symbol induces a
well-defined quotient transition almost surely.

This is the established predictive-state / causal-state construction, not a
new learning mechanism. The quotient may have infinitely many states. A
finite number of real coordinates is not by itself a finite information or
computation bound; finite precision, stability, and allowed transition/readout
classes must be part of any resource theorem.

**Decision for K1-C:** Rejected as a new representation. Retain it as a
baseline definition of exact predictive sufficiency.

## Mathematical distinguishability and complexity

| Claim tested | Result |
| --- | --- |
| K1-A distinguishes all length-\(m\) conditional future laws | True only when the chosen kernel is characteristic on the stated law family and the embedding exists. |
| K1-A preserves every future horizon | False in general; a fixed finite-block marginal need not determine continuation. |
| K1-A has a closed update from its embedding and the new token | False for the unrestricted process class; the exact two-context counterexample above gives identical state/input and different correct continuations. |
| K1-B supplies a new objective | False; its information objective is predictive rate-distortion / past-future information bottleneck. |
| K1-C gives a novel state representation | False; it is predictive equivalence / causal states / PSR-style sufficiency. |
| K1 has proven linear compute or fixed bounded memory | No. No K1 core operator was defined. |

For reference, a sample-based RKHS embedding commonly stores coefficients
over training examples, so state size can scale with sample count. Finite
features cap coordinate count but only approximate the kernel and do not
establish a recursive predictive update. No K1 forward, backward, training,
inference, parameter, or activation-memory complexity is claimed.

## Prior-art sources inspected

1. Michael L. Littman, Richard S. Sutton, and Satinder Singh. 2001.
   [Predictive Representations of State](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html).
   NeurIPS 14. State is represented by action-conditional predictions of
   future observations. The proceedings abstract and paper were inspected.
2. Le Song, Jonathan Huang, Alex Smola, and Kenji Fukumizu. 2009.
   [Hilbert Space Embeddings of Conditional Distributions with Applications
   to Dynamical Systems](https://icml.cc/2009/papers/538.pdf). ICML, pages
   961–968. Defines conditional embedding operators, including
   \(W_{Y\mid X}=C_{YX}C_{XX}^{-1}\), and demonstrates a dynamical-system
   belief state. The primary PDF was inspected.
3. Cosma Rohilla Shalizi and James P. Crutchfield. 2001.
   [Computational Mechanics: Pattern and Prediction, Structure and
   Simplicity](https://doi.org/10.1023/A:1010388907793). Journal of
   Statistical Physics 104, 817–879. Defines causal states and establishes
   minimal predictive representation properties. The primary record and
   paper abstract were inspected; a full-text audit remains open.
4. Byron Boots, Geoffrey Gordon, and Arthur Gretton. 2013.
   [Hilbert Space Embeddings of Predictive State
   Representations](https://proceedings.mlr.press/r11/boots13a.html). UAI,
   PMLR R11, 45–54. Represents PSR state as conditional RKHS embedding
   operators and updates using kernel Bayes' rule. The primary PDF and PMLR
   record were inspected.
5. Kenji Fukumizu, Le Song, and Arthur Gretton. 2013. [Kernel Bayes' Rule:
   Bayesian Inference with Positive Definite
   Kernels](https://www.jmlr.org/papers/v14/fukumizu13a.html). JMLR 14(82),
   3753–3783. Derives posterior mean embeddings and applies them to
   nonparametric state-space filtering. The primary JMLR paper was inspected
   for P198.
6. Liyuan Xu, Yutian Chen, Arnaud Doucet, and Arthur Gretton. 2022.
   [Importance Weighted Kernel Bayes'
   Rule](https://proceedings.mlr.press/v162/xu22a.html). ICML, PMLR 162,
   24524–24538. Gives an importance-weighted KBR estimator and a recursive
   kernel Bayes filter for latent-state sequence inference. The official
   proceedings page and primary PDF were inspected for P198.
7. Carlton Downey, Ahmed Hefny, Boyue Li, Byron Boots, and Geoffrey Gordon.
   2017. [Predictive State Recurrent Neural
   Networks](https://proceedings.neurips.cc/paper_files/paper/2017/hash/2bb0502c80b7432eee4c5847a5fd077b-Abstract.html).
   NeurIPS 30. Defines feature expectations of future observations as
   predictive states, kernel-embedding PSR filtering, and bilinear recurrent
   updates. The primary full text was inspected.
8. Susanne Still. 2014. [Information Bottleneck Approach to Predictive
   Inference](https://doi.org/10.3390/e16020968). Entropy 16(2), 968–989.
   Derives predictive compression under an information bottleneck objective
   and discusses recursive predictive filtering. The publisher full text
   was inspected.
9. Michael Hahn and Richard Futrell. 2019. [Estimating Predictive
   Rate–Distortion Curves via Neural Variational
   Inference](https://doi.org/10.3390/e21070640). Entropy 21(7), 640.
   Defines the past-future PRD objective and estimates its trade-off with
   neural encoders and predictors. The publisher full text was inspected.
10. Ambrus Tamás and Balázs Csanád Csáji. 2024. [Recursive Estimation of
    Conditional Kernel Mean
    Embeddings](https://www.jmlr.org/papers/v25/23-0168.html). JMLR 25(264),
    1–35. Gives a recursive estimator for the conditional mean map with
    consistency results. Its publisher record and relevant estimator section
    were inspected. It is adjacent prior art; no identity to K1 is claimed.
11. Shlomo Marzen and James P. Crutchfield. 2016. [Predictive
    Rate-Distortion for Infinite-Order Markov
    Processes](https://doi.org/10.1007/s10955-016-1520-1). Journal of
    Statistical Physics 163, 1312–1338. Relates PRD to forward- and
    reverse-time causal states. The publisher abstract was inspected; full
    text access was not available in this pass.

## Unresolved questions and next research constraints

- Choose a concrete process class and task before defining any future
  hypothesis.
- Specify state capacity in bits or a bounded-precision/stability model;
  hidden width alone is insufficient.
- Separate predictive sufficiency from the algorithm that learns or updates
  a sufficient representation.
- Search for a kernel role beyond representing conditional future laws,
  recursive conditional embeddings, and predictive rate-distortion.
- Require a distinguishing theorem, exact counterexample, or falsifiable
  capability against the closest prior art before coding a candidate core.
- Continue primary-source searches across aliases and adjacent fields; the
  current search is targeted and cannot establish global originality.

## Supplemental prior-art search: 2026-12-04

Two additional primary preprints sharpen the K1 assessment.

Nicolas Brodu and James P. Crutchfield's *Discovering Causal Structure with
Reproducing-Kernel Hilbert Space ε-Machines* explicitly combines predictive
equivalence classes of histories with RKHS inference. It estimates causal
states and their evolution and uses an RKHS map to predict in the observation
space. This is direct conceptual overlap with combining K1-C's causal-state
quotient and a kernel representation. It is not the same model as K1-A's
fixed-horizon feature mean, and it does not make the complete KSKBL proposal
identical to that paper. The current arXiv text identifies the authors and
the original 2020 submission; its displayed manuscript is dated March 22,
2026. It remains a preprint in this audit.

Yi Wang and Linglong Dai's 2026 preprint *From Source Reconstruction to
Predictive State Preservation* defines the conditional law of a specified
future as the sufficient and minimal state for that fixed prediction target.
It also states that a fixed-horizon state may not support recursive updates
when the target window shifts, while the full-future state can be recursively
closed. Under log loss, it derives predictive loss as conditional mutual
information. This overlaps with K1-A's target object, its non-closure issue,
and K1-B's information identity. The paper's communication and rate-distortion
framework is not a kernel-based sequence-learning architecture; the overlap
is at the mathematical formulation level. It is an arXiv preprint and was
not independently reproduced.

These sources strengthen the rejection of K1 as an originality claim. They
do not establish a global-equivalence result for every possible KSKBL design.
The exact finite-horizon counterexample in this record remains a local
mathematical witness, not a claim that the general non-closure phenomenon is
new.

Sources:

1. Brodu and Crutchfield, [Discovering Causal Structure with
   Reproducing-Kernel Hilbert Space ε-Machines](https://arxiv.org/abs/2011.14821).
2. Wang and Dai, [From Source Reconstruction to Predictive State
   Preservation](https://arxiv.org/abs/2609.01131).
