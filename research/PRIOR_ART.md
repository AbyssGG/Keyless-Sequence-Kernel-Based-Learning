# Prior-art investigation

## Scope and method

This investigation uses primary papers or publisher records for causal
sequence models, filters, predictive states, and memory-capacity questions
relevant to K0, K1, and K2, defined in candidates/K0/DERIVATION.md,
candidates/K1/DERIVATION.md, and candidates/K2/RESOURCE_BOUND.md. The
2026-12-04 review inspected accessible paper text for sequence-kernel-derived
recurrent networks, recurrent kernel machines,
recurrent kernel networks, sequential and signature kernels, kernel-ridge
recurrent memory, kernel memory networks, Average Attention Network, S4,
S4D/DSS, diagonal linear RNNs,
exponential smoothing, Mega, Linear Transformers, fast-weight formulations,
Mamba, RetNet, Mamba-2, DeltaNet, Gated Delta Networks, keyless attention,
interdomain kernel attention, global-context priority attention, and compact
key-value memory. The RWKV, GLA, Transformer, LSTM, and GRU entries were
checked against primary records or abstracts; their full texts were not
independently inspected in this pass.

This follow-up adds recursive-kernel formulations, recurrent kernel machines,
kernel-derived memory, sequence-kernel theory, and fixed-point parallel RNNs.
The current pass also checks orthogonal memory compression, online recurrent
Gaussian-process memory, context-conditioned state-space operators, and
portable input-gated LTI models. This remains a targeted search, not an
exhaustive literature or patent search. The K1 pass also checks predictive
state representations, conditional kernel embeddings, causal-state
equivalence, and predictive rate-distortion. This follow-up checks
positive-transition HMM filtering, recursive filter quantization, and
differentiable HMM learning for K7.

## Related work

| Work | Contribution and mechanism | Relation to K0 | Conflict |
| --- | --- | --- | --- |
| Vaswani et al., 2017, [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | Transformer with query-key-value self-attention and position-wise feed-forward layers. | K0 has no pairwise attention matrix or QKV projections. | Context only; not an exact K0 match. |
| Brown and Meyer, 1961, [The Fundamental Theorem of Exponential Smoothing](https://doi.org/10.1287/opre.9.5.673) | Formalizes recursive exponential smoothing with a constant smoothing coefficient. | With per-channel α = 1 − λ and mₜ = α ⊙ sₜ, K0 becomes mₜ = α ⊙ xₜ + (1 − α) ⊙ mₜ₋₁. K0's output differs only by an invertible per-channel scale. | Direct prior art for K0's core one-pole accumulation mechanism; decisively not a novel filter. |
| Lei, Jin, Barzilay, and Jaakkola, 2017, [Deriving Neural Architectures from Sequence and Graph Kernels](https://proceedings.mlr.press/v70/lei17a.html) | Derives recurrent neural modules from string and graph kernels; the sequence module uses decayed recurrent kernel-feature states and reports a learned constant-decay vector. | Its first-order state is c₁[t] = λ ⊙ c₁[t−1] + W⁽¹⁾xₜ. With n = 1, W⁽¹⁾ = I, and identity output activation, this is exactly K0's recurrence and channelwise decay organization. | Direct and decisive overlap: K0 is a restricted parameter case of a published sequence-kernel-derived neural module. The complete deep String Kernel NN is richer and is not identical to K0. |
| Hermans and Schrauwen, 2012, [Recurrent Kernel Machines: Computing with Infinite Echo State Networks](https://doi.org/10.1162/NECO_a_00200) | Extends reservoir computing's spatiotemporal kernel view to recursive kernels and recursive support vector machines. | Not K0's finite learned recurrence. It establishes prior art for recursively defined kernels over temporal input and reservoir-induced sequence features. | Relevant to any broad claim that recursive sequence kernels or kernelized recurrent computation are themselves new. |
| Al-Shedivat et al., 2017, [Learning Scalable Deep Kernels with Recurrent Structure](https://www.jmlr.org/papers/v18/16-498.html) | Defines closed-form recurrent Gaussian-process kernels that encode LSTM inductive biases (GP-LSTM) and develops scalable learning. | Not K0's deterministic state update. It connects recurrent neural dynamics and kernel methods at the sequence-model level. | Relevant to broad claims about introducing recurrent structure into sequence kernels; the GP model and K0 are not mathematically identical. |
| Liang, Wang, Li, Henao, and Carin, 2019, [Kernel-Based Approaches for Sequence Modeling: Connections to Neural Methods](https://papers.nips.cc/paper_files/paper/2019/hash/7e9e346dc5fd268b49bf418523af8679-Abstract.html) | Derives recurrent kernel machines with memory cells; the linear-kernel case has static input and forget weights, dynamic gates yield an LSTM-like model, and n-gram extensions recover CNN, gated CNN, and RAN variants. | In the scalar-decay case, setting the recurrent contribution to the proposed memory input to zero and matching the input map gives K0's recurrence. The vector-decay form of K0 is more general than this scalar special case, but remains a diagonal linear recurrence. | Direct prior art for fixed-decay kernel memory and for the claim that input-dependent gate substitutions create a distinct kernel-derived recurrent architecture. Not an identity with the complete RKM-LSTM. |
| Chen, Jacob, and Mairal, 2019, [Recurrent Kernel Networks](https://proceedings.neurips.cc/paper_files/paper/2019/hash/d60743aab4b625940d39b3b51c3c6a78-Abstract.html) | Generalizes convolutional kernel networks to gappy sequence motifs. A recurrent dynamic program computes a learned finite-dimensional approximation to a relaxed substring kernel. | Not the K0 recurrence. It is direct prior art for learning sequence representations by kernel-derived recurrent computation. | High relevance to any proposed KSKBL mechanism that derives recurrence from subsequence, gap, motif, or kernel dynamic-programming structure. |
| Király and Oberhauser, 2019, [Kernels for Sequentially Ordered Data](https://www.jmlr.org/papers/v20/16-314.html) | Defines a framework for sequentializing kernels while preserving positive definiteness; its feature map uses ordered sample moments. Remark 4.10(i) gives a strict ordered-subsequence construction without first differences. | For K3's linear token feature, the degree-two strict-index feature is T = sum_(i<j) x_i tensor x_j. K3's full (s, T-T^T) state is exactly a fixed linear projection of the first two piecewise-linear path-signature levels; the K3 chunk law is Chen concatenation followed by the same projection. | Exact restricted-feature overlap for K3, not identity with the paper's full kernel or learning procedure. K3 is rejected as a novel core. The equation-level derivation is in candidates/K3/DERIVATION.md. |
| van Breugel and Worrell, 2006, [A Behavioural Pseudometric for Probabilistic Transition Systems](https://doi.org/10.1016/j.tcs.2006.05.021) | Defines behavioral pseudometrics for probabilistic transition systems and gives an approximation algorithm for finite systems. | K4's finite-horizon distance is the maximum of pullback TV distances over shared finite input continuations. This is a behavioral-distance construction; no exact identity with the paper's full coalgebraic metric is claimed. | Strong overlap at the semantic state-distance level. It is not a learned sequence model or KSKBL kernel. K4 is rejected as a core mechanism. |
| Bian and Abate, 2017, [On the Relationship between Bisimulation and Trace Equivalence in an Approximate Probabilistic Context](https://arxiv.org/abs/1701.04547) | Relates approximate probabilistic bisimulation to finite-horizon trace equivalence and gives tight total-variation bounds for bounded trace lengths. | K4 defines bounded continuation comparisons for deterministic shared input words and output laws. The settings and exact metrics differ, but both target preservation of finite-horizon behavior under state comparison. | Substantial adjacent prior art; K4's semantic objective is not a new sequence-learning mechanism. |
| Arrivault, Benielli, Denis, and Eyraud, 2016, [Sp2Learn: A Toolbox for the Spectral Learning of Weighted Automata](https://proceedings.mlr.press/v57/arrivault16.html) | Describes finite-rank Hankel representations, minimal weighted automata, symbol-transition recovery from a complete Hankel basis, and empirical SVD spectral learning. | K5's state (z(u)=\alpha^T A_u), update (z(ua)=z(u)A_a), and finite-rank sufficiency are the weighted-automaton realization described by the paper. | Direct overlap in the defining state/update principle. K5 is rejected; it also specifies no positive-definite kernel. |
| Quattoni, Carreras, and Gallé, 2017, [A Maximum Matching Algorithm for Basis Selection in Spectral Learning](https://proceedings.mlr.press/v54/quattoni17a.html) | Selects compact informative sub-blocks of sequence Hankel matrices to scale spectral learning. | Relevant to any K5 extension claiming a novel data-driven Hankel basis or low-rank sequence-state learner. | Direct prior art for algorithmic Hankel-basis selection; a new basis heuristic alone would need a distinct theorem or capability. |
| Song, Deng, and Cai, 2007, [Towards Automatic Measurement of Probabilistic Processes](https://www.cs.cmu.edu/~yuxin/publications/measure.pdf), QSIC 2007, pp. 50–59 | Defines a metric for finite probabilistic processes whose zero set is trace equivalence and computes the metric to a prescribed discount factor. | K6 compares continuation output behavior with a discounted sum of total-variation terms. Its deterministic-input endpoint-output setup is not asserted to be the same as the paper's full pCSP metric. | Directly relevant prior art for discounted probabilistic trace/process metrics; K6's behavioral-distance idea is not a new sequence-learning objective. |
| Banse, Abate, and Jungers, 2025, [Comparing Labeled Markov Chains: A Cantor-Kantorovich Approach](https://arxiv.org/abs/2511.18103) | Shows a Cantor-Kantorovich distance for labeled Markov chains as a discounted sum of finite-horizon total-variation distances and studies computation and approximation. | This directly overlaps K6's discounted finite-horizon behavior-comparison principle, though K6 uses deterministic input continuations and endpoint output laws. | Strong mathematical overlap at the behavioral-distance level. K6's exponential transform is a generic application of Schoenberg's theorem, not a learned sequence mechanism. Preprint status at review date. |
| Schoenberg, 1938, [Metric spaces and positive definite functions](https://doi.org/10.2307/1968644), *Annals of Mathematics* 39(4):811–841 | Establishes the general relationship between negative-type metric spaces and positive-definite functions, including exponential transforms. | Gives the standard mathematical basis for K6's claim that exponentiating a conditionally negative definite distance yields a positive-definite kernel. | General mathematical tool, not sequence-specific prior art; applying it does not by itself establish a novel architecture or learning rule. |
| Salvi, Cass, Foster, Lyons, and Yang, 2021, [The Signature Kernel Is the Solution of a Goursat PDE](https://doi.org/10.1137/20M1366794) | Develops a PDE characterization and numerical method for a positive-definite kernel on continuous sequential paths. | K0 is a finite-dimensional neural recurrence, not the signature kernel or its PDE solver. | Related sequence-kernel prior art; no exact K0 equivalence asserted. |
| Iatropoulos, Brea, and Gerstner, 2022, [Kernel Memory Networks: A Unifying Framework for Memory Modeling](https://proceedings.neurips.cc/paper_files/paper/2022/hash/e55d081280e79e714debf2902e18eb69-Abstract-Conference.html) | Derives feed-forward and recurrent memory models from kernel classification or interpolation with minimum weight norm; includes Hopfield-type and Kanerva memory models as special cases. | Not K0's additive causal filter. It is relevant if a future KSKBL candidate is framed as kernel-based associative memory or pattern storage. | Substantial adjacent prior art for kernel-derived recurrent memory and associative retrieval; no exact K0 equivalence asserted. |
| Zhang, Xiong, and Su, 2018, [Accelerating Neural Transformer via an Average Attention Network](https://arxiv.org/abs/1805.00631) | A causal average layer and gating layer replace decoder self-attention. | Uniform cumulative average is the normalized boundary case of a cumulative-sum accumulator. | Strong overlap for the λ = 1 normalized special case; this variant is not the implemented λ < 1 recurrence. |
| Katharopoulos et al., 2020, [Transformers are RNNs](https://proceedings.mlr.press/v119/katharopoulos20a.html) | Kernel feature maps and associativity express linear attention as recurrent feature statistics. | K0 is a narrower diagonal recurrence, not the paper's query-key-value kernel attention. | Related recurrence family; no exact architectural identity asserted. |
| Schlag, Irie, and Schmidhuber, 2021, [Linear Transformers Are Secretly Fast Weight Programmers](https://proceedings.mlr.press/v139/schlag21a.html) | Relates linearized attention to fast-weight memories updated by additive outer products. | K0 has no matrix-valued fast-weight state, but a future kernel-feature accumulator could enter this established family. | Relevant to screening fixed-state kernel and outer-product proposals; not an exact K0 match. |
| Hochreiter and Schmidhuber, 1997, [Long Short-Term Memory](https://doi.org/10.1162/NECO.1997.9.8.1735) | Gated memory cell designed to support long-range gradient flow. | K0 has one fixed per-channel linear decay and no input, forget, or output gates. | Broad recurrent-memory prior art; not an exact match. |
| Cho et al., 2014, [Learning Phrase Representations using RNN Encoder-Decoder](https://arxiv.org/abs/1406.1078); Chung et al., 2014, [Empirical Evaluation of Gated Recurrent Neural Networks](https://arxiv.org/abs/1412.3555) | Encoder-decoder recurrence and empirical evaluation of gated recurrent units. | K0 has a linear, input-independent transition, without GRU reset/update gates. | Broad recurrent prior art; not an exact GRU match. |
| Gu, Goel, and Ré, 2021, [Efficiently Modeling Long Sequences with Structured State Spaces](https://arxiv.org/abs/2111.00396) | Structured state-space parameterization and efficient long convolution computation. | K0 is exactly a first-order diagonal discrete LTI state-space system with A = diag(λ), B = I, C = I, D = 0. | Substantive exact overlap at the mathematical model-family level; decisive for rejecting K0 as a new core. |
| Gupta, Mehta, and Berant, 2022, [Simplifying and Understanding State Space Models with Diagonal Linear RNNs](https://arxiv.org/abs/2212.00768) | Defines diagonal linear recurrent sequence models and analyzes their relation to state-space models and expressivity. | K0 is a bank of independent real diagonal recurrences with fixed input and output maps; identity maps recover its update exactly. | Exact recurrence-family overlap, although K0 is a narrower parameter choice and not the full DLR architecture. |
| Gu, Gupta, Goel, and Ré, 2022, [On the Parameterization and Initialization of Diagonal State Space Models](https://arxiv.org/abs/2206.11893) | Studies diagonal state-space parameterizations and initialization; introduces S4D. | The diagonal transition and exponential-kernel view contain K0's transition as a one-real-mode-per-channel special case. | Strong family-level prior art; S4D includes richer modes, parameterizations, and layer construction than K0. |
| Peng et al., 2023, [RWKV: Reinventing RNNs for the Transformer Era](https://aclanthology.org/2023.findings-emnlp.936/) | Recurrent formulation of a linear-attention-inspired architecture with parallelizable training. DOI: 10.18653/v1/2023.findings-emnlp.936. | K0 does not reproduce RWKV's receptance, key, value, time-mixing, or channel-mixing mechanism. | Related efficient recurrence; not an exact match. |
| Ma et al., 2023 (2022 preprint), [Mega: Moving Average Equipped Gated Attention](https://openreview.net/pdf?id=qNLe3iq2El) | ICLR 2023 architecture that combines a multidimensional damped exponential moving average with gated attention. | Both use exponentially weighted causal histories; Mega's moving-average component is related, while the complete gated-attention architecture is not equivalent to K0. | Directly relevant prior use of EMA-style history in sequence modeling; no claim that K0 reproduces full Mega. |
| Sun et al., 2023, [Retentive Network](https://arxiv.org/abs/2307.08621) | Retention mechanism with parallel, recurrent, and chunkwise forms. | Both use decayed causal state aggregation, but K0 lacks RetNet's projections, value-key products, multi-head structure, and normalization. | Meaningful mechanism-level proximity; no claim of equivalence to full RetNet. |
| Gu and Dao, 2023, [Mamba](https://arxiv.org/abs/2312.00752) | Makes state-space parameters input-dependent to selectively propagate or forget information, with a hardware-aware recurrent algorithm. | K0 uses constant diagonal transitions and has no selective parameter generation. | A new input-conditioned transition or gate would need a substantive distinction from this selective-SSM family, not only a different scalar gate. |
| Yang et al., 2023, [Gated Linear Attention Transformers](https://arxiv.org/abs/2312.06635) | Data-dependent gates and a hardware-aware linear-attention training algorithm. | K0 has no key-value matrix state, data-dependent gates, or chunk algorithm. | Related efficient causal aggregation; not an exact match. |
| Dao and Gu, 2024, [Transformers are SSMs: Structured State Space Duality](https://arxiv.org/abs/2405.21060) | Derives connections between SSMs and attention through structured semiseparable matrices; introduces Mamba-2. | K0 lies in the simple diagonal SSM family, not the paper's Mamba-2 architecture. | Reinforces that recurrence/attention equivalence must be examined mathematically. |
| Yang et al., 2024, [Parallelizing Linear Transformers with the Delta Rule](https://arxiv.org/abs/2406.06484) | Delta-rule memory updates and sequence-parallel training for DeltaNet. | K0 has no key-conditioned correction or delta-rule update. | Adjacent fixed-state linear-time work; not an exact match. |
| Yang, Kautz, and Hatamizadeh, 2025, [Gated Delta Networks](https://arxiv.org/abs/2412.06464) | ICLR 2025 paper combining adaptive decay gating and delta-rule memory updates; first arXiv version appeared in 2024. | K0 uses only constant decay and an additive input; it has no delta update or content-dependent gate. | Adjacent mechanism; no exact equivalence asserted. |
| Chen, Wang, and Xu, 2026, [Kernel Ridge Attention: Nonlinear Memory with Selective Forgetting](https://arxiv.org/abs/2611.23896) | November 2026 arXiv preprint deriving covariance-guided recurrent writes from recursive ridge regression, with learned Fourier features and content-dependent Ornstein–Uhlenbeck forgetting; it gives an exact prefix kernel-ridge interpretation and associative block maps. | Not equivalent to K0. It establishes recent prior art for fixed-size recurrent kernel regression, covariance-guided memory, temporal kernels, and parallel block recurrence. | Directly relevant to future kernel-based fixed-state candidates, especially adaptive feature statistics, covariance memory, recursive ridge updates, and kernel/recurrence duality. Preprint; not independently validated here. |

## Extended screening: recurrent kernels and adjacent models

These works do not all implement the K0 recurrence. They constrain broader
claims about kernel-based sequence learning, recurrent memory, or parallel
state updates.

| Work | Mathematical mechanism | K0 relation and design implication |
| --- | --- | --- |
| Gao and Xu, 2026, [Keyless Attention: Value-Space Routing and Value-Only Caching for Efficient Transformers](https://arxiv.org/abs/2606.21848) | Removes the separate key projection and routes queries into value space using a learned routing matrix; it retains query-conditioned pairwise softmax attention and a value-only cache. | Not K0 and not a keyless recurrent sequence core. It is direct prior art for eliminating the key projection and for the term “Keyless Attention.” A KSKBL claim must identify a distinct mechanism beyond dropping keys or routing through value space. arXiv v3 full text inspected; results not independently reproduced. |
| Kiyohara et al., 2026, [Interdomain Attention: Beyond Token-Level Key-Value Memory](https://arxiv.org/abs/2605.24330) | Maps query and key kernel features into an interdomain space, compresses key features and values through SSM recurrences, and reads recurrent memory with query features. | Not K0; it retains query-conditioned kernel attention and SSM-backed memory. It is highly relevant prior art for candidates combining kernel features, fixed recurrent state, and query-conditioned retrieval. arXiv v2 full text inspected; results not independently reproduced. |
| Ben Khaled and Monticolo, 2025/2026, [Contextual Priority Attention Enables Linear Time Sequence Modeling in Transformers](https://doi.org/10.1038/s41598-025-32639-x) | Forms a global context vector, scores each token against that context, applies sparsemax or top-k selection, and aggregates selected value projections. | Not a causal fixed-state recurrence. It is prior art for global-context-driven token prioritization and sparse sequence aggregation; an equivalent global summary plus local priority design is not a distinct principle. Publisher full text inspected. |
| Zhang and Cai, 2022, [Linearizing Transformer with Key-Value Memory](https://aclanthology.org/2022.emnlp-main.24/) | MemSizer projects source sequences into compact representations and uses input-independent parametric memory keys for recurrent-style generation. | Not K0 and it still uses a query/key/value memory formulation. It is prior art for learned compact memory and recurrent generation; replacing explicit token keys with fixed memory keys is not a new general direction. ACL Anthology record inspected. |
| Pandey et al., 2022, [Recurrent Restricted Kernel Machines for Time-series Forecasting](https://www.esann.org/sites/default/files/proceedings/2022/ES2022-120.pdf) | Extends restricted kernel machines with temporal correlations among latent variables and forecasts through latent dynamics. | Not K0's input-driven state recurrence. It is prior art for kernel-based sequence forecasting and temporal latent-variable dynamics. |
| Amin, Marks, and Weinstein, 2025, [Biological Sequence Kernels with Guaranteed Flexibility](https://www.jmlr.org/papers/v26/23-0455.html) | Analyzes hand-crafted and deep kernels on biological sequence spaces and develops kernels with universality and characteristicness guarantees while retaining domain-specific inductive bias. | Not a recurrent neural architecture or K0's filter. It is relevant to sequence-kernel objectives and guarantees; any such claim needs a precisely defined kernel and comparison. |
| Movahedi et al., 2025, [Fixed-Point RNNs: Interpolating from Diagonal to Dense](https://openreview.net/forum?id=KT8y9pFgJE) | Represents dense linear RNNs as fixed points of parallelizable diagonal linear RNNs, trading iteration count against recurrent expressivity. | Not K0's update. It is relevant to claims of new parallel training or additional state-mixing expressivity derived from diagonal recurrence. |
| Wenlong Chen, Naoki Kiyohara, Harrison Zhu, Jacob Curran-Sebastian, Samir Bhatt, and Yingzhen Li, 2025, [Recurrent Memory for Online Interdomain Gaussian Processes](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c402501846f9fe03e2cac015b3f0e6b1-Abstract-Conference.html) | Interprets HiPPO projections as time-varying inducing variables and recursively updates interdomain Gaussian-process kernel matrices for online sequential learning. | Not K0's deterministic neural filter. It is prior art for recurrent kernel matrices and fixed-dimensional kernel memory based on polynomial projections. |
| Karami, Pascanu, and Mirrokni, 2025, [Lattice: Learning to Efficiently Compress the Memory](https://arxiv.org/abs/2504.05646) | Formulates K-V cache compression as online optimization and derives state- and input-dependent memory updates. Its orthogonal update writes components orthogonal to each memory slot's current state, and the paper develops chunkwise parallelization. | Not K0's update. It directly constrains proposals based on orthogonalized writes, novelty residuals, low-rank memory compression, or chunk-parallel updates. The arXiv v2 full text was inspected; results were not reproduced. |
| Gwak, Erichson, and Park, 2026, [Recovering Selectivity with LTI State Space Operators for Portable Long-Context Inference](https://openreview.net/pdf?id=sUzfGWAzOy) | Adds input-dependent sigmoid modulators around an LTI state-space core to recover selective behavior using standard operators. Published in the ICML 2026 AdaptFM workshop. | Not K0's recurrence. This is direct prior art against presenting an LTI recurrence plus lightweight input/output gates as a distinct sequence mechanism. The primary PDF was reviewed in the prior pass; automated retrieval was blocked on the current recheck, so record-level details should be verified by a human before publication. |
| Omer, Wong, and Zhao, 2026, [MaRK: Markov-adapted Recurrent Kernels for Dynamic Operator Conditioning in State Space Models](https://arxiv.org/abs/2610.09092) | Maps context into bounded changes to a frozen SSM's A, B, C, D, and discretization parameters, yielding context-indexed Markov parameter sequences. The arXiv record identifies a NeurIPS 2026 venue. | Not K0's task or architecture. It constrains proposals that condition or adapt the recurrent operator and its temporal kernel from context. The primary arXiv abstract was inspected; the preprint and experiments were not independently reproduced. |

## Predictive-state, conditional-embedding, and bounded-memory prior art

These works are directly relevant to K1. They do not establish that the
complete KSKBL project or K0 is identical to any of them. They do establish
that predictive state, RKHS conditional state, and predictive-memory
compression are occupied mathematical ideas.

| Work | Contribution and mathematical mechanism | Relation to K1 | Conflict |
| --- | --- | --- | --- |
| Littman, Sutton, and Singh, 2001, [Predictive Representations of State](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html) | Represents state by predictions of future observable tests conditioned on history; sufficient predictions can be updated recursively. | K1-C defines state through future-law equivalence; K1-A stores future predictions. | Direct prior art for predictive-state representation and recursive prediction. K1-C is not a new representation. |
| Song, Huang, Smola, and Fukumizu, 2009, [Hilbert Space Embeddings of Conditional Distributions with Applications to Dynamical Systems](https://icml.cc/2009/papers/538.pdf) | Defines a conditional RKHS embedding operator, commonly written \(W_{Y\mid X}=C_{YX}C_{XX}^{-1}\), and uses conditional embeddings as belief states for dynamical systems. | K1-A uses an RKHS representation of a history-conditioned future law. | Direct prior art for conditional kernel embeddings as state in sequential dynamics. The K1 marginal future embedding is narrower and does not define its own update. |
| Shalizi and Crutchfield, 2001, [Computational Mechanics: Pattern and Prediction, Structure and Simplicity](https://doi.org/10.1023/A:1010388907793) | Defines causal states as equivalence classes of histories with identical predictive future laws and establishes minimal predictive representation properties. | K1-C uses the same all-finite-futures equivalence relation. | Direct representational overlap; K1-C is retained as a definition and rejected as a new mechanism. |
| Boots, Gordon, and Gretton, 2013, [Hilbert Space Embeddings of Predictive State Representations](https://proceedings.mlr.press/r11/boots13a.html) | Defines a PSR state as a conditional embedding operator over future observation and action tests and updates it through kernel Bayes' rule. | K1-A's characteristic-kernel embedding of the future law is a restricted view of this predictive-kernel-state principle. | Substantial core overlap. HSE-PSR already supplies a conditional state and update rule; no K1-specific update was derived. |
| Downey et al., 2017, [Predictive State Recurrent Neural Networks](https://proceedings.neurips.cc/paper_files/paper/2017/hash/2bb0502c80b7432eee4c5847a5fd077b-Abstract.html) | Defines state as conditional expectations of features of future observations; presents kernel-embedding PSR filtering and a bilinear neural update. | K1-A's future-feature mean is the same representational construction at a finite feature/block choice. | Direct prior art for learned neural predictive states and recurrent updates. A different feature map or normalization alone would not distinguish K1. |
| Still, 2014, [Information Bottleneck Approach to Predictive Inference](https://doi.org/10.3390/e16020968) | Uses an information bottleneck to compress the past while preserving information about the future; discusses recursive predictive filtering. | K1-B's memory-versus-prediction objective is the past-future information bottleneck, including its recursive direction. | Direct prior art for the stated objective and recursive compression problem. |
| Hahn and Futrell, 2019, [Estimating Predictive Rate-Distortion Curves via Neural Variational Inference](https://doi.org/10.3390/e21070640) | Defines predictive rate-distortion between information retained from the past and prediction of the future, and estimates it with neural encoders and predictors. | K1-B's objective is predictive rate-distortion under a different notation. | Exact objective-level overlap. Any new work must contribute beyond the objective and define a new update/resource theorem. |
| Marzen and Crutchfield, 2016, [Predictive Rate-Distortion for Infinite-Order Markov Processes](https://doi.org/10.1007/s10955-016-1520-1) | Reformulates predictive rate-distortion through forward- and reverse-time causal states for finite- and infinite-order processes. | K1-B uses the same predictive compression target. | Relevant prior art; publisher abstract inspected, full text unavailable in this pass. |
| Tamás and Csáji, 2024, [Recursive Estimation of Conditional Kernel Mean Embeddings](https://www.jmlr.org/papers/v25/23-0168.html) | Gives a recursive estimator for the conditional kernel mean map with weak and strong consistency results. | K1-A concerns a recursive history-conditioned kernel mean state. | Adjacent prior art on recursive conditional embeddings. It is not asserted to be identical to a learned sequence architecture. |

## Finite-state prediction and recursive-memory capacity

These works are relevant to K2's finite-state predictive-law packing bound.
K2 is only the elementary fixed-horizon total-variation packing argument
recorded in `candidates/K2/RESOURCE_BOUND.md`; none of these sources is
claimed to be fully equivalent to that short proposition, and the proposition
is not treated as a new algorithm.

| Work | Contribution and mathematical mechanism | Relation to K2 | Conflict and access |
| --- | --- | --- | --- |
| Feder, Merhav, and Gutman, 1992, [Universal Prediction of Individual Sequences](https://doi.org/10.1109/18.144706) | Defines finite-state predictability and proves universal sequential schemes attain it. | Establishes finite-state prediction as a resource-limited prediction problem. | Broad prior art; publisher abstract and primary author-hosted paper record inspected, not a TV-packing theorem. |
| Meron and Feder, 2004, [Finite-Memory Universal Prediction of Individual Sequences](https://doi.org/10.1109/TIT.2004.830749) | Bounds asymptotic regret for deterministic or randomized finite-state predictors as a function of state count, under several losses and comparison classes. | Direct prior art for state-count versus predictive-performance analysis. | Not the same fixed-horizon worst-case TV statement. The DOI full-text endpoint was robot-blocked; the Tel Aviv University author-affiliated record confirmed metadata and abstract, and an academic repository exposed paper text. The full proof was not independently checked in this pass. |
| Dar and Feder, 2014, [Finite-Memory Prediction as Well as the Empirical Mean](https://doi.org/10.1109/TIT.2014.2325819) | Studies state-count versus least-squares regret for continuous individual sequences; analyzes exponential-decaying-memory finite-state machines and a matching asymptotic rate. | Relevant to finite memory and prediction error, including decay-based state machines. | Different loss, process model, and bound from K2. Author-affiliated abstract/record inspected; full primary text was not audited in this pass. |
| Robert Jenkinson Alvarez, 2026, [Prediction Is Not a Sufficient Memory State](https://arxiv.org/abs/2610.13881) | arXiv:2610.13881v1, submitted 2026-10-09. Studies continuation-identifiable evidence for cumulative learning and kernel attention; gives a task-specific finite-bit average-error law for one-update ridge regression, exact kernel-attention continuation-state results, and Lemma 11's invariance-of-domain lower bound for continuous encoders of open, continuation-distinguishable history families. | Directly relevant to predictive versus update-sufficient memory, finite-precision state capacity, and the topological dimension argument used in the fixed-state characteristicness note. The latter's proof is a narrow application of this established open-family obstruction when kernel sections distinguish histories; it is not a new dimension-bound technique. | The paper's ridge, attention, and task-specific results do not assert an induced characteristic history kernel. Full arXiv HTML is available; this pass inspected the abstract, Lemma 11, Appendix A.1, and scope statements. Preprint; not independently reproduced or peer-reviewed here. |
| Pengbin Feng and Chunlei Meng, 2026, [Recursive Memory for Prediction and Generation](https://arxiv.org/abs/2611.13760) | arXiv:2611.13760v1, submitted 2026-11-10. Distinguishes future-event queries from recursive generation; uses a predictor-quantization converse and KL chain rule, with finite-state bounds for positive hidden Markov sources and moving-window statistics. | Very close to the distinction between answering a current horizon and retaining enough state for successive updates or generated tokens. | The paper's source- and loss-specific KL bounds are not identical to K2's generic one-shot TV packing inequality. Abstract, introduction, and the finite-recursive-prediction and predictor-quantization theorem statements were inspected. Preprint; not independently reproduced or peer-reviewed here. |
| Yuheng Song, 2026, [The Cost of Long Memory: State, Context, and Stability Complexity in Sequence Models](https://arxiv.org/abs/2610.08816) | arXiv:2610.08816v2, revised 2026-11-25. Gives matching state/forecast-risk bounds for a stable scalar algebraic-memory target and a specified class of finite-context linear-state kernels; also analyzes fractional-memory and contraction constraints. | Directly relevant to target-specific state-dimension versus forecast-quality trade-offs. | It is not a general finite-bit encoder result and does not imply K2's generic proposition. Abstract, resource definitions, main state theorem, and limitations were inspected. Preprint; not independently reproduced or peer-reviewed here. |

## Assessment

K0 follows directly from the elementary state-space recurrence

    s_t = A s_(t-1) + B x_t,  y_t = C s_t + D x_t

by choosing A = diag(λ), B = I, C = I, D = 0. It is also an invertibly
rescaled, per-channel simple exponential smoother and a restricted diagonal
linear RNN. More directly, it is a restricted n = 1 instance of the
sequence-kernel-derived recurrent module of Lei et al. (2017). When K0's decay
is tied across channels, its recurrence also lies in the linear memory-update
subcase of the recurrent kernel machine of Liang et al. (2019). These are
mathematical relationships, not merely surface similarities. The
cumulative-average boundary additionally overlaps with the Average Attention
Network's causal average operation, although that boundary is not part of K0's
strict learned parameter domain. K0 is therefore rejected as a novel KSKBL
candidate. This finding does not imply that K0's complete network is identical
to the full String Kernel NN, S4, S4D, DLR, Mega, or Average Attention.

The K1 review reaches a separate conclusion. A characteristic embedding of a
finite conditional future is predictive sufficiency in RKHS form, already
covered in principle by HSE-PSRs and PSRNNs; a marginal finite-horizon
embedding also fails to define a closed recursive update in general. An
all-horizon predictive equivalence class is established PSR/causal-state
machinery. A memory-versus-prediction mutual-information objective is
predictive rate-distortion / past-future information bottleneck. K1-A, K1-B,
and K1-C are therefore rejected as current originality candidates. The
executed counterexample is documented in candidates/K1/DERIVATION.md.

The comparison above is a targeted first pass. It does not cover all related
work, alternative names, patents, or unpublished research. No conclusion about
global originality follows from this document.

The 2026 Kernel Ridge Attention entry is an arXiv preprint posted on
2026-11-18. Its full HTML paper was inspected for the mechanism summary above;
its reported experiments and claims have not been independently reproduced.

### Access notes

The Brown and Meyer publisher record exposes the exponential-smoothing
definition and bibliographic metadata; its full paper was not independently
accessed in this review. Mechanism sections were inspected in the primary
papers for Lei et al. (2017), the two NeurIPS 2019 kernel papers, Pandey et al.
(2022), Movahedi et al. (2025), and the KRA preprint. Primary records or
abstracts were checked for Hermans and Schrauwen (2012), the recurrent GP,
Kernel Memory Networks, and the biological-kernel work. Entries identified as
abstract or primary-record checks were not treated as full-text reviews.

The arXiv v2 record and full text for Lattice were checked. The NeurIPS 2025
publisher record for OHSVGP and the arXiv abstract for MaRK were checked. The
SelectLTI OpenReview PDF was inspected in the prior pass; its automated PDF
endpoint returned a browser-verification page during the current recheck. Treat
SelectLTI's paper-level details as requiring direct human verification before
publication. These checks do not establish exhaustive coverage.

The full arXiv HTML texts for Keyless Attention (v3) and Interdomain Attention
(v2) were inspected. The Scientific Reports article on Contextual Priority
Attention and the ACL Anthology record for MemSizer were also inspected. None
of these works was reimplemented, and their reported experiments were not
reproduced.

For the K1 pass, the primary full texts inspected were Song et al. (2009),
Boots et al. (2013), Downey et al. (2017), Still (2014), and Hahn and Futrell
(2019). The NeurIPS record and paper for Littman et al. (2001) were inspected.
The primary record and abstract for Shalizi and Crutchfield (2001) were
inspected; a full-text audit remains open. The publisher records and relevant
sections for Tamás and Csáji (2024) were inspected. The Marzen and Crutchfield
(2016) publisher abstract was inspected, but its full text was not accessible
in this pass. No third-party code, data, or figures were used. The inspected
papers' reported empirical results were not reproduced.

### Supplemental K1/K2 search: 2026-12-04

| Work | Contribution checked in the primary source | Relation to current candidates | Scope |
| --- | --- | --- | --- |
| Nicolas Brodu and James P. Crutchfield, [Discovering Causal Structure with Reproducing-Kernel Hilbert Space ε-Machines](https://arxiv.org/abs/2011.14821), arXiv:2011.14821 | Combines computational mechanics' predictive-equivalence causal states with RKHS inference, estimates causal-state evolution, and predicts through an RKHS functional map. | Direct conceptual overlap with K1-C's predictive quotient and the proposed kernelized predictive-state direction. | Preprint first submitted in 2020; the current manuscript text is dated 2026-03-22. It is not the same fixed-horizon marginal feature state as K1-A, and no identity with a complete KSKBL architecture is claimed. |
| Yi Wang and Linglong Dai, [From Source Reconstruction to Predictive State Preservation](https://arxiv.org/abs/2609.01131), arXiv:2609.01131 | Defines the conditional law of a specified future as a sufficient and minimal predictive state; derives the log-loss information identity and discusses recursive closure when a fixed target window shifts. | Direct formulation-level overlap with K1-A's finite-horizon predictive law, K1-B's conditional-information identity, and the known limitation that a fixed-horizon state may not update recursively. | 2026 preprint in predictive communication/rate-distortion, not a kernel sequence-learning architecture; not independently reproduced. |
| Pengbin Feng and Chunlei Meng, [Recursive Memory for Prediction and Generation](https://arxiv.org/abs/2611.13760), arXiv:2611.13760 | The inspected primary text states that a K-state generator supplies at most K next-symbol laws per step and uses the KL chain rule to accumulate quantization errors. | Close prior art on recursive memory and state-limited predictive laws; reinforces the need to distinguish current-horizon sufficiency from update-sufficient memory. | It studies accumulated KL for sequential generation under specified settings, not K2's generic fixed-horizon worst-case TV packing inequality. Preprint; not independently reproduced. |

The targeted search did not locate an identical prior statement of K2's exact
fixed-horizon TV packing proposition. The proposition nevertheless remains a
direct consequence of pigeonhole counting and the triangle inequality. A
failure to find the same statement is not evidence of originality; the result
is retained as a generic design constraint only.
### K2 adjacent-field sources checked: 2026-12-05

| Work | Contribution | Relation to K2 | Classification |
| --- | --- | --- | --- |
| Yury Polyanskiy and Yihong Wu, [Information Theory: From Coding to Learning](https://www.cambridge.org/highereducation/books/information-theory/CFF2F02ED54398148B7D8AA26E55B2BC/metric-entropy/C4BB7BCC904D20FCCB7803FEA14CF2E7), Chapter 27 | Treats deterministic worst-case quantization using covering and packing numbers. | Supplies the generic metric-entropy framework for K2's codebook argument; it does not formulate the sequence-prediction application. | Generic mathematical foundation; no KSKBL mechanism. |
| Jayakumar Subramanian and Aditya Mahajan, [Approximate information state for partially observed systems](https://doi.org/10.1109/CDC40024.2019.9029898) | Defines compressed history information states, approximate next-step prediction in total variation (among other metrics), recursive state evolution, and performance bounds. | One-step version is close to K2's compressed-history prediction setting. The paper develops approximate dynamic programming, not the K2 packing lower bound. | Strongly adjacent prior art; theorem not identical. |
| Hao Wu and Frank Noé, [Probability Distance Based Compression of Hidden Markov Models](https://doi.org/10.1137/090774161) | Compresses discrete HMMs using total-variation distance between observation-sequence laws and fuzzy partitions of hidden states. | Direct prior art for finite-state stochastic sequence compression under a TV fidelity criterion. | Model-reduction algorithm; not K2's generic code-counting lemma. |
| Stefan Kiefer and Björn Wachter, [Stability and Complexity of Minimising Probabilistic Automata](https://arxiv.org/abs/1404.6673) | Gives stable automata minimization and bounded-error lossy minimization for weighted automata; analyzes exact probabilistic-automata minimization complexity. | Related to finite-state, bounded-error representation reduction. | Adjacent automata result; not the same predictive-law packing statement. |
| Gaoang Bian and Alessandro Abate, [On the Relationship between Bisimulation and Trace Equivalence in an Approximate Probabilistic Context](https://arxiv.org/abs/1701.04547) | Establishes finite-horizon trace-distance bounds in total variation from approximate probabilistic bisimulation. | Related to approximating finite-horizon stochastic sequence behavior under state abstractions. | Related upper-bound and abstraction theory; not K2's lower bound. |

The exact K2 statement was not found in these works. Their existence narrows
the novelty space: K2 is a generic metric covering consequence in a mature
literature on rate-distortion, approximate predictive states, and stochastic
model compression.

### K2 predictive-state and predictive rate-distortion sources: 2026-12-05

| Work | Contribution checked in the primary source | Relation to K2 | Classification |
| --- | --- | --- | --- |
| Sarah E. Marzen and James P. Crutchfield, [Predictive Rate-Distortion for Infinite-Order Markov Processes](https://doi.org/10.1007/s10955-016-1520-1), 2016 | Defines distortion between the true conditional future law given the past and the future law given a compressed representation, and minimizes information rate under expected distortion. The inspected full text gives a general distribution-distortion form and a result for f-divergences; it does not explicitly name L1 or TV. On a finite alphabet, TV is an f-divergence, so its admissibility is a mathematical instantiation of the general class. | Closest formulation-level overlap. K2 has a free decoder law, while the cited reconstruction law is induced by the source and representation; K2 also uses fixed-horizon worst-case error and a hard deterministic state count. | Strong overlap in predictive target and distortion family, but not identical feasible problems, theorem, or algorithm. Full text inspected. |
| Michael L. Littman, Richard S. Sutton, and Satinder Singh, [Predictive Representations of State](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html), NeurIPS 2001 | Represents dynamical state through predictions of future tests and develops linear predictive state representations. | Establishes prediction-defined states as prior art; K2 uses a family of finite-horizon future laws as the metric space for a lower bound. | Representation-level overlap; no K2 theorem match claimed. Conference abstract inspected. |
| Britton Wolfe, Michael R. James, and Satinder Singh, [Approximate Predictive State Representations](https://doi.org/10.1145/1402383.1402437), AAMAS 2008 | Develops compact approximate predictive states and bounds their prediction error under specified update conditions. | Related to lossy predictive state compression, but uses a controlled system/test model and update analysis rather than an arbitrary-family worst-case TV packing bound. | Adjacent predictive-state result. Full paper inspected. |
| Jayakumar Subramanian, Amit Sinha, Raihan Seraj, and Aditya Mahajan, [Approximate Information State for Approximate Planning and Reinforcement Learning in Partially Observed Systems](https://jmlr.org/papers/v23/20-1165.html), JMLR 2022 | Defines approximate history compression using reward and successor-state prediction conditions measured by IPMs, including total variation, and derives planning guarantees. | Adds a recursive control setting with transition and reward structure absent from K2. | Strongly adjacent; not K2's capacity proposition. Full paper inspected. |

Marzen and Crutchfield provide the most direct evidence that compressing
history to preserve conditional future distributions is an established
research problem. Their paper defines distortion generally between the two
conditional laws and gives a result for f-divergences. Although the inspected
text does not explicitly name L1 or TV, TV on a finite alphabet is an
f-divergence and is therefore a mathematical instance of the general form.
K2 allows an arbitrary decoder law where their reconstruction law is induced
by the source and representation. K2 also replaces expected rate-distortion
with a deterministic, finite-horizon, worst-case code-size constraint. This
is close formulation-level prior art, not an equation-level match or a KSKBL
mechanism.

### K2 finite-horizon realization sources: 2026-12-05

| Work | Contribution checked in the primary source | Relation to K2 | Classification |
| --- | --- | --- | --- |
| Paweł Wieczyński, [Identifiability of finite-state epsilon-machines from finite summaries](https://arxiv.org/abs/2609.06735), 2026 preprint | Gives exact finite-block-law identifiability horizons for exact finite-state generator epsilon-machines using synchronization and predictive-separation radii. | Related to finite-horizon conditional prediction tables and exact predictive-state equivalence. It assumes equality of laws and compares structured generators; K2 gives a worst-case approximate-TV cardinality lower bound for an arbitrary law family. | Adjacent exact-identifiability theorem, not an approximate packing result. Preprint; peer-review status not verified. |
| Franz Kiraly and Harald Oberhauser, [Kernels for Sequentially Ordered Data](https://www.jmlr.org/papers/v20/16-314.html), JMLR 2019 | Develops sequence kernels with ordered tensor cross-moment feature maps. | K3's ordered pair tensor is a degree-two ordered feature; its antisymmetric matrix is a fixed projection. | Core feature overlap; K3 is rejected as a novel core. Paper abstract and feature formulation inspected. |
| Clara Lacroce, Borja Balle, Prakash Panangaden, and Guillaume Rabusseau, [Optimal approximate minimization of one-letter weighted finite automata](https://doi.org/10.1017/S0960129524000276), 2024 | Solves state-budgeted optimal approximation for real weighted automata over a one-letter alphabet using Hankel-operator spectral norm and bounds the induced function error. | Directly studies state count versus sequence-behavior error, but with a structured WFA, unary alphabet, and spectral/l2 metrics rather than K2's conditional future laws and worst-case TV. | Strongly adjacent state-compression theory; not K2's proposition. Full text inspected. |

## K7 recursive filtering and quantized beliefs

| Work | Contribution and mathematical mechanism | Relation to K7 | Classification and access |
| --- | --- | --- | --- |
| Pengbin Feng and Chunlei Meng, 2026, [Recursive Memory for Prediction and Generation](https://arxiv.org/abs/2611.13760) | For a positive-transition finite-state HMM, defines the predictive-belief filter \(\Psi_y(u)=uD_yP/(uD_y\mathbf{1})\). It constructs finite-state recursive filters by rounding beliefs in Hilbert's projective metric and uses Birkhoff contraction to bound accumulated rounding error. It separately analyzes the greater precision needed for deterministic-state autoregressive generation under total loss. | Direct overlap with K7's defining Bayesian update followed by finite-codebook quantization and predictive readout. The same Hilbert quantizer is the same construction; substituting Hellinger geometry is a metric variation. | Strong, mechanism-level prior art. Official arXiv HTML inspected, including Theorems 3.1–3.3, 4.1–4.3 and Appendices A.1/A.4. Preprint; results not independently reproduced. |
| Reginald Zhiyan Chen, Heng-Sheng Chang, and Prashant G. Mehta, 2026, [Differentiable Filtering for Learning Hidden Markov Models](https://proceedings.mlr.press/v331/chen26c.html), L4DC 2026, PMLR 331:1035–1054 | Belief Net expresses the HMM forward filter as a structured causal neural network and learns initial, transition, and emission parameters by stochastic gradient descent on autoregressive next-observation prediction. | Direct overlap with K7's proposed learning objective and trainable HMM filter. Combining this learner with finite filter quantization composes known mechanisms. | Strong learning-mechanism prior art. Official PMLR record and abstract inspected; full paper was not independently reproduced. |
| Gilles Pagès and Huyên Pham, 2005, [Optimal quantization methods for nonlinear filtering with discrete-time observations](https://doi.org/10.3150/bj/1130077599), *Bernoulli* 11(5):893–932 | Develops finite-grid quantization methods for recursively computed nonlinear filters and analyzes approximation error. | Establishes earlier filter-quantization methods. It is not the same HMM learning architecture as K7, but the use of a finite grid to approximate a recursively updated belief is established. | Adjacent-to-direct filtering prior art. Project Euclid full-text PDF accessed. |
| Hyung-Jin Yoon and Hunmin Kim, 2026, [Finite Reliability Representations: Noise-Calibrated Belief-Space Covers for Reliable Decision-Making](https://arxiv.org/abs/2607.04019) | Defines reliability covers for belief spaces and distinguishes Bayesian filtering maps from predictive observation laws and controlled belief transitions; cautions that arbitrary fixed-observation Bayesian updates need not be globally contractive. | Relevant to K7's unproved assumption that changing the quantizer metric to Hellinger retains a uniform contraction/error recursion. The task is decision-making, not sequence learning. | Mathematical caution, not an equivalent algorithm. Official arXiv abstract inspected; full text not inspected in this pass. |

The K7 recurrence can be mathematically stated, but its Hellinger kernel
\(k(u,v)=\langle\sqrt u,\sqrt v\rangle\) is a standard feature-map kernel
on beliefs. It neither changes the HMM filter nor supplies a new sequence
learning objective. No metric-specific Hellinger stability theorem was
derived. The candidate was rejected as a KSKBL core before implementation;
this targeted screen is not an exhaustive literature or patent search.

## Recurrent kernel states and bounded memory

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Haijin Fan and Qing Song, 2014, [A linear recurrent kernel online learning algorithm with sparse updates](https://doi.org/10.1016/j.neunet.2013.11.011), *Neural Networks* 50:142–153 | The abstract describes a recurrent term in the current-output estimate, reuse of past information through a recurrent-gradient term, error-dependent hybrid recurrent training, and a data-dependent learning rate that becomes zero when its convergence condition is violated. | Direct prior art for recurrent feedback and selectively sparse online kernel updates. Recasting recurrent-gradient reuse or an error-conditioned update switch as a new learning rule is insufficient without a distinct objective, derivation, and capability. | PubMed bibliographic record with abstract inspected; full equations and full text were not inspected. |
| Haijin Fan, Qing Song, Xulei Yang, and Zhao Xu, 2015, [Kernel online learning algorithm with state feedbacks](https://doi.org/10.1016/j.knosys.2015.07.001), *Knowledge-Based Systems* 89:173–180 | The state recurrent kernel online learning (SRKOL) method feeds the previous kernel hidden-state vector into the next step and jointly adapts the kernel and recurrent weights online. Its introduction contrasts this feedback source with the previous-output feedback in LRKOL and contrasts joint adaptation with separate parameter training. | Direct precedent for kernel-feature state feedback and online recurrent kernel learning. A new recurrent kernel state, changing the feedback source, or jointly adapting kernel/recurrent weights is not novel by itself. | Publisher-indexed abstract and introduction excerpt inspected, including the method-section description; direct page access failed and the indexed mathematical equations were truncated. Full text remains unavailable. |
| Ji Zhao, Jiaming Liu, Qiang Li, Lingli Tang, and Hongbin Zhang, 2024, [Random Fourier features based nonlinear recurrent kernel normalized LMS algorithm with multiple feedbacks](https://doi.org/10.1016/j.isatra.2024.10.014), *ISA Transactions* 155:217–227 | For regressor `u_i` and delayed desired-output vector `d_{r,i} = [d_{i-1}, ..., d_{i-r}]^T`, the indexed equations concatenate separate Gaussian random Fourier feature maps `z_i = [z_1(u_i); z_2(d_{r,i})]`. The output is `hat_y_i = Omega_{i-1}^T z_i`; the finite feature weight uses the normalized LMS update `Omega_i = Omega_{i-1} + eta * e_i * z_i / (epsilon + ||z_i||^2)`. | Direct prior art for combining nonlinear multiple-delay output feedback, finite-dimensional kernel feature approximation, and fixed-dimensional online learning. These ingredients alone cannot establish a new KSKBL core. The paper is an online scalar time-series adaptive filter; this is not asserted to be mathematically identical to a general offline-trained neural sequence architecture. | Publisher-indexed excerpts expose the abstract, formulation, random-feature map, update, and part of the convergence section. The publisher page itself was inaccessible, so the full paper and reported experiments were not independently reviewed or reproduced. |
| Ji Zhao, Peng Chen, and Qiang Li, [A generalized maximum correntropy based multi-state recurrent kernel online learning algorithm](https://doi.org/10.1016/j.sigpro.2026.110878), *Signal Processing* 251, article 110878 (issue dated February 2027) | The publisher abstract describes a kernel online learner that feeds back state information from multiple previous moments, uses a generalized maximum correntropy objective for non-Gaussian noise, and jointly adapts kernel and recurrent weights. It reports a Lyapunov convergence analysis. | Direct mechanism-level prior art against claiming multi-state recurrent kernel feedback, robust correntropy training, or their generic combination as a new core. The paper's online filtering/regression setting is not asserted identical to a general offline-trained vector-valued sequence architecture. | ScienceDirect publisher record and indexed abstract/introduction inspected on 2026-12-05. A targeted exact-title/PDF search found no openly accessible author copy; a third-party listing exposed only the abstract and a paid article-delivery offer. The issue date is February 2027; an explicit online-publication date and the method's full equations were not available in the inspected record. Treat it as a publicly indexed, highly relevant prior-art boundary as of this search, but do not make equation-level equivalence claims. Full text and experiments were not independently reviewed or reproduced. |
| Steven Van Vaerenbergh, Ignacio Santamaría, Weifeng Liu, and José C. Príncipe, 2010, [Fixed-budget kernel recursive least-squares](https://doi.org/10.1109/ICASSP.2010.5495350), ICASSP 2010, 1882–1885 | Updates the KRLS solution as a new support point is added and a selected point is pruned, maintaining a fixed dictionary budget for nonlinear online mapping and tracking. | Direct precedent for kernel-based online learning under a fixed support/memory budget. It is not a neural sequence architecture, but the finite-budget kernel-learning ingredient is established. | Author-hosted full paper inspected. |
| M. F. Shakib, Roland Tóth, A. Y. Pogromskiy, A. Pavlov, and Nathan van de Wouw, 2024, [Kernel-based learning of stable nonlinear state-space models](https://doi.org/10.1109/CDC49753.2023.10383312), CDC 2023, 2897–2902 | Learns nonlinear state-transition and output maps in a kernel-based state-space model and imposes convergence stability over compact invariant sets through convex constraints. | Directly relevant to kernel-based nonlinear state-space learning and the use of mathematical stability constraints. It targets system identification and does not establish a token sequence architecture. | Published-version PDF inspected. |

These papers solve different problems and are not asserted to be equivalent
to one another or to any complete KSKBL design. Collectively, they make the
generic combination “kernel features + recurrent feedback + bounded support
or stability constraints” insufficient as an originality argument. Any
future candidate in this area must define a distinct sequence-learning
objective and operator, then show a capability not supplied by the closest
individual mechanisms or their standard combination. This screen is
targeted. The Fan et al. records support mechanism-level prior-art findings,
not equation-level identity claims; their full texts and update equations
were not inspected in this pass.

## Adaptive kernel subspaces and online eigenspace updates

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Kan Li and José C. Príncipe, [Online filtering in kernel adaptive principal subspace](https://doi.org/10.1016/j.sigpro.2026.110552), *Signal Processing* 245, article 110552 (2026) | The publisher abstract and introduction describe KAPS, which represents RKHS functions with a compact Euclidean subspace based on dominant kernel-operator eigenfunctions. Its iSPEED procedure incrementally updates the eigenbasis after new samples using a rank-one Gram-matrix eigendecomposition update while keeping filter coefficients consistent; siSPEED adds a novelty-selected compact dictionary. The subspace features feed classical LMS or RLS filtering. | Direct prior art against claiming adaptive RKHS principal subspaces, online eigenspace/kernel-feature updates, novelty-selected kernel dictionaries, or their generic use in online filtering as a KSKBL contribution. KAPS addresses online scalar kernel adaptive filtering and is not asserted identical to a differentiable vector-valued neural sequence architecture. | ScienceDirect publisher-indexed abstract and introduction inspected on 2026-12-05. The issue is dated August 2026. The method equations were not inspected in this review, so no equation-level equivalence or independent complexity verification is claimed. |

## Volterra and next-generation reservoir kernels

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Lukas Gonon, Lyudmila Grigoryeva, and Juan-Pablo Ortega, [Reservoir kernels and Volterra series](https://doi.org/10.1109/TNNLS.2025.3630143), *IEEE Transactions on Neural Networks and Learning Systems*, 37(5):2181–2192 (2026) | Constructs a positive-definite sequence kernel from an infinite-dimensional tensor-algebra feature map. The kernel has an explicit recursive Gram update and a universality result for bounded-input causal, time-invariant fading-memory filters. | Direct prior art for recursively computable kernels over ordered sequence histories and high-order interactions. Its sample-Gram estimator is not a fixed-size, differentiable neural state update. | Institutional full-text preprint inspected; final journal metadata and DOI confirmed in the institutional record. The final published text was not compared line by line. No results were reproduced. |
| Lyudmila Grigoryeva, Hannah Lim Jing Ting, and Juan-Pablo Ortega, [Infinite-dimensional next-generation reservoir computing](https://arxiv.org/abs/2412.09800), arXiv:2412.09800 (2024) | Shows finite-lag, finite-degree next-generation reservoir computing is equivalent to polynomial-kernel ridge regression, then extends the construction to Volterra kernels with unbounded lags and polynomial degrees. The paper reports O(n²d) Gram construction and O(nd) per-step prediction for its stated Volterra estimator. | Direct prior art for kernelizing polynomial history features and using universal sequence kernels. The estimator is sample-based kernel ridge regression, not a fixed-size trainable neural recurrence. | Official arXiv full HTML inspected. Preprint status; numerical results were not reproduced. |

These works close off generic novelty claims based on recursive kernel
evaluation, ordered high-order history interactions, or sequence-wide RKHSs.
The Volterra feature map is infinite-dimensional even though kernel values
are computed by recursion. A future proposal must distinguish its state
object, learning rule, and resource guarantees from both this kernel
estimator and finite-state recurrent kernel learning. Truncating the
Volterra expansion, making its parameters trainable, or placing it inside a
neural block would require a separate contribution argument; those changes
alone do not establish one. This is a targeted screen, not an exhaustive
search.

### Equation-level comparison

Using the notation of the inspected arXiv exposition, for bounded histories
and parameters satisfying θ²M² < 1 and 0 < λ < sqrt(1 − θ²M²), the
Volterra sequence kernel obeys

    K(z, z') = 1 + λ² K(T₁z, T₁z') / (1 − θ²⟨z₀, z'₀⟩).

Here T₁ removes the current item and the inner product couples the current
items of a pair of histories. The recursion is a contraction in the kernel
value under the stated parameter condition and follows from an
infinite-dimensional tensor-state feature map. For a dataset of n prefixes,
the cited NG-RC exposition reports O(n²d) work to form the Volterra Gram
matrix and O(nd) work per predicted step, with d the input dimension.
Those are sample-kernel costs; they do not establish fixed-H neural-state
costs. The recursion and these complexity claims are cited prior results,
not KSKBL derivations.

## Related reservoir-family universality

| Work | Contribution | Relation to the finite-rank constraint | Access |
| --- | --- | --- | --- |
| Lyudmila Grigoryeva and Juan-Pablo Ortega, [Universal discrete-time reservoir computers with stochastic inputs and linear readouts using non-homogeneous state-affine systems](https://www.jmlr.org/papers/v19/18-020.html), *Journal of Machine Learning Research* 19 (2018):1–40 | Proves universality results for families of causal fading-memory reservoir systems. The paper covers reservoir families with nonlinear readouts and a restricted non-homogeneous state-affine family with linear readouts; state dimension N varies across the family. | This is not a counterexample to the finite-rank constraint: universality is a property of a family with varying dimension (and, in one result, nonlinear readouts), not one fixed finite-dimensional linear feature map. It is a relevant prior result against overgeneralizing the constraint to all finite-state neural architectures. | Official JMLR full text inspected. Results not reproduced. |


## Dynamic kernels induced by recurrent feature states

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Peter Tino, [Dynamical Systems as Temporal Feature Spaces](https://jmlr.org/papers/v21/19-589.html), *Journal of Machine Learning Research* 21(44):1–42 (2020) | For a contractive linear reservoir x_t = W x_(t−1) + w u_t, represents a finite input history by φ(u) = Σ_i u_i W^(i−1)w and defines its temporal kernel as K(u,v) = ⟨φ(u), φ(v)⟩. It analyzes kernel-memory motifs for random, symmetric, and cycle couplings and bounds dependence on the initial state. | Direct prior art for interpreting a recurrent causal state as a positive-definite sequence feature map and using its inner product as a kernel. The reservoir transition is fixed in the analyzed construction; it is not identical to a learned KSKBL core. | Official JMLR full text inspected, including the state feature map and kernel definition. No results were reproduced. |
| Maruan Al-Shedivat, Andrew Gordon Wilson, Yunus Saatchi, Zhiting Hu, and Eric P. Xing, [Learning Scalable Deep Kernels with Recurrent Structure](https://jmlr.org/papers/v18/16-498.html), *Journal of Machine Learning Research* 18(82):1–37 (2017) | Defines a sequence kernel by pulling a base kernel back through a recurrent sequence embedding: k_tilde(x,x') = k(φ_W(x), φ_W(x')). The recurrent map can be an LSTM; training jointly optimizes recurrent weights and kernel hyperparameters under Gaussian-process negative log marginal likelihood. The paper develops semi-stochastic optimization and scalable GP structure. | Direct prior art for a learned recurrent sequence representation participating in a positive-definite kernel and explicit kernel-based learning objective. It uses a sample-level Gaussian process and does not establish equivalence to a fixed-state KSKBL implementation. | Official JMLR full text inspected, including the kernel pullback and joint marginal-likelihood objective. Reported experiments were not reproduced. |

These sources mean that neither “the recurrent state is a sequence feature” nor
“take an inner product or base kernel over learned recurrent sequence
features” is a sufficient KSKBL contribution. The constructions differ in
their state, estimator, objective, and resource profile; they are not
asserted to be identical to a complete KSKBL architecture. Any future
candidate must identify its own learning problem and demonstrate a
falsifiable property outside these established mechanisms.

## Mathematical foundations for fixed-state identity constraints

| Work | Established result used here | Relation to the design constraint | Access |
| --- | --- | --- | --- |
| L. E. J. Brouwer, [Beweis der Invarianz des n-dimensionalen Gebiets](https://gdz.sub.uni-goettingen.de/id/PPN235181684_0071?tify=%7B%22pages%22%3A%5B319%5D%7D), *Mathematische Annalen* 71, 305–313 (issue metadata labels 1912) | Invariance of domain: an injective continuous map from an open subset of \(\mathbb{R}^m\) into \(\mathbb{R}^m\) has open image. | Composing an injection from an open \(\mathbb{R}^m\) domain into a lower-dimensional \(\mathbb{R}^H\), \(H<m\), with the standard inclusion contradicts invariance of domain because the image lies in a subspace with empty interior. This is a standard theorem application, not sequence-model prior art or a KSKBL contribution. | Original journal scan hosted by Göttingen Digitalization Center inspected. |
| Bharath K. Sriperumbudur, Arthur Gretton, Kenji Fukumizu, Bernhard Schölkopf, and Gert R. G. Lanckriet, [Hilbert Space Embeddings and Metrics on Probability Measures](https://www.jmlr.org/papers/v11/sriperumbudur10a.html), *Journal of Machine Learning Research* 11 (2010): 1517–1561 | Defines characteristic kernels through injectivity of the probability-measure mean embedding. | Supplies the standard implication that equal embeddings of two Dirac measures contradict characteristicness. The paper is not about fixed-state sequence models. | Official JMLR article page and full text inspected; no result was reproduced. |

## Nonstationary prediction and adaptive forgetting

| Work | Contribution and mathematical mechanism | Relation to KSKBL design space | Classification and access |
| --- | --- | --- | --- |
| Christopher Xie, Avleen Bijral, and Juan Lavista Ferres, [NonSTOP: A NonSTationary Online Prediction Method for Time Series](https://arxiv.org/abs/1611.02365), arXiv:1611.02365v4 (2018) | Runs online predictors on transformed time series and combines transformation/model experts with weighted majority. Experts cover choices such as trend and seasonal transforms; the paper gives regret analyses for the specified forecasting setting. | Direct prior art for online selection among transformation/predictor alternatives to handle nonstationarity. It does not define a generic differentiable neural sequence-layer state. | Primary arXiv full text inspected, including the meta-algorithm description. Results were not reproduced. |
| Shahriar Hasnat Kazi, Niall Adams, and Edward A. K. Cohen, [Online Spectral Density Estimation](https://doi.org/10.1080/10618600.2025.2603582), *Journal of Computational and Graphical Statistics* 35(3) (2026): 1166–1176 | For fixed forgetting factor λ, maintains weighted Fourier sums `J_T(f; λ) = Σ_t λ^(T−t) X_t exp(−i2πft)` and normalization `C_T(λ) = Σ_t λ^(2(T−t))`, with updates `J_(T+1) = λJ_T + X_(T+1)exp(−i2πf(T+1))` and `C_(T+1) = λ² C_T + 1`. The paper also adapts the forgetting factor using a Whittle-likelihood objective for online spectral estimation. | Direct prior art for fixed-memory, fixed-frequency streaming summaries with adaptive forgetting. The target is spectral estimation for time series, not a general token predictor or neural sequence architecture. A frequency-grid summary is constant in time only when the grid size is fixed. | Publisher full-text PDF and the arXiv v1 full text inspected. The printed adaptive normalization update in Eq. (9) is inconsistent with the paper's own `C_T = Σ h_t²` definition: that definition implies `C_(T+1) = λ_T² C_T + 1`, while Eq. (9) prints `λ_T C_T + 1`. This review does not rely on the inconsistent adaptive normalization equation. An erratum search was not performed. Results were not reproduced. |
| Jinhua Guo, Hao Chen, Jingxin Zhang, and Sheng Chen, [Structure Parameter Optimized Kernel Based Online Prediction with a Generalized Optimization Strategy for Nonstationary Time Series](https://arxiv.org/abs/2108.08180), arXiv:2108.08180 (2021; published in *IEEE Transactions on Signal Processing*, 2022, DOI [10.1109/TSP.2022.3175014](https://doi.org/10.1109/TSP.2022.3175014)) | Studies sparse online prediction in an RKHS, including kernel-dictionary selection, online kernel-weight updates, intermittent covariance-structure optimization, and multiple kernel-connection modes for tracking nonstationary dynamics. | Direct prior art against claiming online kernel dictionaries, adaptive kernel structure, or nonstationary kernel filtering alone as a KSKBL contribution. The reported abstract does not establish equivalence to a differentiable vector-valued neural sequence model. | Primary arXiv abstract and bibliographic metadata inspected. The publisher article is closed access in the inspected record and the method equations were not reviewed. No equation-level equivalence is claimed. |

This screen closes off generic adaptive forgetting, expert switching among
predefined transformations, and online adaptive kernel structure as standalone
novelty claims. It does not establish that any one of these complete methods is
equivalent to a KSKBL architecture. No new candidate or mechanism was produced
from this direction. Any later proposal must identify a task-level limitation,
derive its state and objective independently, and distinguish them from the
specific estimator or filter above. The search remains targeted and is not a
global novelty or patent search.
