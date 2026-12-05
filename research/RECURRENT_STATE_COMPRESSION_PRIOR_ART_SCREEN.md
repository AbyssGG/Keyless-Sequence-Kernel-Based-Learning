# Recurrent state compression prior-art screen

## Status and scope

- **Screen date:** 2026-12-05.
- **Candidate status:** K0–K13 remain rejected as KSKBL cores. No new
  candidate was opened.
- **Scope:** Ten works on rank analysis, state pruning, fixed-subspace
  reduction, output-error bounds, model-order reduction, and runtime
  compression of recurrent sequence models. The Sakamoto–Sato output-error
  work is represented by arXiv and 2025 conference records. SPARE is listed
  as a separately screened work.
- **Finding:** These works establish substantial prior art for compact and
  compressed recurrent state representations, including mechanisms that do
  not use token-addressed key retrieval. They do not, in the inspected forms,
  define KSKBL's required learned kernel over causal sequence histories.
- **Human review:** Pending. The search is focused, not exhaustive.

## Sources and mechanisms

### On state reduction in linear attention

Philipp Nazari and T. Konstantin Rusch, “On State Reduction in Linear
Attention,” *Proceedings of the 43rd International Conference on Machine
Learning*, PMLR 306 (2026). [Official full paper](https://openreview.net/pdf/40fa78ca89db3dacc3d43914683ebaa184ebdf8b.pdf).

The paper studies low effective rank in linear-attention associative memory,
relates rank utilization and query-noise readout error, and proposes
post-training structured reduction by jointly pruning key and query
channels. It establishes simultaneous orthogonal invariance of the
sequence-mixing recurrence under \((k_t,q_t)\mapsto(Tk_t,Tq_t)\), then
develops channel selection compatible with depthwise causal convolutions,
including a rank-revealing QR method. The paper also evaluates a Mamba-2
state-reduction extension.

This is direct prior art for state-rank analysis, compression budgets, and
theoretical readout-error reasoning in linear-attention models. Its core
DeltaNet/Gated DeltaNet mechanism explicitly uses key-write and
query-addressed retrieval, so it is not keyless under the repository's
operational definition. The Mamba-2 extension does not create a sequence
kernel or a new kernel-learning objective.

### State rank dynamics in linear attention LLMs

Ao Sun, Hongtao Zhang, Heng Zhou, Yixuan Ma, Yiran Qin, Tongrui Su, Yan Liu,
Zhanyu Ma, Jun Xu, Jiuchong Gao, Jinghua Hao, and Renqing He, “State Rank
Dynamics in Linear Attention LLMs,” arXiv:2602.02195 (2026).
[arXiv record](https://arxiv.org/abs/2602.02195),
[full paper](https://arxiv.org/pdf/2602.02195).

The paper analyzes empirical effective-rank dynamics and proposes
Joint Rank-Norm Pruning for recurrent states in linear-attention language
models. Its algebraic rank bound follows from the rank-one update structure:
for an initially zero state updated by rank-one additions,
\(\operatorname{rank}(S_t)\leq\min(t,d)\), where \(d\) is the state
matrix's smaller dimension. The paper's state-pruning result is a
post-training diagnostic/compression contribution; it is not a new sequence
kernel learner. Its evaluated linear-attention route uses key/query
associative retrieval and does not meet the project's operational keyless
criterion. The manuscript itself identifies the mechanism behind its
reported temporal/data invariance as unresolved rather than proved.

The authors report a 38.9% recurrent-state reduction on Qwen3-Next with
little accuracy change. This is source-reported and was not independently
reproduced. The cited bound is a structural property of the rank-one update,
not evidence that trained states attain the upper bound or that a new KSKBL
operator follows from it.

### LAST: layer-adaptive state pruning

Minseon Gwak, Seongrok Moon, Joohwan Ko, and PooGyeon Park,
“Layer-Adaptive State Pruning for Deep State Space Models,” *Advances in
Neural Information Processing Systems 37* (NeurIPS 2024), DOI
[10.52202/079017-0339](https://doi.org/10.52202/079017-0339).
[Official proceedings record](https://proceedings.neurips.cc/paper_files/paper/2024/hash/14730e0dd6ac1c4a5765310909fd51b1-Abstract-Conference.html),
[full paper](https://proceedings.neurips.cc/paper_files/paper/2024/file/14730e0dd6ac1c4a5765310909fd51b1-Paper-Conference.pdf).

LAST estimates the effect of pruning state subsystems using their
\(\mathcal{H}_\infty\) gains and an energy-normalized global score, extending
modal truncation to a deep layered SSM. The authors derive a model-level
output-energy bound and compare states across layers to allocate pruning
nonuniformly. It is direct prior art for system-theoretic state importance
scores and layer-adaptive state budgets. It prunes states in an existing SSM;
it does not define a sequence kernel or a kernel-based training objective.
The authors report pruning about 33% of states with 0.52% average accuracy
loss without retraining in their multi-input/multi-output SSM experiments.
These results were not reproduced here.

### GHOST

Michael Menezes and Anastasios Kyrillidis, “GHOST: Unmasking Phantom States
in Mamba2 via Grouped Hidden-state Output-aware Selection & Truncation,”
*Proceedings of the 43rd International Conference on Machine Learning*,
PMLR 306:87805–87821 (2026). [PMLR record](https://proceedings.mlr.press/v306/menezes26a.html),
[full paper](https://arxiv.org/html/2602.11408v1).

For a pretrained Mamba-2 state, GHOST estimates per-coordinate scores from
forward statistics. In the paper's notation the local score is proportional
to \(H_{t,h,p,i}^{2}C_{t,g,i}^{2}\): a state coordinate's empirical
activation energy is combined with its immediate output sensitivity.
Scores are aggregated over calibration sequences and pooled across groups;
low-scoring state coordinates are pruned, with sequential layer updates.
The authors motivate the score as a data-driven approximation to
controllability/observability-based balanced truncation and derive a local
output-error relation for the coordinate-pruning case.

GHOST is direct prior art for forward-statistics-based, output-aware
coordinate pruning of a fixed recurrent state. It keeps native coordinates
and does not learn a sequence kernel or alter the model's learning objective.
The Mamba-2 recurrence has no token-addressed key lookup under the project's
operational criterion, but the method is post-training compression of an
existing state-space model. The authors report 50% state-dimension reduction
with about one WikiText-2 perplexity point increase across models from 130M
to 2.7B; those results were not reproduced here. The manuscript identifies
degradation at extreme sparsity and on smaller models.

### BASS and SPAR

Tingyu Shang, Wenfei Cao, and Zhi Han, “Balanced State Subspaces with
Spectral Rank Allocation for Mamba-2 State Compression,” arXiv:2610.36617v2
(2026-11-08). [arXiv record](https://arxiv.org/abs/2610.36617),
[full paper](https://arxiv.org/html/2610.36617v2).

The paper proposes BASS, which forms empirical write/read Gram matrices
\(W_c=T^{-1}\sum_t B_tB_t^\top\) and
\(W_o=T^{-1}\sum_t C_tC_t^\top\), computes a balanced subspace from their
factorizations, and projects the Mamba-2 state and its write/read couplings
into that subspace. Its exact recurrence projection uses the scalar-identity
transition \(a_t I\). For rank \(r=N\), an orthonormal full basis is a
lossless coordinate change; for \(r<N\), the recurrence can be evaluated
exactly in projected coordinates, but omitted directions make the resulting
input/output mapping approximate in general. The paper explicitly treats
empirical Gramians for selective, time-varying systems as analogues rather
than exact infinite-horizon Gramians, so classical LTI balanced-truncation
error guarantees do not automatically transfer.

Its SPAR component allocates a fixed total rank budget across layers using
tails of the empirical Hankel spectrum; an optional retrieval floor addresses
another evaluated task. BASS/SPAR are strong adjacent prior art for joint
write/read subspace reduction and layer-adaptive recurrent-state budgets.
The paper describes Mamba-2's \(B_t,C_t\) as input-dependent write/read
couplings; it has no token-addressed key lookup under the repository's
operational criterion. It remains a post-training compression method for
Mamba-2, not a kernel on sequence histories or a kernel-based learning rule.
The reported perplexity and retrieval results are author-reported and were
not reproduced. The arXiv record identifies this as a preprint; peer-review
status is not established by this screen.

### SinkState

Haolin Jiang, Weihang Li, Zhongzhu Zhou, Jinwen Pan, Santosh Pandey, and Hang
Liu, “SinkState: On-the-Fly SVD of Recurrent States for Efficient Hybrid LLM
Serving,” arXiv:2611.14246v1 (2026-11-10). [arXiv record](https://arxiv.org/abs/2611.14246),
[full paper](https://arxiv.org/pdf/2611.14246).

SinkState proposes adaptive low-rank state storage during inference. Its
serving design updates an active leading subspace using local SVD, buffers
recent updates, and asynchronously consolidates frozen components. It
targets memory traffic and capacity for recurrent layers in hybrid language
models. The paper evaluates Mamba-2 and Gated DeltaNet layers in hybrid
models; any no-key classification applies only to the Mamba-2 state-space
branch under the repository's operational criterion, not to the hybrid model
as a whole. SinkState is runtime state compression, not a trained
sequence-kernel operator. The authors report up to 2.6x recurrent-state
memory reduction and up to 1.58x decoding speedup; neither was reproduced.
The arXiv record labels the manuscript a preprint.

### Balanced truncation for S4/DSS

Haruka Ezoe and Kazuhiro Sato, “Model Compression Method for S4 with
Diagonal State Space Layers using Balanced Truncation,” *IEEE Access* 12,
116415–116427 (2024), DOI
[10.1109/access.2024.3446642](https://doi.org/10.1109/access.2024.3446642).
[Author manuscript](https://arxiv.org/abs/2402.15993).

The paper applies classical balanced truncation to diagonal state-space
layers in a pretrained S4 model, then uses the reduced parameters to
initialize further training. It is direct prior art for applying
controllability/observability-based model-order reduction to neural sequence
state-space layers. Its LTI/DSS setting and retraining pipeline differ from
BASS's calibration-based empirical subspace for selective Mamba-2, but the
balanced-truncation foundation is established and is not a KSKBL-specific
mechanism.

### Hankel singular-value regularization for state-space models

Paul Schwerdtner, Jules Berman, and Benjamin Peherstorfer, “Hankel Singular
Value Regularization for Highly Compressible State Space Models,” *Advances
in Neural Information Processing Systems 38* (NeurIPS 2025), DOI
[10.52202/085713-4481](https://doi.org/10.52202/085713-4481).
[Official proceedings record](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c3070c3388552a08a3326f0d28dc2af9-Abstract-Conference.html),
[full paper](https://openreview.net/pdf/3e50ebf49db5340d64bc4719b35045750fe311b1.pdf).

For stable linear time-invariant state-space layers, the paper connects the
Hankel operator of the sequence-to-sequence input/output map to controllability
and observability Gramians. It introduces a differentiable training penalty
on the sum of Hankel singular values to encourage models whose states can be
compressed by balanced truncation, and develops a structured efficient
computation for its parameterization. This is important prior art for
training-time spectral shaping of sequence-model state dynamics, not only
post-training state pruning.

The Hankel operator here maps input sequences to output sequences; its
singular values are not a positive-definite similarity kernel on histories.
The paper's objective is regularized SSM training plus state compressibility,
not a kernel-based sequence learner. Its reported Long Range Arena
compressibility results are source-reported and were not reproduced. This
work narrows any KSKBL claim based on Hankel-spectrum penalties or
balanced-truncation-friendly sequence states without a distinct kernel role
and learning contribution.

### Finite-time H2 reduction for deep diagonal state-space models

Hiroki Sakamoto and Kazuhiro Sato, “Compression Method for Deep Diagonal
State Space Model Based on H2 Optimal Reduction,” *IEEE Control Systems
Letters* 9 (2025), 2043–2048, DOI
[10.1109/LCSYS.2025.3591023](https://doi.org/10.1109/LCSYS.2025.3591023).
[Accepted arXiv manuscript](https://arxiv.org/abs/2507.10078v2).

This paper develops finite-time H2 model-order reduction that preserves the
complex diagonal structure and stability of linear SSM blocks in deep
diagonal SSMs, then uses the reduced blocks in a compression pipeline. It is
direct prior art for finite-time H2 reduction and parameter compression of
neural state-space models. The reported Long Range Arena (LRA) results are
author-reported and were not reproduced. Its per-block reduction objective
and compression pipeline are related to, but do not by themselves establish,
the later layer-coupled whole-network output-error bound described below.
The H2 input/output norm is not a Mercer kernel on token histories.

### Layer-weighted output-error bounds for deep state-space compression

Hiroki Sakamoto and Kazuhiro Sato, “A Deep State-Space Model Compression
Method using Upper Bound on Output Error,” arXiv:2510.14542v3 (revised
2026-11-03), and its closely related 2025 conference record, “A Deep
State-Space Model Compression Method with Guaranteed Upper Bounds on Output
Error,” *Proceedings of the Japan Joint Automatic Control Conference* 68
(2025), 347–352, DOI
[10.11511/jacc.68.0_347](https://doi.org/10.11511/jacc.68.0_347).
[J-STAGE full paper](https://www.jstage.jst.go.jp/article/jacc/68/0/68_347/_pdf/-char/ja).
[arXiv record](https://arxiv.org/abs/2510.14542),
[v3 full text](https://arxiv.org/html/2510.14542v3).

The preprint studies finite-horizon cascades of stable complex linear
quadratic-output (LQO) systems with residual connections and LayerNorm. Its
Theorem 1 bounds final sequence-output error by a sum of layerwise time-limited
\(h^2\) model-reduction errors weighted by propagated input norms, LQO
impulse-response norms, and LayerNorm Lipschitz constants. It then uses the
bound to guide reduced state-order allocation across layers. This is prior
art for layer-coupled output-error analysis and bound-guided state-order
allocation in the specified deep-SSM setting.
The official J-STAGE record lists the same authors and a closely matching
abstract describing the full-stack error bound and inter-layer interaction.
The equation-level relationship between the conference paper and arXiv v3
was not fully compared; record them as closely related versions without
asserting exact document equivalence.

The result is a deterministic finite-horizon upper bound under the paper's
LQO, stability, residual, and LayerNorm assumptions. It is not a minimax
prediction-risk theorem, a kernel on histories, or a general result for
arbitrary recurrent learners. The authors state that the bound can be
conservative; the reported evaluations were not reproduced. I checked the
displayed recurrence unrolling for coefficient consistency. In the paper's
notation, Eq. (34) has the form
\[
e_i \leq \ell_i\bigl[(1+\kappa_i)e_{i-1}+
\delta_i\widehat\beta_i\sqrt{1+\widehat\beta_i^2}\bigr],
\]
where \(\ell_i\) is the layer's LayerNorm Lipschitz constant,
\(\kappa_i=\sqrt{L}(\|h_1^{(i)}\|_2+
\|h_2^{(i)}\|_2(\beta_i+\widehat\beta_i))\), and
\(\delta_i=\|\mathcal{S}^{(i)}-\widehat{\mathcal{S}}^{(i)}\|_{h_L^2}\).
Unrolling from \(e_0=0\) gives a coefficient bounded by
\(\omega^{\xi-i+1}\prod_{j=i+1}^{\xi}(1+\kappa_j)\) for layer \(i\)'s
local reduction error, matching the displayed \(G_i\). This checks the
recurrence unrolling, not every inequality used to derive Eq. (34), every
proof assumption, or the empirical compression results. Treat the theorem
and experiments as source-reported pending full audits.

## Comparison with the KSKBL requirement

| Work | State mechanism | Keyless under the repository's operational criterion? | Kernel on sequence histories or kernel-learning objective? | Relevance |
| --- | --- | --- | --- | --- |
| Nazari and Rusch (2026) | Rank analysis; joint key/query channel reduction; Mamba-2 extension | No for the main linear-attention mechanism; branch-dependent for Mamba-2 | No | Direct state-rank and compression prior art |
| Sun et al. (2026) | Effective-rank dynamics and post-training pruning | No for evaluated key/query associative retrieval | No | State-rank diagnostic and pruning prior art |
| LAST (Gwak et al., 2024) | \(\mathcal{H}_\infty\)-based subsystem scores and layer-adaptive pruning | Yes for the SSM path | No | Direct system-theoretic state-pruning prior art |
| GHOST (2026) | Forward-statistics coordinate pruning by activity/readout score | Yes for the Mamba-2 recurrence only | No | Direct coordinate-pruning prior art |
| BASS/SPAR (2026) | Joint empirical write/read subspace plus per-layer rank allocation | Yes for the Mamba-2 recurrence only | No | Direct rotated-subspace and adaptive-budget prior art |
| SinkState (2026) | Adaptive low-rank state storage with local SVD and buffered consolidation | Branch-dependent; Mamba-2 only | No | Direct runtime state-compression prior art |
| Ezoe and Sato (2024) | Balanced truncation of S4/DSS layers followed by reduced-model training | Yes for the SSM path | No | Direct neural SSM model-reduction prior art |
| Sakamoto and Sato (2025) | Finite-time H2 model-order reduction for complex diagonal SSM blocks in DDSSMs | Yes for the SSM path | No | Direct neural SSM compression prior art |
| Schwerdtner et al. (2025) | Training-time Hankel singular-value regularization plus balanced truncation | Yes for the SSM path | No; the Hankel operator is an input/output map, not a history similarity kernel | Direct train-time spectral-compressibility prior art |
| Sakamoto and Sato (2025/2026) | Layer-weighted finite-horizon output-error bound and model-order allocation; JACC and arXiv records | Yes for the SSM path | No | Direct deep-SSM output-error and layer-allocation prior art; theorem not fully audited here |
| SPARE (2026) | Offline calibrated fixed subspace and compact recurrent updates | Branch-dependent; Mamba-2 only | No | Direct fixed-subspace state-compression prior art; see SPARE_PRIOR_ART_SCREEN.md |

“Keyless” in this table is the project's operational condition that the
inference rule does not address stored token records using token keys. It is
not a claim that Mamba-2 lacks input-dependent write/read vectors, nor a
universal taxonomy of all uses of “key” in the literature. “Kernel” requires
an explicitly defined mathematical similarity or kernel role; subspace
projection, covariance, SVD, and Gram matrices of write/read vectors do not
by themselves establish a positive-definite sequence kernel.

## Adversarial assessment

**Developer case.** The screened methods concern state observability,
controllability, rank, calibration, or serving cost in already specified
recurrent architectures. A KSKBL mechanism could still be a distinct
operator if it defines a mathematically valid sequence kernel, specifies how
that kernel changes causal history interaction or learning, and proves or
tests a capability not reducible to these compression operations.

**Reviewer case.** A candidate is not distinct if it only (a) stores an
existing matrix state in fewer coordinates, (b) chooses state coordinates
from activation/readout scores, (c) rotates state into a balanced write/read
subspace, (d) allocates rank across heads or layers, or (e) updates a low-rank
factorization online, or (f) uses layer-weighted output-error bounds to
allocate model order within the screened deep-SSM assumptions. Renaming state
statistics as kernel features or calling
the projected state a reproducing-kernel feature space does not change the
math. A candidate that reuses scalar-identity recurrence, balanced
truncation, PCA, rank pruning, or SVD compression as its substantive core
must be classified against these prior works and their cited foundations.

**Decision.** Record these works as distinct but adjacent prior art, with
direct component overlap in state reduction and resource-constrained
recurrent memory. None is a complete-model equivalent to an unspecified
KSKBL candidate. None supplies evidence that KSKBL is original. No candidate
is admitted; Phases 4–6 remain blocked by the open candidate gate.

## Limits of this screen

- The named primary manuscripts were inspected at the linked publisher or
  author-hosted full-text sources. The literature search is not exhaustive.
- Source-reported results were not reproduced.
- The Sakamoto–Sato Theorem 1 recurrence unrolling received a consistency
  check only; a full proof audit was not completed.
- The Mamba-2 no-token-address classification follows the repository's
  operational definition and does not erase structural relationships
  between selective state-space models and linear attention.
- No KSKBL implementation, test, benchmark, or experiment was created.
- Human review remains pending.

## Algebra check for the BASS projection

This check separates an exact coordinate projection of a recurrence from
lossless truncation of the model. Let \(H_t\in\mathbb{R}^{P\times N}\),
\(x_t\in\mathbb{R}^{P}\), \(B_t,C_t\in\mathbb{R}^{N}\), and let
\(Q\in\mathbb{R}^{N\times r}\) have orthonormal columns. For the Mamba-2
state equation
\[
H_t=a_tH_{t-1}+x_tB_t^\top,
\]
right-multiplication by \(Q\) gives
\[
H_tQ=a_t(H_{t-1}Q)+x_t(Q^\top B_t)^\top.
\]
Thus \(H'_t=H_tQ\) follows the same recurrence with projected write
\(B'_t=Q^\top B_t\). With projected read \(C'_t=Q^\top C_t\), the original
and projected state readouts, with the same skip term, differ by
\[
y_t-y'_t=H_t(I-QQ^\top)C_t.
\]
This residual vanishes for every input and time when \(r=N\) and \(Q\) is
orthogonal. For \(r<N\), it vanishes only under an additional condition on
the discarded state and read directions; it need not vanish in general.
This derivation verifies the projection algebra, not BASS's empirical
subspace quality or a KSKBL result. The recurrence and transformation are
prior art from the cited BASS paper.
