# KSKBL Phase 0 research note (archived)

> Historical record. This document preserves the early diagnostic report and
> its later prior-art additions. Its original phase snapshot is superseded by
> the current [research whitepaper](../docs/WHITEPAPER.md) and
> [phase status](PHASE_STATUS.md). Keep this archive for provenance; do not
> use it as the current project summary.

Developed by Isvik-Team
Date: 2026-12-04
Status: Working research note; not a publication submission

## Executive summary

This note records the first KSKBL research and verification work. The project
seeks a causal sequence model with fixed-size recurrent state and low sequence
interaction cost. These are objectives, not established properties of a KSKBL
architecture.

The first minimal candidate, K0, applies a learned element-wise decay to a
running state and adds the current input. The recurrence is exactly a
first-order diagonal linear time-invariant state-space model. Its normalized,
uniform-decay boundary is the cumulative average used by the Average Attention
Network. K0 was therefore rejected as a KSKBL core. It remains as a small
PyTorch diagnostic for checking causality, state passing, gradients, and
experiment recording.

No candidate has passed originality review. A one-seed synthetic task shows
that this diagnostic can learn a simple one-step memory relation. It does not
establish broad learning ability, efficiency, or advantage over other models.

A subsequent mathematical review examined predictive-kernel states,
information-constrained predictive compression, and exact predictive
equivalence classes. These directions overlap established HSE-PSR/PSRNN,
predictive rate-distortion, and causal-state work. The finite-horizon marginal
kernel embedding also lacks a closed update for general processes. The
hypotheses were rejected as KSKBL core candidates; an exact finite-distribution
counterexample and source comparisons are recorded in
research/candidates/K1/DERIVATION.md and research/PRIOR_ART.md.

## Problem and design constraints

Given an input sequence x₁, ..., xₙ, compute a causal output yₜ that depends
only on inputs through position t. The intended research constraints include
fixed-size history state, streaming and chunked execution, automatic
differentiation, and linear sequence-interaction work.

The project also seeks parallel training, low memory traffic, and useful
learning capacity. Those goals require separate mathematical and empirical
evidence. A recurrence with linear arithmetic work does not by itself imply
fast execution or effective memory.

## Prior-art context

The initial search focused on mechanisms closest to fixed-state aggregation.
The Average Attention Network defines a causal cumulative average over prior
representations and adds a gating layer. Linear Transformers show how
kernelized attention can be represented by recurrent sufficient statistics.
Structured State Space Models establish a broad recurrence/convolution
framework. RetNet, RWKV, Mamba, Gated Linear Attention, Mamba-2, DeltaNet, and
Gated Delta Networks add other forms of retention, selection, or memory
updates. These families make variable naming or a simple parameter reduction
insufficient evidence of a distinct contribution.

The targeted source review and candidate-by-candidate comparisons are in
research/PRIOR_ART.md. The review includes sequence-kernel-derived recurrence,
Recurrent Kernel Networks, and the November 2026 Kernel Ridge Attention
preprint, in addition to established attention and state-space families. The
search remains incomplete and does not establish global novelty. The KRA
preprint's experimental claims have not been independently reproduced.

Other recent results narrow nearby claims. Liu et al. (2026) give a
constant-memory linear-attention state whose exact read expands to
query-to-historical-key retrieval; it therefore does not meet KSKBL's strict
Keyless definition. Mandal and Gottwald (2025) fit data-informed random
features and ridge readouts for complete-state Markov dynamics, equivalent
to finite-feature kernel ridge regression over those states. Their repeated
one-step predictor does not define a separate history-state update
for arbitrary input sequences; it is close prior art for that restricted
Markov-state task. This scope distinction does not reject its forecasting
method. Neither source's reported experiments were reproduced here. See
`research/CONSTANT_MEMORY_LINEAR_ATTENTION_SCREEN.md` and
`research/HIT_AND_RUN_RANDOM_FEATURE_MAP_PRIOR_ART_SCREEN.md`.

Kernel Kalman filtering, RKHS dynamical models, and kernel analog forecasting
also predate KSKBL. They establish kernel-feature state filtering, kernelized
causal dynamics, and delay-window kernel prediction, respectively. Streaming
KAF further shows how random Fourier features and finite covariance
statistics can produce a forecast model whose inference cost is independent
of training-set size when its approximation dimensions are fixed. These
methods differ from a general learned recurrent sequence architecture in
their objectives, kernel domains, and state contracts. Compare the full
update, readout, learning rule, and inference-time memory. See the screens in
`research/KERNEL_KALMAN_FILTER_2003_SCREEN.md`,
`research/KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md`,
`research/KERNEL_ANALOG_FORECAST_PRIOR_ART_SCREEN.md`, and
`research/STREAMING_KERNEL_ANALOG_FORECAST_SCREEN.md`.
SPARE (Wan et al., 2026) provides adjacent prior art for low-rank compression
of recurrent states, including Mamba-2 states that do not use token-addressed
retrieval. It is a post-training state-compression method, not a
sequence-kernel learner. Its reported experiments have not been reproduced;
see `research/SPARE_PRIOR_ART_SCREEN.md`.

Inui et al. (2026) apply a kernel mean embedding to the empirical occupation
measure of oscillatory recurrent hidden states and classify complete
sequences with a linear readout. Gaussian random Fourier features provide a
finite representation. This is prior art for kernelized recurrent-trajectory
readouts and phase-shift robustness; it does not specify a causal next-token
state transition. The occupation embedding is invariant to reordering the
hidden-state list, even though the recurrent dynamics may encode input order.
The official short conference paper was inspected, but its experiments were
not reproduced.

Yun et al. (2026) use order-specific homogeneous polynomial-kernel sections
at learnable centers to parameterize truncated Volterra filters in
convolutional image and video models. This is direct prior art for compact
learned-center higher-order kernel atoms. The paper does not define a causal
prefix-state update or sequence kernel over histories; it is component-level
overlap, not complete-model equivalence to KSKBL. The arXiv equations were
inspected, but results were not reproduced.

Other prior work approaches sequence learning through recurrent kernel
machines. Liang et al. derive a fixed-decay memory update in the linear-kernel
case and obtain an LSTM-like model with input-dependent gates. Under tied
decay and a restricted input map, K0 falls within the linear update's
subfamily. Recurrent kernel networks derive sequence features from substring
kernels, while GP-LSTM kernels encode recurrent-network inductive biases.
These results do not make the complete models identical to K0, but they rule
out treating kernel-derived recurrent memory as a new general principle.
([Liang et al., 2019](https://papers.nips.cc/paper_files/paper/2019/file/7e9e346dc5fd268b49bf418523af8679-Paper.pdf),
[Chen et al., 2019](https://proceedings.neurips.cc/paper_files/paper/2019/hash/d60743aab4b625940d39b3b51c3c6a78-Abstract.html),
[Al-Shedivat et al., 2017](https://www.jmlr.org/papers/v18/16-498.html))

Adjacent work derives recurrent memory from kernel interpolation and studies
temporal latent dynamics in restricted kernel machines. Parallel diagonal to
dense recurrence has also been studied through fixed-point RNNs. These papers
do not establish an equivalence with K0, but they constrain future claims
about kernel-based memory or parallel recurrent computation.
([Iatropoulos et al., 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/e55d081280e79e714debf2902e18eb69-Abstract-Conference.html),
[Pandey et al., 2022](https://www.esann.org/sites/default/files/proceedings/2022/ES2022-120.pdf),
[Movahedi et al., 2025](https://openreview.net/forum?id=KT8y9pFgJE))

Recent adjacent work further narrows the design space. Lattice derives
orthogonal, state-dependent memory-slot writes from online cache compression.
OHSVGP updates kernel matrices through HiPPO-based recurrent inducing memory.
SelectLTI places input-dependent modulators around a fixed LTI state-space
operator, and MaRK conditions state-space operator parameters from context.
These methods address different objectives and are not claimed to be
equivalent to K0. They do mean that orthogonal writes, recurrent kernel
statistics, simple gates around LTI recurrences, or context-conditioned SSM
operators need direct mathematical comparison before any novelty claim.
([Karami et al., 2025](https://arxiv.org/abs/2504.05646),
[Chen et al., 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c402501846f9fe03e2cac015b3f0e6b1-Abstract-Conference.html),
[Gwak et al., 2026](https://openreview.net/pdf?id=sUzfGWAzOy),
[Omer et al., 2026](https://arxiv.org/abs/2610.09092))

In its temporal online setting, OHSVGP also meets the project's broad
operational Keyless, Sequence, Kernel-Based, and Learning predicates by
equation-level inference. It is direct prior art for that broad category,
although its model is an online variational Gaussian process rather than
the target deterministic neural architecture. This model-class distinction
does not erase the shared recurrent kernel-functional mechanism. The GP
kernel acts on process inputs; explicit causal HiPPO functionals of latent
history and their kernel covariances drive posterior updates and prediction.
The paper does not define a pairwise kernel over observed complete histories
or an arbitrary observed-prefix feature lift. This scopes the formalization
without erasing the broad prior-art overlap. Its dense
variational covariance requires \(O(M^2)\) retained storage for \(M\)
inducing variables. In the [arXiv v4 full text](https://arxiv.org/abs/2502.08736),
Appendix E Algorithm 2 also appears to omit inverse factors required by the
main-text Gaussian transport definition; the released implementation has
not been checked, so this is recorded as a printed-equation inconsistency.

The term keyless also has direct prior art. Keyless Attention replaces the key
projection with a learned value-space routing map but retains query-conditioned
pairwise softmax attention. Interdomain Attention combines kernel query/key
features with SSM-compressed memory and query-conditioned retrieval. Neither is
the K0 recurrence, but both constrain future claims about key removal or
kernel-feature recurrent memory. MemSizer uses compact sequence projections
and parametric memory keys; Contextual Priority Attention uses global-context
token scoring followed by sparse aggregation. These models solve different
problems, and their reported results have not been independently reproduced
here. ([Gao and Xu, 2026](https://arxiv.org/abs/2606.21848),
[Kiyohara et al., 2026](https://arxiv.org/abs/2605.24330),
[Zhang and Cai, 2022](https://aclanthology.org/2022.emnlp-main.24/),
[Ben Khaled and Monticolo, 2026](https://doi.org/10.1038/s41598-025-32639-x))

HiPPO Functional Memory (2026 preprint) adds adjacent prior art for
kernel-smoothed Legendre functionals, a Gram-corrected finite-rank history
representation, and coordinate-based RKHS reads. Its complete encoder still
uses query-key self-attention before the functional write. The published
operator processes a supplied observation support; the inspected equations
do not give an exact append recurrence for its support-dependent
normalization. The functional-memory operator itself uses coordinate-based
reads rather than token-address retrieval and is direct mechanism-level prior
art for a kernel-dependent Keyless history operator. The full encoder also
uses query-key self-attention; this is not complete-model equivalence to
KSKBL. ([Guo and Feng, 2026](https://arxiv.org/abs/2611.28465))

Memory-weighted path signatures are an especially close boundary for the
intended KSKBL core. The exponentially weighted signature (EWS) defines a
learnable causal tensor feature with a matrix generator, causal clock,
ordered higher levels, a PSD kernel-equivalent feature readout, and an
associative scan. The Volterra signature defines kernel-weighted ordered
path interactions and a positive-semidefinite path kernel. They are not
asserted equivalent to an unspecified complete KSKBL learner, but a new
candidate cannot claim novelty from those mechanisms alone. The two feature
families coincide at depth one for matching exponential weighting and differ
at higher levels. See the equation-level screens in
research/EWS_PRIOR_ART_SCREEN.md and
research/VOLTERRA_SIGNATURE_PRIOR_ART_SCREEN.md.

Kernel state-space (KSS) models provide another direct family-level
precedent ([Siyahjani et al., 2014](https://doi.org/10.1109/ICME.2014.6890330);
[Motiian et al., 2017](https://doi.org/10.1109/TCSVT.2016.2606998)). They
combine a finite-dimensional latent linear recurrence with
an RKHS-valued observation model, use kernel PCA and recursive updates for
online estimation, and apply a Binet–Cauchy construction to compare modeled
trajectories. The 2017 formulation also derives kernel parity-space residuals
for online segmentation. This is not a Transformer with its Key projection
removed. It rules out broad novelty claims based only on a fixed causal state,
an RKHS observation map, and no token-addressed history retrieval. The
published human-interaction recognition system is not claimed to be
equivalent to an unspecified KSKBL learner. The observation kernel and the
separate kernel over KSS models have different domains. See
research/KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md.

Kernel Dynamical Modeling (Ralaivola and d'Alché-Buc, NIPS 2003) is earlier
prior art for nonlinear time-series prediction through affine dynamics in an
RKHS observation feature space, followed by a learned preimage regressor.
This blocks broad novelty claims for causal prediction from a kernel feature
state. Its finite-sample basis and fixed-delay/vector domain do not establish
complete-model equivalence to a general KSKBL architecture. See
research/KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md.

Exact realization of linear discrete history analyses is another relevant
boundary. Zhou et al. characterize when a prescribed history projection is
closed under transport, derive minimum linear state augmentations on finite
horizons, and give a Meixner specialization with an \(O(N)\) per-input
update. The result does not define a positive-definite kernel or a learning
objective, so it is prior art for state realization rather than a complete
KSKBL learner. Its order-one update is a rescaled exponential smoother; its
coordinate condition number increases with state order. See
research/DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md.

Automata-based string sequence kernels are also established. Bellaouar et
al. (2017, 2021) report subsequence features represented with weighted
automata and pairwise string-kernel evaluation through automata intersections.
The 2021 article formalizes and generalizes the earlier conference framework.
The publisher abstracts do not establish a fixed-width causal prediction
state, and the full equations were unavailable for this review. See
research/WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md.

## K0 mathematical diagnostic

Let B be batch size, N sequence length, D input and output width, H state
width, and L the number of stacked diagnostic layers. The implemented
candidate has no input or output projections, so H = D. For each batch item,
the state sₜ is in Rᴴ and the input xₜ is in Rᴰ. A learned vector ρ defines
λ = sigmoid(ρ), with λ in (0, 1)ᴴ.

For each position t:

    sₜ = λ ⊙ sₜ₋₁ + xₜ
    yₜ = sₜ

The initial state is zero for a new sequence. A caller may pass the final
state of a preceding chunk. With a zero initial state, unrolling gives:

    yₜ = Σⱼ₌₁ᵗ diag(λ)ᵗ⁻ʲ xⱼ

This is the impulse response of a diagonal linear time-invariant state-space
model. In the conventional notation

    sₜ = A sₜ₋₁ + B xₜ
    yₜ = C sₜ + D xₜ

choose A = diag(λ), B = I, C = I, and D = 0. The resulting equations are
identical to K0. This exact relation is the primary reason K0 was rejected.

K0 is also a per-channel rescaling of simple exponential smoothing. Let
α = 1 − λ and mₜ = α ⊙ sₜ. Then mₜ = α ⊙ xₜ + λ ⊙ mₜ₋₁, the classical
first-order exponential smoothing update. Because α is nonzero for the
implemented λ range, the state and output rescaling is invertible. Diagonal
linear recurrent models and state-space filters provide additional direct
prior art for this mechanism.

Lei et al. (2017) also derive a String Kernel NN with first-order state
c₁[t] = λ c₁[t−1] + W⁽¹⁾xₜ. For n = 1, W⁽¹⁾ = I, identity activation, and
a learned constant-decay vector, this matches K0 exactly. The
full String Kernel NN includes higher-order n-gram states and is not identical
to K0.

If the decay is set to one and the cumulative sum is divided by t, the
aggregation becomes a causal uniform average. This is a boundary variant:
the implemented sigmoid parameterization keeps λ strictly below one in real
arithmetic. The Average Attention Network uses a cumulative average and a
separate gating layer; K0 does not reproduce that full architecture.

### Causality and chunking

The recurrence is causal because yₜ depends only on sₜ₋₁ and xₜ. Splitting a
sequence into chunks preserves the result when the final state of one chunk
initializes the next. Resetting the state to zero starts an independent
sequence.

Each step is an affine map fₜ(s) = aₜ ⊙ s + bₜ. Composition is associative:

    (a₂, b₂) after (a₁, b₁)
      = (a₂ ⊙ a₁, a₂ ⊙ b₁ + b₂)

This permits an associative scan in principle. The checked implementation is
a serial PyTorch reference and does not implement or benchmark a parallel
scan.

### Complexity

The following costs cover the recurrence without projections. For this
candidate H = D.

| Quantity | Cost |
| --- | --- |
| Forward sequence interaction | O(LBNH) |
| Backward sequence interaction | O(LBNH) |
| Training forward and backward | O(LBNH) |
| Full-sequence prefill | O(LBNH) |
| One-token inference | O(LBH) |
| Recurrent state across layers | O(BLH) |
| Decay parameters | O(LH) |
| Final sequence output | O(BND) |
| Eager training activations | O(LBN(H + D)) |

These expressions separate sequence interactions from projections. A dense
D-to-H input projection and H-to-D output projection would add
O(LBNDH + LBNHD) work and O(LDH + LHD) parameters. K0 has no such projections.
The expressions describe arithmetic and tensor sizes, not measured latency.

## Implementation and verification

The implementation is in kskbl/candidates/constant_decay.py. It uses native
PyTorch and provides full-sequence, one-token, and chunk interfaces with an
explicit recurrent state. It is marked as a diagnostic candidate, not an
accepted KSKBL core.

Forty-three CPU test cases passed. They check explicit recurrence results across
dimensions and floating-point types, causality under future-input perturbation,
equivalence of full, step, and chunk execution from zero and nonzero states,
the simple-exponential-smoothing state rescaling identity, arbitrary chunk
boundaries, matching full and chunked gradients, channel independence, empty
chunks, state reset, batch independence, non-contiguous inputs, finite
long-sequence accumulation, zero and single-token inputs, parameter save/load,
input and parameter gradients, and invalid shapes, devices, dtypes, sizes, and
decay values. CPU float16, bfloat16, float32, and float64 recurrence behavior
was exercised. This does not establish mixed-precision training or
performance. Pyink left eight Python files unchanged, Pylint reported 10.00/10,
Mypy found no issues in eight source files, and pip check found no broken
requirements. PyTorch emitted a warning because NumPy was not installed; the
implementation does not use NumPy.

## Synthetic learning check

A small probe used the recurrence to predict the preceding scalar in
independent Gaussian sequences. The training set contained 128 sequences and
the held-out set contained 32 sequences; each sequence had length 64. Adam
trained three parameters for 160 steps using seed 20261204.

The learned decay was 0.17546. Held-out mean squared error was 0.030084,
compared with 0.997337 for a zero predictor. Training took approximately
0.23 seconds on the tested CPU, but this timing is not a latency benchmark.
This result only checks that gradients can tune a simple memory timescale on
this task. It is not evidence of general sequence-learning ability or
architectural advantage. The raw record is results/lag_one_cpu.json.

## Environment and reproducibility

The run used Windows 11, build 26200, Python 3.14.7, and PyTorch 2.15.0+cpu.
The CPU was an Intel Core Ultra 7 270K Plus with AVX2 and 24 logical
processors. Windows reported 47.4 GiB of physical memory, Intel Graphics, and
an NVIDIA GeForce RTX 5080. The experiment used CPU only. CUDA and XPU were
unavailable in the installed CPU-only PyTorch build; accelerator execution
was not tested.

The repository was not initialized as a Git repository, so the experiment
has no commit ID. No repository license was present or selected. No
third-party source code, figures, datasets, weights, or benchmark results were
copied into this work. Dependency versions and license metadata are recorded
in THIRD_PARTY_NOTICES.md and research/third_party_inventory.json.

## Limitations and research status

K0 is not an original KSKBL mechanism and must not be presented as one. Its
state is a restricted linear recurrence; the reference loop is not a
parallel-scan implementation. The learning check uses one seed and one
univariate synthetic task. No architecture comparison, performance benchmark,
long-range retrieval study, mixed-precision check, or accelerator run was
performed.

The prior-art audit is targeted, not exhaustive. Human review by the project
owner is pending. The complete derivation, similarity assessment, source
provenance, and AI-use record are maintained in research/candidates/K0/,
research/SIMILARITY_AUDIT.md, research/PROVENANCE.md, and research/AI_USAGE.md.

## Next research gate

A new candidate should begin with a concrete causal sequence task and explicit
state, compute, and learning requirements. Its mathematical mechanism must be
derived from those requirements and compared with the recurrent, state-space,
attention, and fixed-state aggregation families before it is treated as a
KSKBL candidate. If that comparison finds no substantive distinction, the
candidate should be rejected or retained only as a named baseline.

## Conclusion

Phase 0 established the research-integrity records, environment metadata,
style configuration, and a reproducible CPU diagnostic. The first concrete
candidate was rejected after its mathematical relationship to established
state-space and average-aggregation mechanisms was made explicit. The project
remains in research and development, with no accepted core algorithm and no
claim of originality or performance advantage.

## References

- Biao Zhang, Deyi Xiong, and Jinsong Su. 2018. [Accelerating Neural
  Transformer via an Average Attention Network](https://arxiv.org/abs/1805.00631).
- Robert G. Brown and Richard F. Meyer. 1961. [The Fundamental Theorem of
  Exponential Smoothing](https://doi.org/10.1287/opre.9.5.673).
- Tao Lei, Wengong Jin, Regina Barzilay, and Tommi Jaakkola. 2017. [Deriving
  Neural Architectures from Sequence and Graph
  Kernels](https://proceedings.mlr.press/v70/lei17a.html).
- Dexiong Chen, Laurent Jacob, and Julien Mairal. 2019. [Recurrent Kernel
  Networks](https://proceedings.neurips.cc/paper_files/paper/2019/hash/d60743aab4b625940d39b3b51c3c6a78-Abstract.html).
- Kevin Liang, Guoyin Wang, Yitong Li, Ricardo Henao, and Lawrence Carin.
  2019. [Kernel-Based Approaches for Sequence Modeling: Connections to Neural
  Methods](https://papers.nips.cc/paper_files/paper/2019/hash/7e9e346dc5fd268b49bf418523af8679-Abstract.html).
- Maruan Al-Shedivat et al. 2017. [Learning Scalable Deep Kernels with
  Recurrent Structure](https://www.jmlr.org/papers/v18/16-498.html).
- Franz J. Király and Harald Oberhauser. 2019. [Kernels for Sequentially
  Ordered Data](https://www.jmlr.org/papers/v20/16-314.html).
- Cristopher Salvi et al. 2021. [The Signature Kernel Is the Solution of a
  Goursat PDE](https://doi.org/10.1137/20M1366794).
- Farzad Siyahjani et al. 2014. [Online Geometric Human Interaction
  Segmentation and Recognition](https://doi.org/10.1109/ICME.2014.6890330).
- Saeid Motiian et al. 2017. [Online Human Interaction Detection and
  Recognition With Multiple Cameras](https://doi.org/10.1109/TCSVT.2016.2606998).
- Antoni B. Chan and Nuno Vasconcelos. 2005. [Probabilistic Kernels for the
  Classification of Auto-Regressive Visual Processes](https://doi.org/10.1109/CVPR.2005.279).
- Bin Zhou, Rong Gao, and Zhao-Yan Li. 2026. [Discrete History Operators:
  Exact State-Space Realization for Sequence Memory](https://arxiv.org/abs/2611.07396).
- Slimane Bellaouar, Hadda Cherroun, Attia Nehar, and Djelloul Ziadi. 2021.
  [Weighted automata sequence kernel: Unification and
  generalization](https://doi.org/10.1016/j.knosys.2020.106654).
- Slimane Bellaouar, Hadda Cherroun, Attia Nehar, and Djelloul Ziadi. 2017.
  [Weighted Automata Sequence Kernel](https://doi.org/10.1145/3055635.3056637).
- Albert Gu, Karan Goel, and Christopher Ré. 2021. [Efficiently Modeling Long
  Sequences with Structured State Spaces](https://arxiv.org/abs/2111.00396).
- Ankit Gupta, Harsh Mehta, and Jonathan Berant. 2022. [Simplifying and
  Understanding State Space Models with Diagonal Linear
  RNNs](https://arxiv.org/abs/2212.00768).
- Albert Gu, Ankit Gupta, Karan Goel, and Christopher Ré. 2022. [On the
  Parameterization and Initialization of Diagonal State Space
  Models](https://arxiv.org/abs/2206.11893).
- Xuezhe Ma et al. 2023 (2022 preprint). [Mega: Moving Average Equipped Gated
  Attention](https://openreview.net/pdf?id=qNLe3iq2El).
- Angelos Katharopoulos et al. 2020. [Transformers are RNNs: Fast
  Autoregressive Transformers with Linear Attention](https://proceedings.mlr.press/v119/katharopoulos20a.html).
- Bo Peng et al. 2023. [RWKV: Reinventing RNNs for the Transformer
  Era](https://aclanthology.org/2023.findings-emnlp.936/).
- Yutao Sun et al. 2023. [Retentive Network: A Successor to Transformer for
  Large Language Models](https://arxiv.org/abs/2307.08621).
- Albert Gu and Tri Dao. 2023. [Mamba: Linear-Time Sequence Modeling with
  Selective State Spaces](https://arxiv.org/abs/2312.00752).
- Songlin Yang et al. 2023. [Gated Linear Attention Transformers with
  Hardware-Efficient Training](https://arxiv.org/abs/2312.06635).
- Tri Dao and Albert Gu. 2024. [Transformers are SSMs: Generalized Models and
  Efficient Algorithms Through Structured State Space
  Duality](https://arxiv.org/abs/2405.21060).
- Songlin Yang et al. 2024. [Parallelizing Linear Transformers with the Delta
  Rule over Sequence Length](https://arxiv.org/abs/2406.06484).
- Songlin Yang, Jan Kautz, and Ali Hatamizadeh. 2025. [Gated Delta Networks:
  Improving Mamba2 with Delta Rule](https://arxiv.org/abs/2412.06464).
- Haowei Chen, Yichen Wang, and Congfu Xu. 2026. [Kernel Ridge Attention:
  Nonlinear Memory with Selective
  Forgetting](https://arxiv.org/abs/2611.23896). arXiv preprint, submitted
  2026-11-18; not independently reproduced.
- Zeyuan Liu, Haoxiang Du, and Jonas Eriksson. 2026. [Achieving Constant
  Memory Complexity in Long Context Transformers Through Linear
  Attention](https://doi.org/10.54097/drkv6s13). *Academic Journal of Applied
  Sciences* 1(3); experiments not reproduced.
- Pinak Mandal and Georg A. Gottwald. 2025. [Learning dynamical systems with
  hit-and-run random feature maps](https://doi.org/10.1038/s41467-025-61195-1).
  *Nature Communications* 16, 5961; experiments not reproduced.
- Michiel Hermans and Benjamin Schrauwen. 2012. [Recurrent Kernel Machines:
  Computing with Infinite Echo State
  Networks](https://doi.org/10.1162/NECO_a_00200).
- Georgios Iatropoulos, Johanni Brea, and Wulfram Gerstner. 2022. [Kernel
  Memory Networks: A Unifying Framework for Memory
  Modeling](https://proceedings.neurips.cc/paper_files/paper/2022/hash/e55d081280e79e714debf2902e18eb69-Abstract-Conference.html).
- Arun Pandey et al. 2022. [Recurrent Restricted Kernel Machines for
  Time-series Forecasting](https://www.esann.org/sites/default/files/proceedings/2022/ES2022-120.pdf).
- Sajad Movahedi et al. 2025. [Fixed-Point RNNs: Interpolating from Diagonal
  to Dense](https://openreview.net/forum?id=KT8y9pFgJE).
- Mahdi Karami, Razvan Pascanu, and Vahab Mirrokni. 2025. [Lattice: Learning
  to Efficiently Compress the Memory](https://arxiv.org/abs/2504.05646).
- Wenlong Chen, Naoki Kiyohara, Harrison Zhu, Jacob Curran-Sebastian, Samir
  Bhatt, and Yingzhen Li. 2025. [Recurrent Memory for Online Interdomain
  Gaussian Processes](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c402501846f9fe03e2cac015b3f0e6b1-Abstract-Conference.html).
- Minseon Gwak, N. Benjamin Erichson, and PooGyeon Park. 2026. [Recovering
  Selectivity with LTI State Space Operators for Portable Long-Context
  Inference](https://openreview.net/pdf?id=sUzfGWAzOy). AdaptFM at ICML 2026.
- Syed Ibrahim Omer, Ginny Y. Wong, and Xiangyu Zhao. 2026. [MaRK:
  Markov-adapted Recurrent Kernels for Dynamic Operator Conditioning in State
  Space Models](https://arxiv.org/abs/2610.09092). arXiv v3; not independently
  reproduced.
- Yuto Inui, Masahiro Ikeda, Takuya Konishi, and Yoshinobu Kawahara. 2026.
  [Kernel Occupation Readout for Oscillatory Recurrent Neural
  Networks](https://doi.org/10.11517/pjsai.JSAI2026.0_4M4GS2e03). Proceedings
  of the 40th Annual Conference of the Japanese Society for Artificial
  Intelligence, session 4M4-GS-2e-03.
- Haoyu Yun, Hamid Krim, and Yufang Bao. 2026. [KVNN: Learnable Multi-Kernel
  Volterra Neural Networks](https://arxiv.org/abs/2604.15141). arXiv:2604.15141.
- Alexandre Bloch, Benjamin Walker, Joël Mouterde, Sam Morley, Samuel N.
  Cohen, and Terry Lyons. 2026. [Extending SSMs with the Exponentially
  Weighted Signature](https://arxiv.org/abs/2603.19198). arXiv:2603.19198v3.
- Paul P. Hager, Fabian N. Harang, Luca Pelizzari, and Samy Tindel. 2026.
  [The Volterra Signature](https://arxiv.org/abs/2603.04525).
  arXiv:2603.04525v2.
- Xin Gao and Xingming Xu. 2026. [Keyless Attention: Value-Space Routing and
  Value-Only Caching for Efficient Transformers](https://arxiv.org/abs/2606.21848).
- Naoki Kiyohara, Harrison Bo Hua Zhu, Riccardo El Hassanin, Zhuo Sun, Wenlong
  Chen, Samir Bhatt, and Yingzhen Li. 2026. [Interdomain Attention: Beyond
  Token-Level Key-Value Memory](https://arxiv.org/abs/2605.24330).
- Zhaodong Guo and Haoyun Feng. 2026. [HiPPO Functional Memory:
  Coordinate-Queryable Attention for Irregular Time
  Series](https://arxiv.org/abs/2611.28465).
- Yizhe Zhang and Deng Cai. 2022. [Linearizing Transformer with Key-Value
  Memory](https://aclanthology.org/2022.emnlp-main.24/).
- Karim Ben Khaled and Davy Monticolo. 2025/2026. [Contextual Priority
  Attention Enables Linear Time Sequence Modeling in
  Transformers](https://doi.org/10.1038/s41598-025-32639-x).
- Alan N. Amin, Debora S. Marks, and Eli N. Weinstein. 2025. [Biological
  Sequence Kernels with Guaranteed
  Flexibility](https://www.jmlr.org/papers/v26/23-0455.html).

## AI-use disclosure

This note was drafted with AI assistance. The project owner remains responsible
for verifying the mathematics, citations, experimental interpretation, and any
future research claims. See research/AI_USAGE.md.

## Additional recurrent-state compression prior art

Additional 2026 work studies linear-attention state rank, coordinate pruning,
balanced write/read subspaces, layer-wise rank allocation, and adaptive
low-rank serving. Other work applies balanced truncation to S4/DSS and
regularizes Hankel singular values during neural state-space model training.
This prior art narrows claims about recurrent-memory compression and
train-time spectral shaping. A Hankel input/output operator is not a
positive-definite sequence similarity kernel. The screened papers do not,
by themselves, define KSKBL's required sequence kernel or learning objective.
See
research/RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md.

The prior-art screen also includes a finite-horizon output-error bound for model-order reduction in cascades of stable LQO state-space layers with residual connections and LayerNorm. This result constrains layerwise compression claims in that model class. It is not a sequence kernel or a minimax prediction-risk guarantee, and its proof has not been fully audited here.
The related 2025 work by Sakamoto and Sato applies finite-time H2 model-order reduction to diagonal state-space blocks in deep models. It is prior art for neural SSM compression, distinct in scope from the later layer-coupled output-error bound, and does not define a kernel over histories.
