# Repository and research index

This index maps the KSKBL source, research records, tests, experiment data,
and documented limitations. It separates implemented prototypes from
research goals and rejected candidates.

## Current status

KSKBL remains an experimental research project. No candidate has passed
originality review as a distinct KSKBL core. The current classifiers are
attributed prototypes based on established truncated-signature features
and related variants. The research log retains rejected candidates, prior-
art findings, raw results, and limitations.

The `v0.0.1` GitHub pre-release source snapshot is archived on Zenodo at
[10.5281/zenodo.24899866](https://doi.org/10.5281/zenodo.24899866). The
project-level research-framing contribution is documented separately from
any claim that a distinct KSKBL core algorithm has passed originality review.

| Question | Record |
| --- | --- |
| What has been researched and rejected? | [`PHASE_STATUS.md`](../research/PHASE_STATUS.md) and the candidate derivations listed below. |
| What is the working mathematical definition? | [`FOUNDATIONS.md`](../research/FOUNDATIONS.md). |
| What prior art was screened? | [`PRIOR_ART.md`](../research/PRIOR_ART.md) and the focused screens in the inventory. |
| What tests ran and what remains? | [`TEST_DATA_INDEX.md`](TEST_DATA_INDEX.md) and [`TEST_COVERAGE.md`](../research/TEST_COVERAGE.md). |
| Where are the pitfalls? | [`PITFALLS_INDEX.md`](../research/PITFALLS_INDEX.md) and [`PITFALLS.md`](../research/PITFALLS.md). |
| What has been released? | [`RELEASE_READINESS.md`](../research/RELEASE_READINESS.md); the v0.0.1 source snapshot has a GitHub pre-release and Zenodo DOI. |

## Start here

| Document | Use it to |
| --- | --- |
| [README.md](../README.md) | Project summary, current claims, and example. |
| [docs/WHITEPAPER.md](WHITEPAPER.md) | Public research whitepaper, evaluated prototypes, and limitations. |
| [research/PHASE_STATUS.md](../research/PHASE_STATUS.md) | Phase-by-phase work and acceptance status. |
| [research/RESEARCH_LOG.md](../research/RESEARCH_LOG.md) | Chronological research and validation record. |
| [research/SIMILARITY_AUDIT.md](../research/SIMILARITY_AUDIT.md) | Candidate overlap conclusions. |
| [research/PROVENANCE.md](../research/PROVENANCE.md) | Sources, tools, experiments, and limits. |
| [research/AI_USAGE.md](../research/AI_USAGE.md) | AI assistance disclosure and verification. |
| [research/TEST_EXECUTION_WORKFLOW.md](../research/TEST_EXECUTION_WORKFLOW.md) | Test planning and reporting process. |

## Research areas

- **Mathematical foundations:** `research/FOUNDATIONS.md`,
  `research/DESIGN_SPACE.md`, and the candidate derivations.
- **Originality and attribution:** `research/ORIGINALITY.md`,
  `research/PRIOR_ART.md`, `research/SIMILARITY_AUDIT.md`, and
  `research/PROVENANCE.md`.
- **Candidate history:** K0–K18 retain their recorded rejected status.
  E1–E4 are attributed or experimental variants, not approved original
  cores.
- **Pitfalls:** the source log preserves failed assumptions, overlap
  findings, proof errors, implementation mistakes, and controls.
- **Experiments:** scripts are under `experiments/synthetic/`; measured
  JSON records are under `results/`. They do not establish general
  performance claims.

## Complete document inventory

This table lists every Markdown document under `docs/` and `research/`,
including nested candidate derivations and prior-art screens.

| File | Document title |
| --- | --- |
| [docs/INDEX.md](INDEX.md) | Repository and research index |
| [docs/REPRODUCIBILITY.md](REPRODUCIBILITY.md) | Reproducibility |
| [docs/SIGNATURE_BASELINE.md](SIGNATURE_BASELINE.md) | Signature-feature baseline |
| [docs/STYLE_GUIDE.md](STYLE_GUIDE.md) | Project style guide |
| [docs/TEST_DATA_INDEX.md](TEST_DATA_INDEX.md) | Test and data index |
| [docs/WHITEPAPER.md](WHITEPAPER.md) | KSKBL research status and evaluated prototypes |
| [research/AI_USAGE.md](../research/AI_USAGE.md) | AI use disclosure |
| [research/ALGEBRAICALLY_PERIODIC_RNN_PRIOR_ART_SCREEN.md](../research/ALGEBRAICALLY_PERIODIC_RNN_PRIOR_ART_SCREEN.md) | Algebraically periodic RNN prior-art screen |
| [research/ALGORITHM_AND_MODEL_SYSTEM.md](../research/ALGORITHM_AND_MODEL_SYSTEM.md) | Algorithm and model system audit |
| [research/ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md](../research/ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md) | Associative kernel-state composition boundary |
| [research/ASSOCIATIVE_RECALL_CAPACITY_DIAGNOSTIC.md](../research/ASSOCIATIVE_RECALL_CAPACITY_DIAGNOSTIC.md) | Fixed-feature associative-recall capacity diagnostic |
| [research/ASSOCIATIVE_RECALL_EXPERIMENT.md](../research/ASSOCIATIVE_RECALL_EXPERIMENT.md) | Associative-recall experiment |
| [research/BOUNDED_MEMORY_ONLINE_KERNEL_SCREEN.md](../research/BOUNDED_MEMORY_ONLINE_KERNEL_SCREEN.md) | Bounded-memory online kernel learning screen |
| [research/candidates/E1_LOGSIGNATURE_FEATURE_KERNEL.md](../research/candidates/E1_LOGSIGNATURE_FEATURE_KERNEL.md) | E1: Depth-two log-signature feature kernel |
| [research/candidates/E2_SELECTIVE_TENSORSKETCH.md](../research/candidates/E2_SELECTIVE_TENSORSKETCH.md) | E2: Selective TensorSketch of the symmetric prefix term |
| [research/candidates/E3_LEVEL3_COUNTSKETCH_READOUT.md](../research/candidates/E3_LEVEL3_COUNTSKETCH_READOUT.md) | E3: third-order CountSketch readout |
| [research/candidates/E4_RECURSIVE_TENSORSKETCH_STATE.md](../research/candidates/E4_RECURSIVE_TENSORSKETCH_STATE.md) | E4: recursively sketched third-level signature state |
| [research/candidates/K0/DERIVATION.md](../research/candidates/K0/DERIVATION.md) | K0: constant-decay accumulation |
| [research/candidates/K1/DERIVATION.md](../research/candidates/K1/DERIVATION.md) | K1 candidate review: predictive sufficiency under memory constraints |
| [research/candidates/K10/DERIVATION.md](../research/candidates/K10/DERIVATION.md) | K10 screening attempt: query-free stable weighted pooling |
| [research/candidates/K11/DERIVATION.md](../research/candidates/K11/DERIVATION.md) | K11 screening record: RKHS prediction and innovation correction |
| [research/candidates/K12/DERIVATION.md](../research/candidates/K12/DERIVATION.md) | K12 screening record: group-product state with a kernel readout |
| [research/candidates/K13/DERIVATION.md](../research/candidates/K13/DERIVATION.md) | K13: Truncated path-signature state |
| [research/candidates/K14/DERIVATION.md](../research/candidates/K14/DERIVATION.md) | K14: Predictive-law quotient kernel |
| [research/candidates/K15/DERIVATION.md](../research/candidates/K15/DERIVATION.md) | K15: Circular predictive moments and a kernel embedding |
| [research/candidates/K16/DERIVATION.md](../research/candidates/K16/DERIVATION.md) | K16: Kernel-smoothed renewal-age hazard |
| [research/candidates/K17/DERIVATION.md](../research/candidates/K17/DERIVATION.md) | K17: RKHS projection transition |
| [research/candidates/K18/DERIVATION.md](../research/candidates/K18/DERIVATION.md) | K18: discounted finite-history kernel regression |
| [research/candidates/K2/RESOURCE_BOUND.md](../research/candidates/K2/RESOURCE_BOUND.md) | K2: finite-state predictive-law capacity bound |
| [research/candidates/K3/DERIVATION.md](../research/candidates/K3/DERIVATION.md) | K3: ordered pair state investigation |
| [research/candidates/K4/DERIVATION.md](../research/candidates/K4/DERIVATION.md) | K4: continuation-sensitive predictive distance |
| [research/candidates/K5/DERIVATION.md](../research/candidates/K5/DERIVATION.md) | K5: Hankel-rank predictive realization |
| [research/candidates/K6/DERIVATION.md](../research/candidates/K6/DERIVATION.md) | K6: discounted continuation kernel |
| [research/candidates/K7/DERIVATION.md](../research/candidates/K7/DERIVATION.md) | K7: Hellinger-quantized predictive filtering |
| [research/candidates/K8/DERIVATION.md](../research/candidates/K8/DERIVATION.md) | K8: Basis-transported kernel mean state |
| [research/candidates/K9/DERIVATION.md](../research/candidates/K9/DERIVATION.md) | K9: Positive exponential-mixture history kernel |
| [research/CANONICAL_RECURRENT_REALIZATION_SCREEN.md](../research/CANONICAL_RECURRENT_REALIZATION_SCREEN.md) | Canonical recurrent realization and state-induced kernel screen |
| [research/CAUSAL_EMBEDDING_PRIOR_ART_SCREEN.md](../research/CAUSAL_EMBEDDING_PRIOR_ART_SCREEN.md) | Causal embedding as prior art for recurrent history representations |
| [research/CONSTANT_MEMORY_LINEAR_ATTENTION_SCREEN.md](../research/CONSTANT_MEMORY_LINEAR_ATTENTION_SCREEN.md) | Constant-memory linear attention screen |
| [research/CONTRACTING_RNN_OBSERVER_PRIOR_ART_SCREEN.md](../research/CONTRACTING_RNN_OBSERVER_PRIOR_ART_SCREEN.md) | Contracting recurrent observers and sequence-memory boundaries |
| [research/CUDA_VALIDATION.md](../research/CUDA_VALIDATION.md) | CUDA validation |
| [research/DELTAPRODUCT_PRIOR_ART_SCREEN.md](../research/DELTAPRODUCT_PRIOR_ART_SCREEN.md) | DeltaProduct prior-art screen |
| [research/DESIGN_SPACE.md](../research/DESIGN_SPACE.md) | Mathematical design space |
| [research/DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md](../research/DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md) | Discrete history operators: prior-art screen |
| [research/DYNAMIC_COMPRESSION_PRIOR_ART_SCREEN.md](../research/DYNAMIC_COMPRESSION_PRIOR_ART_SCREEN.md) | Dynamic Compression in Recurrent Networks prior-art screen |
| [research/DYNAMICAL_KERNEL_ATTENTION_PRIOR_ART_SCREEN.md](../research/DYNAMICAL_KERNEL_ATTENTION_PRIOR_ART_SCREEN.md) | Dynamical Kernel Attention prior-art screen |
| [research/E2_AREA_ENDPOINT_ALLOCATION.md](../research/E2_AREA_ENDPOINT_ALLOCATION.md) | E2 area and endpoint allocation probe |
| [research/E4_FIXED_ONEHOT_COMPOSITIONAL_RECALL.md](../research/E4_FIXED_ONEHOT_COMPOSITIONAL_RECALL.md) | E4 fixed-one-hot compositional recall |
| [research/E4_PAIRED_EMBEDDING_TRAINABILITY.md](../research/E4_PAIRED_EMBEDDING_TRAINABILITY.md) | E4 paired embedding-trainability study |
| [research/E4_TRAINABLE_ASSOCIATIVE_RECALL.md](../research/E4_TRAINABLE_ASSOCIATIVE_RECALL.md) | E4 trainable associative-recall follow-up |
| [research/ECHO_PRIOR_ART_CAUSALITY_AUDIT.md](../research/ECHO_PRIOR_ART_CAUSALITY_AUDIT.md) | Echo prior-art and causality audit |
| [research/EWS_PRIOR_ART_SCREEN.md](../research/EWS_PRIOR_ART_SCREEN.md) | Exponentially weighted signature prior-art screen |
| [research/FINITE_BIT_COPY_RISK.md](../research/FINITE_BIT_COPY_RISK.md) | Finite-bit copy task: a resource baseline |
| [research/FINITE_FEATURE_BAYES_CLOSURE.md](../research/FINITE_FEATURE_BAYES_CLOSURE.md) | Finite-feature closure under Bayesian likelihood updates |
| [research/FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md](../research/FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md) | Finite-rank prefix states and Hankel rank |
| [research/FINITE_STATE_KERNEL_PREDICTION_PROBLEM_SCREEN.md](../research/FINITE_STATE_KERNEL_PREDICTION_PROBLEM_SCREEN.md) | Finite-state kernel prediction problem screen |
| [research/FIXED_MATRIX_ASSOCIATIVE_RECALL_PRIOR_ART_SCREEN.md](../research/FIXED_MATRIX_ASSOCIATIVE_RECALL_PRIOR_ART_SCREEN.md) | Fixed-matrix associative recall prior-art screen |
| [research/FIXED_STATE_CHARACTERISTICNESS.md](../research/FIXED_STATE_CHARACTERISTICNESS.md) | Fixed-state characteristicness boundary |
| [research/FOUNDATIONS.md](../research/FOUNDATIONS.md) | Working mathematical definition of KSKBL |
| [research/FRACTAL_PRIOR_ART_AUDIT.md](../research/FRACTAL_PRIOR_ART_AUDIT.md) | FRACTAL prior-art and equation audit |
| [research/FUNCTIONAL_WIENER_FILTER_PRIOR_ART_SCREEN.md](../research/FUNCTIONAL_WIENER_FILTER_PRIOR_ART_SCREEN.md) | Functional Wiener Filter prior-art screen |
| [research/FUNCTORIAL_PROCESS_SEQUENCE_AUDIT.md](../research/FUNCTORIAL_PROCESS_SEQUENCE_AUDIT.md) | Functorial process models and recurrent sequence updates |
| [research/GENERALIZED_RESIDUAL_CLOSURE_PRIOR_ART_SCREEN.md](../research/GENERALIZED_RESIDUAL_CLOSURE_PRIOR_ART_SCREEN.md) | Generalized Residual Closure prior-art screen |
| [research/HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md](../research/HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md) | Hadamard higher-order attention prior-art screen |
| [research/HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md](../research/HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md) | HiPPO functional memory prior-art screen |
| [research/HISTORY_SPACE_SHIFT_APPEND_PRIOR_ART_SCREEN.md](../research/HISTORY_SPACE_SHIFT_APPEND_PRIOR_ART_SCREEN.md) | History-space shift-append prior-art screen |
| [research/HIT_AND_RUN_RANDOM_FEATURE_MAP_PRIOR_ART_SCREEN.md](../research/HIT_AND_RUN_RANDOM_FEATURE_MAP_PRIOR_ART_SCREEN.md) | Hit-and-run random feature maps prior-art screen |
| [research/INITIAL_STATE_SENSITIVITY_KERNEL_SCREEN.md](../research/INITIAL_STATE_SENSITIVITY_KERNEL_SCREEN.md) | Initial-state sensitivity as a sequence kernel |
| [research/K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md](../research/K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md) | Gaussian age-kernel rank boundary |
| [research/K16_STREAMING_HAZARD_PRIOR_ART_SCREEN.md](../research/K16_STREAMING_HAZARD_PRIOR_ART_SCREEN.md) | Streaming kernel hazard prior-art screen |
| [research/KALMAN_GAIN_SELECTIVITY_PRIOR_ART_SCREEN.md](../research/KALMAN_GAIN_SELECTIVITY_PRIOR_ART_SCREEN.md) | Innovation-driven Kalman gain as selective-state prior art |
| [research/KAPS_TRANSFER_AUDIT.md](../research/KAPS_TRANSFER_AUDIT.md) | KAPS transfer equation audit |
| [research/KERNEL_ANALOG_FORECAST_PRIOR_ART_SCREEN.md](../research/KERNEL_ANALOG_FORECAST_PRIOR_ART_SCREEN.md) | Kernel analog forecasting prior-art screen |
| [research/KERNEL_ATTENTION_CAPACITY_PRIOR_ART_SCREEN.md](../research/KERNEL_ATTENTION_CAPACITY_PRIOR_ART_SCREEN.md) | Kernel-attention capacity prior-art screen |
| [research/KERNEL_BAYES_FILTER_PRIOR_ART_SCREEN.md](../research/KERNEL_BAYES_FILTER_PRIOR_ART_SCREEN.md) | Kernel Bayes filters as recursive kernel-state prior art |
| [research/KERNEL_CAUSAL_STATE_SCREEN.md](../research/KERNEL_CAUSAL_STATE_SCREEN.md) | Kernel causal-state prior-art screen |
| [research/KERNEL_DICTIONARY_ADAPTATION_PRIOR_ART_SCREEN.md](../research/KERNEL_DICTIONARY_ADAPTATION_PRIOR_ART_SCREEN.md) | Adaptive kernel dictionary centers: prior-art screen |
| [research/KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md](../research/KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md) | Kernel dynamical modeling prior-art screen |
| [research/KERNEL_FEATURE_CLOSURE_CONSTRAINT.md](../research/KERNEL_FEATURE_CLOSURE_CONSTRAINT.md) | Finite-rank prefix-kernel closure constraint |
| [research/KERNEL_GAMMA_FILTER_SCREEN.md](../research/KERNEL_GAMMA_FILTER_SCREEN.md) | Kernel gamma filters and recursive RKHS filtering |
| [research/KERNEL_KALMAN_FILTER_2003_SCREEN.md](../research/KERNEL_KALMAN_FILTER_2003_SCREEN.md) | Kernel Kalman filter prior-art screen (2003) |
| [research/KERNEL_KKL_KPCA_ONLINE_PRIOR_ART_SCREEN.md](../research/KERNEL_KKL_KPCA_ONLINE_PRIOR_ART_SCREEN.md) | Online KKL-KPCA as causal kernel-state prior art |
| [research/KERNEL_KKL_OBSERVER_PRIOR_ART_SCREEN.md](../research/KERNEL_KKL_OBSERVER_PRIOR_ART_SCREEN.md) | Kernel KKL observers as causal sequence-kernel prior art |
| [research/KERNEL_LPV_SUBSPACE_PRIOR_ART_SCREEN.md](../research/KERNEL_LPV_SUBSPACE_PRIOR_ART_SCREEN.md) | Kernelized LPV subspace identification: prior-art screen |
| [research/KERNEL_OCCUPATION_READOUT_SCREEN.md](../research/KERNEL_OCCUPATION_READOUT_SCREEN.md) | Kernel occupation readout screen |
| [research/KERNEL_OPERATIONALITY_GATE.md](../research/KERNEL_OPERATIONALITY_GATE.md) | Kernel operationality gate |
| [research/KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md](../research/KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md) | Kernel ridge attention prior-art screen |
| [research/KERNEL_RTRL_PRIOR_ART_SCREEN.md](../research/KERNEL_RTRL_PRIOR_ART_SCREEN.md) | Kernel recurrent systems and KRTRL prior-art screen |
| [research/KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md](../research/KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md) | Kernel state-space sequence models: prior-art screen |
| [research/KERNEL_TRANSITION_STATE_SPACE_PRIOR_ART_SCREEN.md](../research/KERNEL_TRANSITION_STATE_SPACE_PRIOR_ART_SCREEN.md) | Kernel transition state-space prior-art screen |
| [research/KERNL_PRIOR_ART_SCREEN.md](../research/KERNL_PRIOR_ART_SCREEN.md) | KeRNL temporal eligibility screen |
| [research/KOOPMAN_SPARSE_ONLINE_PRIOR_ART_SCREEN.md](../research/KOOPMAN_SPARSE_ONLINE_PRIOR_ART_SCREEN.md) | Sparse online Koopman operator learning screen |
| [research/KVNN_PRIOR_ART_SCREEN.md](../research/KVNN_PRIOR_ART_SCREEN.md) | kVNN polynomial-kernel Volterra screen |
| [research/LOFT_RNN_PRIOR_ART_AUDIT.md](../research/LOFT_RNN_PRIOR_ART_AUDIT.md) | LOFT-RNN prior-art audit |
| [research/LOGSIGNATURE_FEATURE_KERNEL_PRIOR_ART_SCREEN.md](../research/LOGSIGNATURE_FEATURE_KERNEL_PRIOR_ART_SCREEN.md) | Log-signature feature-kernel prior-art screen |
| [research/LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md](../research/LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md) | Long-context impossibility-triangle audit |
| [research/MAMBA3_PRIOR_ART_SCREEN.md](../research/MAMBA3_PRIOR_ART_SCREEN.md) | Mamba-3 prior-art screen |
| [research/MARK_PRIOR_ART_SCREEN.md](../research/MARK_PRIOR_ART_SCREEN.md) | MaRK prior-art screen |
| [research/MINMAX_RNC_PRIOR_ART_SCREEN.md](../research/MINMAX_RNC_PRIOR_ART_SCREEN.md) | MinMax Recurrent Neural Cascades prior-art screen |
| [research/MOMENT_FILTER_PRIOR_ART_SCREEN.md](../research/MOMENT_FILTER_PRIOR_ART_SCREEN.md) | Orthogonal-polynomial and moment-filter prior-art screen |
| [research/NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md](../research/NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md) | Nonlinear parallel-training prior-art screen |
| [research/NONLINEAR_REALIZATION_HANKEL_BOUNDARY.md](../research/NONLINEAR_REALIZATION_HANKEL_BOUNDARY.md) | Ordinary Hankel rank and nonlinear sequence states |
| [research/NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md](../research/NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md) | Nonstationary kernel adaptation prior-art screen |
| [research/NVOFDE_VARIABLE_ORDER_OPERATOR_AUDIT.md](../research/NVOFDE_VARIABLE_ORDER_OPERATOR_AUDIT.md) | NvoFDE variable-order operator audit |
| [research/ONLINE_KERNEL_SELECTION_MEMORY_SCREEN.md](../research/ONLINE_KERNEL_SELECTION_MEMORY_SCREEN.md) | Memory-bounded online kernel selection screen |
| [research/ONLINE_RKHS_PREFIX_LEARNING_BOUNDARY.md](../research/ONLINE_RKHS_PREFIX_LEARNING_BOUNDARY.md) | Online RKHS learning on causal prefixes |
| [research/ORIGINALITY.md](../research/ORIGINALITY.md) | Originality review |
| [research/ORTHOGONAL_STATE_RECURRENCE_PRIOR_ART_SCREEN.md](../research/ORTHOGONAL_STATE_RECURRENCE_PRIOR_ART_SCREEN.md) | Orthogonal State Recurrence prior-art screen |
| [research/PHASE0_RESEARCH_NOTE_ARCHIVE.md](../research/PHASE0_RESEARCH_NOTE_ARCHIVE.md) | Archived Phase 0 research note |
| [research/PHASE8_FAIR_COMPARISON.md](../research/PHASE8_FAIR_COMPARISON.md) | Phase 8 variable-length order comparison |
| [research/PHASE_STATUS.md](../research/PHASE_STATUS.md) | Phase 0–8 status |
| [research/PITFALLS.md](../research/PITFALLS.md) | Research pitfalls and recurrence controls |
| [research/PITFALLS_INDEX.md](../research/PITFALLS_INDEX.md) | Research pitfalls index |
| [research/PREDICTIVE_RELEVANCE_COMPRESSION_SCREEN.md](../research/PREDICTIVE_RELEVANCE_COMPRESSION_SCREEN.md) | Predictive relevance versus event surprisal |
| [research/PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md](../research/PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md) | Predictive-state and predictive-compression prior-art screen |
| [research/PREDICTIVE_SUFFICIENCY_BOUNDARY.md](../research/PREDICTIVE_SUFFICIENCY_BOUNDARY.md) | Predictive sufficiency boundary for candidate design |
| [research/PREFIX_SCAN_SCREEN.md](../research/PREFIX_SCAN_SCREEN.md) | Prefix-scan and recurrent-kernel boundary |
| [research/PREQUENTIAL_KERNEL_SCORE_SCREEN.md](../research/PREQUENTIAL_KERNEL_SCORE_SCREEN.md) | Prequential kernel scores for sequence prediction |
| [research/PRIMITIVE_RECURSIVE_SUPERPREDICTOR_PRIOR_ART_SCREEN.md](../research/PRIMITIVE_RECURSIVE_SUPERPREDICTOR_PRIOR_ART_SCREEN.md) | Primitive-recursive superpredictor prior-art screen |
| [research/PRIOR_ART.md](../research/PRIOR_ART.md) | Prior-art investigation |
| [research/PRO_FILTERING_KMED_PRIOR_ART_SCREEN.md](../research/PRO_FILTERING_KMED_PRIOR_ART_SCREEN.md) | PrO filtering via kernel mean embedding dynamics |
| [research/PROVENANCE.md](../research/PROVENANCE.md) | Research provenance |
| [research/Q_DELTA_PRIOR_ART_SCREEN.md](../research/Q_DELTA_PRIOR_ART_SCREEN.md) | Q-Delta prior-art screen |
| [research/RATIONAL_LAG_FILTER_PRIOR_ART_SCREEN.md](../research/RATIONAL_LAG_FILTER_PRIOR_ART_SCREEN.md) | Finite-dimensional lag-filter realization screen |
| [research/RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md](../research/RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md) | Recurrent state compression prior-art screen |
| [research/RECURRENT_STATE_QUANTIZATION_PRIOR_ART_SCREEN.md](../research/RECURRENT_STATE_QUANTIZATION_PRIOR_ART_SCREEN.md) | Recurrent-state quantization prior-art screen |
| [research/RECURSIVE_SIGNATURE3_TENSORSKETCH_PRIOR_ART_SCREEN.md](../research/RECURSIVE_SIGNATURE3_TENSORSKETCH_PRIOR_ART_SCREEN.md) | Prior-art screen: recursive third-level signature TensorSketch |
| [research/RELEASE_READINESS.md](../research/RELEASE_READINESS.md) | Release readiness |
| [research/REPLAY_FREE_STATE_MIGRATION_PRIOR_ART_SCREEN.md](../research/REPLAY_FREE_STATE_MIGRATION_PRIOR_ART_SCREEN.md) | Replay-free recurrent state migration prior-art screen |
| [research/RESEARCH_LOG.md](../research/RESEARCH_LOG.md) | Research log |
| [research/RFSF_STREAMING_AUDIT.md](../research/RFSF_STREAMING_AUDIT.md) | Random Fourier Signature Feature streaming audit |
| [research/RNN_NTK_ERGODIC_DATA_PRIOR_ART_SCREEN.md](../research/RNN_NTK_ERGODIC_DATA_PRIOR_ART_SCREEN.md) | Recurrent neural network NTK limits on ergodic data |
| [research/RNN_SIGNATURE_RKHS_PRIOR_ART_SCREEN.md](../research/RNN_SIGNATURE_RKHS_PRIOR_ART_SCREEN.md) | RNN signature-RKHS prior-art screen |
| [research/ROLLING_FINGERPRINT_SEQUENCE_KERNEL_SCREEN.md](../research/ROLLING_FINGERPRINT_SEQUENCE_KERNEL_SCREEN.md) | Rolling fingerprint sequence-kernel direction screen |
| [research/RUNNINGTENSOR_PRIOR_ART_SCREEN.md](../research/RUNNINGTENSOR_PRIOR_ART_SCREEN.md) | RunningTensor higher-order memory prior-art screen |
| [research/SELECTIVE_SSM_ROUGH_PATH_SCREEN.md](../research/SELECTIVE_SSM_ROUGH_PATH_SCREEN.md) | Selective SSM rough-path theory screen |
| [research/SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md](../research/SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md) | Selective TensorSketch prior-art screen |
| [research/SIGNATURE_LEVEL3_COUNTSKETCH_PRIOR_ART_SCREEN.md](../research/SIGNATURE_LEVEL3_COUNTSKETCH_PRIOR_ART_SCREEN.md) | Third-order signature CountSketch prior-art screen |
| [research/SIMILARITY_AUDIT.md](../research/SIMILARITY_AUDIT.md) | Mathematical similarity audit |
| [research/SYSTEMATIC_BUILD_TASKS.md](../research/SYSTEMATIC_BUILD_TASKS.md) | Five-system work plan and completion record |
| [research/SPARE_PRIOR_ART_SCREEN.md](../research/SPARE_PRIOR_ART_SCREEN.md) | SPARE prior-art screen |
| [research/SPECTRAL_MEAN_FLOW_SCREEN.md](../research/SPECTRAL_MEAN_FLOW_SCREEN.md) | Spectral mean flow prior-art screen |
| [research/STABLE_KERNEL_SEQUENCE_SCREEN.md](../research/STABLE_KERNEL_SEQUENCE_SCREEN.md) | Stable kernel sequence prediction and contraction screen |
| [research/STATE_FEATURE_CONJUGACY_BOUNDARY.md](../research/STATE_FEATURE_CONJUGACY_BOUNDARY.md) | State-feature conjugacy boundary |
| [research/STREAMING_KERNEL_ANALOG_FORECAST_SCREEN.md](../research/STREAMING_KERNEL_ANALOG_FORECAST_SCREEN.md) | Streaming kernel analog forecasting prior-art screen |
| [research/STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md](../research/STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md) | Streaming Recurrent Memory prior-art screen |
| [research/TEMPORAL_FILTER_KERNEL_SCREEN.md](../research/TEMPORAL_FILTER_KERNEL_SCREEN.md) | K-prop temporal filter and RKHS kernel screen |
| [research/TENSOR_POWER_RNN_PRIOR_ART_SCREEN.md](../research/TENSOR_POWER_RNN_PRIOR_ART_SCREEN.md) | Tensor-power recurrent models and high-order causal state updates |
| [research/TEST_COVERAGE.md](../research/TEST_COVERAGE.md) | Test coverage and execution status |
| [research/TEST_EXECUTION_WORKFLOW.md](../research/TEST_EXECUTION_WORKFLOW.md) | Test execution workflow |
| [research/TEST_SCOPE_DECISIONS.md](../research/TEST_SCOPE_DECISIONS.md) | Conditional skips and unrun research prerequisites |
| [research/SECURITY_AUDIT.md](../research/SECURITY_AUDIT.md) | Dependency, source-tree, SBOM, and packaging security audit |
| [research/TKRNN_PRIOR_ART_SCREEN.md](../research/TKRNN_PRIOR_ART_SCREEN.md) | Temporal-kernel recurrent neural network screen |
| [research/TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md](../research/TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md) | Triadic linear attention prior-art screen |
| [research/VARIABLE_LENGTH_ORDER_EXPERIMENT.md](../research/VARIABLE_LENGTH_ORDER_EXPERIMENT.md) | Variable-length order-learning experiment |
| [research/VOLTERRA_SIGNATURE_PRIOR_ART_SCREEN.md](../research/VOLTERRA_SIGNATURE_PRIOR_ART_SCREEN.md) | Volterra signature prior-art screen |
| [research/VORT_PRIOR_ART_AUDIT.md](../research/VORT_PRIOR_ART_AUDIT.md) | VORT prior-art and equation audit |
| [research/WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md](../research/WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md) | Weighted automata sequence kernel: prior-art screen |
| [research/XPU_VALIDATION.md](../research/XPU_VALIDATION.md) | Intel XPU validation |

## Root project records

| File | Purpose |
| --- | --- |
| [README.md](../README.md) | Public project summary and current limitations. |
| [README.zh-CN.md](../README.zh-CN.md) | 简体中文项目说明。 |
| [CHANGELOG.md](../CHANGELOG.md) | v0.0.1 pre-release contents, validation snapshot, and limits. |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | Contribution and provenance requirements. |
| [CITATION.cff](../CITATION.cff) | Software citation metadata for the v0.0.1 Zenodo snapshot. |
| [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) | Dependencies, license records, and attribution boundaries. |
| [SECURITY.md](../SECURITY.md) | Vulnerability reporting and response. |
| [GOVERNANCE.md](../GOVERNANCE.md) | Maintainer authority and research decision rules. |
| [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md) | Contributor behavior and reporting route. |
| [AUTHORS.md](../AUTHORS.md) | Project authorship and contribution credit. |
| [RELEASE_POLICY.md](../RELEASE_POLICY.md) | Release validation, versioning, and artifact integrity. |

## Test, data, and pitfalls catalogs

- [`TEST_DATA_INDEX.md`](TEST_DATA_INDEX.md) lists every test module,
  experiment script, stored result, and open test group.
- [`PITFALLS_INDEX.md`](../research/PITFALLS_INDEX.md) links to every
  numbered pitfall in the preserved source record.
- The full 54-row register is
  [`TEST_GAP_REGISTER.csv`](../research/TEST_GAP_REGISTER.csv).

## Limits on interpretation

Result files are task- and hardware-specific; many record a dirty working
tree. Planned test outputs are not results. Check each JSON record's
commit, seed, source hash, protocol, and device before reusing it.
First-party software source is licensed under Apache-2.0 OR MIT. First-party
documentation is additionally offered under CC BY 4.0; first-party research
data is dedicated under CC0 1.0. See [`LICENSE.md`](LICENSE.md) and
[`DATA_LICENSE.md`](../DATA_LICENSE.md) for scope and exclusions. Third-party
materials retain their own terms. The Zenodo v0.0.1 software record uses MIT;
these later terms do not change that archive.
