# Research provenance

## 2026-12-06 — E4 fixed-one-hot compositional recall

- Protocol: E4_FIXED_ONEHOT_COMPOSITIONAL_RECALL.md.
- Implementation: experiments/synthetic/e4_fixed_onehot_compositional_recall.py.
- Tests: tests/test_e4_fixed_onehot_compositional_recall.py.
- Raw record: results/e4_fixed_onehot_compositional_recall.json, including
  per-seed metrics, environment, Git revision, and source SHA-256 values.
- Dataset: existing compositional associative-recall generator, with three
  fresh seeds (20261223–20261225); no external data.
- Work performed: used a fixed orthogonal one-hot lift with path dimension
  21; extracted exact depth-three and recurrent E4 final-prefix features in
  batches; trained the same full-batch linear readout protocol for every
  feature condition.
- Results: dense depth three reached 0.4733 mean test accuracy after 1.0
  mean training accuracy. E4 means were 0.2894, 0.3177, 0.3717, and 0.4225
  at R=128,256,512,1024. At R=1024, feature/readout width was 84.7% lower
  and mean test accuracy 5.08 percentage points lower than dense depth
  three. This is a task-specific frozen-feature tradeoff, not a general
  capability or efficiency claim.
- Verification: three focused tests passed for the one-hot lift, task-group
  count invariance, feature shapes, finite values, and readout backprop.
  Source hashes in the raw JSON were checked against the working files.
- Interpretation: this task uses a fresh seed set and fixed embeddings. It
  does not isolate a causal embedding effect relative to the separate
  trainable-embedding experiment. No originality claim is made.

## 2026-12-06 — E4 trainable-embedding task follow-up

- Protocol: E4_TRAINABLE_ASSOCIATIVE_RECALL.md.
- Implementation: experiments/synthetic/e4_trainable_associative_recall.py.
- Tests: tests/test_e4_trainable_associative_recall.py.
- Raw record: results/e4_trainable_associative_recall.json, including
  per-seed metrics, environment, Git revision, and source SHA-256 values.
- Dataset: existing compositional key-value recall generator, with three
  fresh seeds (20261220–20261222); no external data.
- Conditions: exact depth-three signature and recursively maintained E4
  TensorSketch at R=8, 16, and 32. All used trainable 4-dimensional token
  embeddings and the same 301-epoch full-batch Adam protocol. E4 models
  started from the exact model's embedding matrix; sketch maps were fixed.
- Results: mean test accuracy was 0.336 for exact depth three and 0.275,
  0.295, and 0.318 for E4 R=8, 16, and 32. The exact model scored higher
  on all three paired seeds. R=32 used 29.6% fewer trainable parameters and
  had 1.79 percentage points lower mean test accuracy. Training accuracy
  remained low across conditions. This is a weak-fit result, not strong
  associative recall.
- Verification: three focused tests passed for finite gradient flow,
  state-dictionary restoration of the sketch map, and paired initial
  embeddings. The E4 map is an attributed TensorSketch adaptation; no
  originality claim is made. The fixed-one-hot diagnostic is a different
  dataset and its metrics are not directly compared here.
- Attribution: the implementation and data generation used repository code
  and cited prior-art equations. No third-party code, data, figures, weights,
  or experimental results were copied or reproduced.

## 2026-12-06 — E4 recursive third-level TensorSketch state

- Derivation and scope: candidates/E4_RECURSIVE_TENSORSKETCH_STATE.md.
- Prior-art screen: RECURSIVE_SIGNATURE3_TENSORSKETCH_PRIOR_ART_SCREEN.md.
- Implementation: experiments/synthetic/recursive_signature3_tensorsketch.py.
- Experiment: experiments/synthetic/recursive_signature3_tensorsketch_benchmark.py.
- Tests: tests/test_recursive_signature3_tensorsketch.py.
- Raw record: results/recursive_signature3_tensorsketch.json, with
  environment, Git revision, dirty-tree status, and source SHA-256 values.
- Source checked: Tóth, Dela Cruz, and Oberhauser, A User's Guide to KSig,
  arXiv:2501.07145 (2025), official full text, Section 3.5, equations 31–36.
  The recursive TensorSketch signature-feature mechanism is attributed prior
  art. No originality claim is made for it.
- Work performed: derived the fixed-projection third-level recurrence from
  Chen's update and the TensorSketch convolution identity; implemented an
  experimental PyTorch state; compared all prefixes and input gradients
  against the dense signature reference; checked chunk continuation, masks,
  PSD, and state width; ran three fixed-one-hot task splits and a CPU
  reference-core timing pilot.
- Verification: the focused suite reported 9 passed and 1 CUDA-dependent
  skip; the full repository suite reported 134 passed and 1 skip. Pyink,
  Pylint (10.00/10), and Mypy passed for the changed Python files.
- Results: mean test accuracy was 0.872 for dense depth three and 0.788 for
  R=512. At path dimension ten, R=512 reduced the per-sequence state
  coordinate count from 1,111 to 623. In the tested CPU pilot, the compressed
  core's median was 1.3%–48.5% below the repository dense reference, across
  the selected batches, lengths, and path dimensions. These measurements do
  not establish general speed, training-memory savings, or accelerator
  performance.
- Execution: Python 3.14.7, PyTorch 2.15.0+cpu, Windows 11, Intel Core Ultra
  7 270K Plus, CPU, one PyTorch thread. CUDA was unavailable.
- Attribution: the implementation was independently written from the cited
  equations. No third-party code, dataset, figure, model weights, or
  reported result was copied or reproduced. E4 remains an attributed
  adaptation with Potential Overlap and pending human review.

## Variable-length order-learning experiment — 2026-12-06

- Protocol: `research/VARIABLE_LENGTH_ORDER_EXPERIMENT.md`.
- Implementation: `experiments/synthetic/variable_length_order.py`.
- Tests: `tests/test_variable_length_order.py`.
- Raw record: `results/variable_length_order.json`, including environment,
  Git revision and dirty-tree flag, per-seed metrics, and SHA-256 source hashes.
- Dataset: generated locally from the documented seeded procedure; no
  external dataset was used.
- Execution: Python 3.14.7, PyTorch 2.15.0+cpu, Windows 11, Intel Core Ultra
  7 270K Plus, CPU, one PyTorch thread.
- Attribution: the compared truncated-signature, log-signature, and
  TensorSketch mechanisms are established prior work. E2 is an attributed
  adaptation; this experiment does not establish originality.
- Initial invocation by direct file path failed before running and generated
  no data. The successful package-module invocation and the failure are
  recorded in the research log and P223.

## 2026-12-06 — E2 path-signature prior-art follow-up

- Source: Mohamed Ghanem and Bernd Finkbeiner, *The Shape of a Program:
  Path Signatures for Trace-to-Program Induction*, arXiv:2611.13005v1,
  https://arxiv.org/abs/2611.13005. The official arXiv HTML full text was
  inspected, including the depth-two signature definition, the log-signature
  encoder discussion, and Appendix A.2.
- Evidence: the paper states the standard shuffle decomposition at depth two
  and compares signature against log-signature features on Karel, List, and
  RASP. The reported accuracy difference is small in those experiments; the
  project did not reproduce the reported result.
- Similarity conclusion: direct prior art for E2's symmetric / antisymmetric
  component split. The inspected paper does not describe TensorSketch or the
  exact-area / sketched-endpoint hybrid, so complete equation-level
  equivalence is not established. E2 remains an attributed adaptation with
  Potential Overlap and no originality claim. See P220 and
  `SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md`.
- Artifacts changed: E2 prior-art screen and candidate record, `PRIOR_ART.md`,
  `ORIGINALITY.md`, `SIMILARITY_AUDIT.md`, `RESEARCH_LOG.md`,
  `PHASE_STATUS.md`, and `PITFALLS.md`.
- No implementation or experimental result changed in this follow-up.

## 2026-12-06 — E2 randomized-signature projection screen

- Sources inspected: Cuchiero et al., *Discrete-time Signatures and
  Randomness in Reservoir Computing*, arXiv:2010.14615v1 and IEEE TNNLS DOI
  10.1109/TNNLS.2021.3076777; Cuchiero et al., *Expressive Power of
  Randomized Signature*, OpenReview ID KWWFPULvmVw, NeurIPS 2021 DLDE
  workshop; the anonymized OpenReview PDF for *Randomized Signature Layers
  for Signal Extraction in Time Series Data*, ICLR 2022 submission; and
  Compagnoni et al., *On the Effectiveness of Randomized Signatures as
  Reservoir for Learning Rough Dynamics*, arXiv:2201.00384v3.
- Equation-level comparison: E2 is a block-linear projection of standard
  depth-two signature features, with identity maps on the constant, endpoint,
  and area blocks and TensorSketch on the symmetric rank-one block. The
  cited works establish randomized signature projection families but do not
  specify this exact TensorSketch block map. This is family overlap, not
  complete equation-level equivalence to the cited reservoir systems.
- Conclusion: no contribution is claimed for randomized signature
  projection or TensorSketch. E2 remains an attributed adaptation with
  Potential Overlap; its exact allocation is a project-specific hypothesis.
  The anonymized ICLR submission is direct prior art for low-dimensional
  random signature reservoirs, but its state update is not E2's block map.
  Its author/version relation to arXiv:2201.00384 is not asserted.
  No source code, data, figures, weights, or reported results were copied or
  reproduced. See P222 and
  `SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md`.
- Documentation updated: `PRIOR_ART.md`, `ORIGINALITY.md`,
  `SIMILARITY_AUDIT.md`, `RESEARCH_LOG.md`, `PHASE_STATUS.md`, and
  `PITFALLS.md`.

## 2026-12-06 — E2 endpoint/area allocation learning probe

- Artifacts: `experiments/synthetic/area_endpoint_allocation.py`,
  `tests/test_area_endpoint_allocation.py`,
  `research/E2_AREA_ENDPOINT_ALLOCATION.md`,
  `research/candidates/E2_SELECTIVE_TENSORSKETCH.md`,
  `results/area_endpoint_allocation.json`, and the preserved
  `results/area_endpoint_allocation_pilot_10_seed.json`.
- Protocol: fixed Gaussian path increments, length 6; path dimensions 2, 4,
  and 8; 30 paired teacher/data/sketch seeds per dimension; 512 training and
  2,048 test paths per seed; standardized linear ridge readout with alpha 1.
  E2 and whole-level CountSketch feature widths were matched. The label
  teacher contains normalized endpoint-quadratic and path-area terms.
- Result: E2 had higher mean held-out accuracy at all tested widths for
  dimensions 4 and 8. At dimension 2, the nominal paired interval included
  zero at widths 16 and 32. Exact full signature remained strongest. These
  results are task-aligned and exploratory, not a general learning or
  originality claim. Intervals are unadjusted across 12 comparisons.
- Verification: 113 full-suite tests passed; six focused tests passed; the
  changed probe, comparator, and tests passed targeted Pyink, Pylint (10/10),
  and Mypy checks. Final source hashes in the result JSON were verified.
- Implementation provenance: the probe uses the repository's attributed
  native PyTorch signature and TensorSketch implementations. No third-party
  code, data, or reported results were copied or reproduced.
- A first summary attempt failed with a `KeyError` because whole-level
  condition names depend on path dimension. No artifact was written by that
  failed run. The summary was changed to group by dimension and covered by a
  regression test. Details are in the research log and P221.

## 2026-12-06 — E2 selective TensorSketch adaptation and scoped experiment

- Artifacts: `kskbl/logsignature.py`, `kskbl/model.py`,
  `tests/test_selective_tensorsketch.py`,
  `tests/test_selective_tensorsketch_model.py`,
  `experiments/synthetic/selective_tensorsketch.py`,
  `research/candidates/E2_SELECTIVE_TENSORSKETCH.md`,
  `research/SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md`, and
  `results/selective_tensorsketch.json`,
  `results/selective_tensorsketch_seed_2027.json`, and
  `results/selective_tensorsketch_seed_31415.json`, plus
  `experiments/synthetic/selective_tensorsketch_sequence_order.py` and
  `results/selective_tensorsketch_sequence_order.json`.
- Git reference: the result records the repository HEAD and a dirty worktree.
  No commit was created. The JSON contains SHA-256 hashes for the exact
  implementation and experiment sources; all recorded hashes were checked
  against the working files after the run.
- Mathematical provenance: step-two signature/log-signature decomposition
  and TensorSketch are established methods. KSig directly applies
  TensorSketch to signature features. Pham and Pagh provide a degree-two
  TensorSketch variance bound, specialized here for E2's one-half feature
  scaling. Exhaustive enumeration shows that the exact generic CountSketch
  variance formula does not transfer to TensorSketch's structured map. See
  P219, the E2 candidate, and the scoped overlap analysis.
- Implementation provenance: AI-assisted native PyTorch code was written
  from the documented equations. No third-party source code, data, figures,
  weights, or reported results were copied.
- Verification: all 13 focused E2 tests passed. Three fixed path samples
  covered dimensions 2, 4, and 8, with 32 paths and 40 maps per sample and
  budget. The relative Gram-error crossover depended on both dimension and
  feature width; see the per-budget table and raw map errors in the result
  JSON files. A frozen-feature one-token probe averaged 0.9875 test accuracy for
  both sketches. An end-to-end event-order task reached 1.0 test accuracy
  for K13, E1, and both E2 widths on each of five splits, with four test
  examples per split. These finite-task checks do not establish broad
  generalization or a speed advantage.
  The full suite reported 107 passed; Pyink left 25 files unchanged, Pylint
  rated the scoped targets 10.00/10, and Mypy found no issues in 8 source
  files. The runs used Python 3.14.7, PyTorch 2.15.0+cpu, and one CPU thread
  on an Intel Core Ultra 7 270K Plus. No latency was measured.
- Status: attributed engineering adaptation; no originality or speed
  advantage is claimed. Human review remains pending.

## 2026-12-06 — E1 log-signature adaptation and paired synthetic check

- Artifacts: kskbl/logsignature.py, the LogSignatureState in
  kskbl/state.py, the LogSignatureSequenceClassifier in kskbl/model.py,
  tests/test_logsignature_core.py, tests/test_logsignature_model.py,
  experiments/synthetic/logsignature_ablation.py,
  research/candidates/E1_LOGSIGNATURE_FEATURE_KERNEL.md, and
  results/logsignature_ablation.json.
- Git reference: the result records HEAD
  0c43ab0065ece1371b09d53f22af24584c7ac22f and a dirty worktree. No commit
  was created. The JSON stores source SHA-256 values for the implementation
  and experiment files.
- Mathematical provenance: the update is the standard step-two
  Baker–Campbell–Hausdorff log-signature recurrence. Primary sources include
  Király and Oberhauser (2019), Liao et al. (2021), Nygaard (2026), and Oury,
  Calvo Peiro, and Tanaka (2026), cited in the candidate and prior-art screen.
- Implementation provenance: AI-assisted code was written as a native
  PyTorch reference from the documented equations. No third-party code,
  dataset, figure, model weights, or reported result was copied.
- Verification: the full suite reported 94 passed on Python 3.14.7 and
  PyTorch 2.15.0+cpu; Pyink, Pylint, and Mypy checks passed. In a five-seed
  paired split of the 20-sequence event-order task, K13 and E1 each reached
  1.0 accuracy on four held-out examples per seed. E1 used 11 features and
  33 classifier parameters, versus 21 and 53 for K13. This is a narrow
  capability and size check, not a runtime, broad generalization, or
  originality result.
- Status: E1 is an attributed adaptation and is not a Distinct Candidate.
  Phase 1 screening remains non-exhaustive and human review is pending.

## 2026-12-06 — attributed signature baseline and synthetic check

- Artifacts: kskbl/core.py, kskbl/state.py, kskbl/config.py,
  kskbl/model.py, tests/test_signature_core.py,
  tests/test_signature_model.py, experiments/synthetic/sequence_order.py,
  docs/SIGNATURE_BASELINE.md, and results/signature_order.json.
- Git reference: the result records HEAD 0c43ab0065ece1371b09d53f22af24584c7ac22f,
  with a dirty worktree. The reference commit does not contain these
  uncommitted artifacts; source SHA-256 values are stored in the result.
- Mathematical source: standard truncated path-signature features and Chen
  concatenation. Primary references are Király and Oberhauser (2019), Tóth
  et al. (2025), and Bloch et al. (2026), linked in the baseline document.
- Implementation provenance: code was independently written as a PyTorch
  reference from the documented recurrence. No third-party code, dataset,
  figure, model weights, or reported result was copied.
- Verification: 83 repository tests passed on Python 3.14.7 and PyTorch
  2.15.0+cpu. The task ran on an Intel Core Ultra 7 270K Plus CPU with
  24 logical processors and 50,873,466,880 bytes of memory. One fixed-seed
  synthetic task reached 1.0 train and test
  accuracy on 16 training and 4 held-out examples. This is a narrow
  capability check, not a performance or originality result.
- Status: K13 remains rejected as a distinct core. The implementation is an
  attributed baseline; any further contribution must be stated and tested
  separately. Human review is pending.

## 2026-12-06 — MaRK operator-conditioning screen and contribution-scope update

- Artifact: MARK_PRIOR_ART_SCREEN.md, P215, and updates in PRIOR_ART.md,
  SIMILARITY_AUDIT.md, ORIGINALITY.md, DESIGN_SPACE.md, FOUNDATIONS.md,
  PHASE_STATUS.md, PITFALLS.md, RESEARCH_LOG.md, and AI_USAGE.md.
- Git reference: HEAD 0c43ab0065ece1371b09d53f22af24584c7ac22f; no commit
  was created, so this reference does not contain these documentation
  changes.
- Source: Omer, Wong, and Zhao, “MaRK: Markov-adapted Recurrent Kernels for
  Dynamic Operator Conditioning in State Space Models,” arXiv:2610.09092v3.
  The official arXiv record and full HTML were inspected.
- Work performed: transcribed the LPV recurrence and Markov parameters;
  distinguished the context adapters, control-system response sequence, and
  training-loss geometric weighting; recorded the bidirectional backbone
  and scoped limitations.
- Result: adjacent prior art and a kernel-terminology boundary. No KSKBL
  candidate, source code, test, or experiment was added. The research lead
  clarified that attributed extensions are in scope; inherited mechanisms
  and claimed contributions must be distinguished. Human review is pending.

## 2026-12-06 — Kernel-attention capacity and MinMax RNC prior-art screens

- Artifacts: `KERNEL_ATTENTION_CAPACITY_PRIOR_ART_SCREEN.md`,
  `MINMAX_RNC_PRIOR_ART_SCREEN.md`, P213–P214, and updates in
  `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`, `DESIGN_SPACE.md`,
  `FOUNDATIONS.md`, `PHASE_STATUS.md`, `PITFALLS.md`, `RESEARCH_LOG.md`, and
  `AI_USAGE.md`.
- Git reference: HEAD `0c43ab0065ece1371b09d53f22af24584c7ac22f`; no commit
  was created, so this reference does not contain these documentation
  changes.
- Sources: Opazo, arXiv:2608.11427v2; Ghriss and Chakraborty,
  arXiv:2607.17419v1; Ronca, arXiv:2605.06384v4. Official arXiv records
  and primary full texts were inspected.
- Work performed: scoped the assumptions and conclusion of the nonnegative
  kernel-attention rank theorem; transcribed KATA's feature/state/read
  equations and checked its query-addressed read; inspected MinMax RNC's
  max/min recurrence, associative scan, and stated adjacent scope.
- Result: direct prior art for kernel-attention feature geometry/capacity
  and adjacent prior art for address-free recurrence. None admits a KSKBL
  candidate. Reported experiments were not reproduced; no code, candidate,
  or test was added. Changes are uncommitted; human review is pending.

## 2026-12-06 — Generalized Residual Closure scoped prior-art review

- Artifacts: `GENERALIZED_RESIDUAL_CLOSURE_PRIOR_ART_SCREEN.md`, P212, and
  updates in `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`,
  `DESIGN_SPACE.md`, `FOUNDATIONS.md`, `KERNEL_CAUSAL_STATE_SCREEN.md`,
  `PHASE_STATUS.md`, `PITFALLS.md`, `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Git reference: HEAD `0c43ab0065ece1371b09d53f22af24584c7ac22f`; no commit
  was created, so the reference does not contain these documentation
  changes.
- Source: DongXu Li, *Generalized Residual Closure: A Unified Theory of
  Continual Learning and Recursive Self-Improvement*, arXiv:2612.04596v1,
  official arXiv HTML and abstract record.
- Work performed: inspected the relation-kernel terminology, residual
  update, finite Hankel–Schur rank statement, stable–plastic response-space
  operator, algorithm outline, and related-work framing. Compared their
  stated roles with the repository's operational kernel and sequence
  definitions and existing predictive-state/realization audits. Locally
  checked the finite rank identity under the invertible-block assumption and
  the constrained least-squares solution under a positive-definite metric
  and positive step size; did not verify every theorem or broader claims.
- Result: adjacent theory and component-level overlap; no complete-prefix
  Mercer kernel or KSKBL sequence operator is specified in the reviewed
  equations. This is not an assessment of the paper's overall originality.
  No candidate, code, test, or experiment was added. Changes are uncommitted;
  human review is pending.

## 2026-12-06 — Streaming Recurrent Memory source resolution and audit

- Artifacts: `STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md`, P209–P211,
  and updates in `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`,
  `DESIGN_SPACE.md`, `PHASE_STATUS.md`, `PITFALLS.md`, `RESEARCH_LOG.md`, and
  `AI_USAGE.md`.
- Git reference: HEAD `0c43ab0065ece1371b09d53f22af24584c7ac22f`; no commit
  was created, so this reference does not contain the documentation changes.
- Sources: Elsayed, Pham, and Mahmood, *Streaming Recurrent Memory*,
  arXiv:2610.34833v1, official full HTML and abstract record; Bose,
  arXiv:2605.00662, official abstract record.
- Work performed: resolved the search-index source mismatch; transcribed
  SRM's memory and tracking-state equations; expanded its memory recurrence
  to identify the query-to-decayed-key read; compared its learning constraint
  and operators with KSKBL's Keyless and sequence-kernel requirements.
- Result: SRM is adjacent prior art for fixed content-time key-value writes
  and a separate order-tracking state, but its associative query read fails
  the strict Keyless gate. It specifies no complete-prefix Mercer kernel.
  No KSKBL candidate, source code, test, or experiment was added or
  reproduced. Changes remain uncommitted; human review is pending.

## 2026-12-06 — Q-Delta prior-art audit and source identity check

- Artifacts: `Q_DELTA_PRIOR_ART_SCREEN.md`, P209–P210, and updates in
  `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`, `DESIGN_SPACE.md`,
  `FOUNDATIONS.md`, `PHASE_STATUS.md`, `PITFALLS.md`, `RESEARCH_LOG.md`, and
  `AI_USAGE.md`.
- Git reference: HEAD `0c43ab0065ece1371b09d53f22af24584c7ac22f`; no commit
  was created, so this reference does not contain the documentation changes.
- Sources: Park, Kim, and Park, arXiv:2606.08804v1, official full HTML and
  ICML 2026 PMLR record; Bose, arXiv:2605.00662, official abstract record.
- Work performed: transcribed Q-Delta's gated recurrence, factored its mixed
  key/query residual, expanded the query read using the source's state
  unrolling, and independently checked the one-step mixed-error identity.
  Verified that the stated contraction needs the displayed scalar alignment
  condition and that global tracking additionally assumes bounded residual
  drift. Checked the official arXiv ID after a third-party search-index
  snippet returned a mismatched description.
- Result: Q-Delta is direct prior art for query-conditioned key-directed
  delta writes, but fails the strict Keyless gate and defines no complete-
  prefix Mercer kernel. The unrelated snippet was excluded. No candidate,
  source code, test, or experiment was added or reproduced. Changes remain
  uncommitted; human review is pending.

## 2026-12-06 — HLA v1 version-level follow-up

- Artifacts: updated `HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`,
  P208, and related entries in `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
  `ORIGINALITY.md`, `DESIGN_SPACE.md`, `FOUNDATIONS.md`, `PHASE_STATUS.md`,
  `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Git reference: HEAD `0c43ab0065ece1371b09d53f22af24584c7ac22f`; no commit
  was created, so this reference does not contain the documentation changes.
- Source: Ackermann et al., “HLA: Hadamard Linear Attention,”
  arXiv:2602.12128v1 (2026-02-12), official full HTML at
  `https://arxiv.org/html/2602.12128v1`; the v2 HOLA HTML and arXiv version
  history were used for the version comparison. TLA's dated v1 equations were
  cross-checked against the existing source screen.
- Work performed: inspected HLA v1 equations (5), (11)–(17), established the
  shared-query F-factor score and additive lifted-state form, and compared
  its F=2 tied-query subfamily to TLA's two-query operator under the stated
  feature and normalization conditions.
- Result: HLA v1 predates TLA v1 for the tied-query F-factor score/read and
  additive state; HOLA v2's factor-untied query formulation is later. This is
  scoped prior art, not a copying finding or complete-model equivalence.
  Neither operator passes the strict Keyless gate or supplies the required
  complete-prefix sequence kernel. No candidate, code, test, or experiment
  was added. Working-tree documentation changes are uncommitted.

## 2026-12-06 — Hadamard higher-order attention follow-up

- Artifacts: `HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`,
  P206–P208, and related updates in `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
  `ORIGINALITY.md`, `DESIGN_SPACE.md`, `FOUNDATIONS.md`, `PHASE_STATUS.md`,
  `PITFALLS.md`, `RESEARCH_LOG.md`, `AI_USAGE.md`, and
  `diagnostics/test_factorized_attention_identity.py`.
- Git reference: HEAD `0c43ab0065ece1371b09d53f22af24584c7ac22f` was the
  repository baseline before this working-tree update. No commit was created;
  this hash does not contain the artifacts listed above.
- Sources: current arXiv HTML and version history for HOLA/HLA
  (arXiv:2602.12128v2); official arXiv HTML for Based
  (arXiv:2402.18668v2), TaylorShift (arXiv:2403.02920v2), and PolySketchFormer
  (arXiv:2310.01655v3); PMLR proceedings metadata for PolySketchFormer; and
  TLA (arXiv:2609.36529v1) for chronology and the earlier two-factor state.
- Work performed: derived the F=2 Kronecker feature identity and causal
  lifted-state recurrence; compared it with HOLA's state, TLA's order-three
  state, and the earlier polynomial-attention equations; separated the
  quadratic Taylor component from the complete polynomial; checked the
  Keyless and complete-prefix kernel criteria; and recorded source-version
  chronology and title metadata inconsistency. Added and ran an isolated
  NumPy unittest for the direct, lifted-state, and tensor-state identities
  with `py -m unittest research.diagnostics.test_factorized_attention_identity`.
- Result: the aligned F=2 score/read is exactly the same lifted linear
  operator, including its tensor reshape form, but this does not imply
  complete-model equivalence. Based/TaylorShift provide prior art for the
  tied quadratic component, while their full degree-two score contains
  additional terms. HOLA v2 postdates TLA v1. The diagnostic passed at
  1e-12 tolerance with maximum absolute errors of 3.552713678800501e-15;
  it checks algebra only. No KSKBL candidate is admitted; Phases 4–6 remain
  gated.
- Scope: no source code, data, figures, experiment results, or model
  checkpoints were copied or reproduced. Source-reported results were not
  reproduced. Pyink was unavailable; source line length was checked manually.
  Human review remains pending.

## 2026-12-06 — Triadic Linear Attention prior-art follow-up

- Artifacts: `TRIADIC_LINEAR_ATTENTION_PRIOR_ART_SCREEN.md`, P205, and
  cross-references in `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
  `ORIGINALITY.md`, `DESIGN_SPACE.md`, `FOUNDATIONS.md`, `PHASE_STATUS.md`,
  `PITFALLS.md`, `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Sources: Sieberling et al., arXiv:2609.36529v1 and Herranz-Celotti et al.,
  arXiv:2609.12814v1; official arXiv PDFs and full HTML inspected. The
  official NeurIPS page and PDF for Schlag and Schmidhuber (2018) were also
  inspected. Smolensky (1990) was noted as cited by TLA; its original full
  text was not inspected.
- Work performed: expanded both base read equations, constructed an
  explicit invertible tensor-mode permutation, compared the delta/decay
  restrictions, checked Keyless and sequence-kernel criteria, and compared
  TLA's cited third-order recurrent tensor-product predecessor at the
  component/task level.
- Result: the additive triadic state/read operators are exactly equivalent
  under the permutation. Scalar-decay delta updates also coincide under
  matched features/gates; TLA's per-slice decay and complete model designs
  differ. Both fail the strict Keyless gate. No KSKBL candidate was opened.
- Scope: no source code, data, figures, experiments, or reported results
  were copied or reproduced. Human review remains pending.

## 2026-12-06 — RunningTensor prior-art screen

- Artifacts: `RUNNINGTENSOR_PRIOR_ART_SCREEN.md`, P203–P204, and related
  entries in `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`,
  `DESIGN_SPACE.md`, `FOUNDATIONS.md`, `PHASE_STATUS.md`, `PITFALLS.md`,
  `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Source: Herranz-Celotti, Rrapaj, and Guigue, arXiv:2609.12814v1; official
  arXiv PDF and HTML. The PDF title page was checked because the abstract
  metadata omits one of its three listed authors.
- Work performed: transcribed the rank-one third-order recurrence, two-axis
  query read, linear-attention special case, query-skip and Delta updates;
  expanded the read over historical tokens; checked the conditional
  tensor-product feature interpretation, Keyless status, and width-dependent
  resource cost.
- Result: direct prior art for higher-order recurrent address memory, not a
  Keyless KSKBL core or a complete-model equivalent to K0–K18. No candidate
  was opened.
- Scope: no source code, data, figures, reported results, tests, or
  experiments were copied, reproduced, or run. Human review remains pending.

## 2026-12-05 — innovation-driven Kalman-gain selectivity audit

- Artifact: `KALMAN_GAIN_SELECTIVITY_PRIOR_ART_SCREEN.md`, P202, and
  cross-references in `FOUNDATIONS.md`, `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
  `ORIGINALITY.md`, `DESIGN_SPACE.md`, `PHASE_STATUS.md`, `PITFALLS.md`,
  `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Sources: Tan et al., *Applied Sciences* 15(23), 12684 (2025), DOI
  `10.3390/app152312684`, publisher full text; Wang et al., arXiv:2512.16723v1
  (2025), later *Information Sciences* 745, 123421 (2026), DOI
  `10.1016/j.ins.2026.123421`, full arXiv HTML and publisher preview.
- Work performed: transcribed the innovation/gain recurrences, KOSS's
  continuous-time update, derivative term, and segment-wise scan; compared
  them with the project's kernel, Keyless, and causal-streaming criteria.
  Independently derived a scalar multi-regime counterexample to exact gain
  identification from a single innovation value.
- Result: direct prior art for innovation-conditioned state selection, not
  an operative Mercer sequence kernel or a complete KSKBL model. No candidate
  was opened. The counterexample limits a general sufficiency claim but does
  not rule out learned approximation under restricted regimes.
- Scope: no source code, data, figures, or reported results were copied or
  reproduced. No tests or experiments were run. Human review remains pending.

## 2026-12-05 — Kernel Bayes filter audit

- Artifact: `KERNEL_BAYES_FILTER_PRIOR_ART_SCREEN.md`, P198, and
  cross-references in `FOUNDATIONS.md`, `PRIOR_ART.md`,
  `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`, `DESIGN_SPACE.md`,
  `PHASE_STATUS.md`, `PITFALLS.md`, `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Sources: Fukumizu, Song, and Gretton (2013), JMLR 14(82), 3753–3783;
  Xu, Chen, Doucet, and Gretton (2022), ICML, PMLR 162, 24524–24538. Both
  primary papers and official JMLR/PMLR records were inspected.
- Work performed: transcribed the RKHS posterior embedding, conditional
  kernel Bayes update, and latent transition propagation; derived the PSD
  prefix-kernel pullback; separated training-support lookup and Gram storage
  from active-stream state; compared the update semantics with K1's
  finite-horizon closure counterexample and the HSE-PSR record.
- Result: direct family-level prior art for recursive kernel belief-state
  updates under latent-Markov filtering assumptions. This is not a generic
  next-token learner and is not complete-model equivalence to K0–K18. No
  KSKBL candidate was opened.
- Scope: no source code, data, figures, or reported experiments were copied
  or reproduced. No tests or experiments were run. Human review remains
  pending.

## 2026-12-05 — Online KKL-KPCA observer audit

- Artifact: `KERNEL_KKL_KPCA_ONLINE_PRIOR_ART_SCREEN.md`, P196, and
  cross-references in `FOUNDATIONS.md`, `PRIOR_ART.md`,
  `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`, `DESIGN_SPACE.md`,
  `PHASE_STATUS.md`, `PITFALLS.md`, `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Sources: Wentao Tang, *AIChE Journal* 69(12), e18224 (2023), DOI
  `10.1002/aic.18224`, including the publisher abstract and accessible 2023
  preprint; Paul Honeine (2012), DOI `10.1109/TPAMI.2011.270`, online KPCA;
  Tang and Weeks (2024), DOI `10.1016/j.ifacol.2024.08.433`; Woelk and Tang
  (2024), DOI `10.1002/cjce.25403`; the repository's primary-source screen
  of Siyahjani et al. (2014) and Motiian et al. (2017) KSS models.
- Work performed: inspected Tang's causal KKL state, Gaussian Mercer-kernel
  KPCA read, novelty residual, inverse-Gram insertion update, coefficient
  adaptation, and conditional dictionary bound. Independently derived the
  kernel pullback to observed prefixes, the support-separation expression,
  and a dimension-dependent Euclidean packing bound. Audited the query's
  access to stream-derived support states and separated this mechanism from
  the offline KRR observer screen in P195.
- Result: direct mechanism-family prior art for an online causal kernelized
  state map. The project's Keyless classification is Potential Overlap
  because the current state queries stream-derived supports while the read
  returns KPCA coefficients rather than past observation values. No
  equivalence to a K0–K18 complete model or generic sequence predictor was
  established. No KSKBL candidate was opened.
- Scope: source code and reported simulations were not reproduced; no code,
  data, figures, or experiment results were copied. No tests or experiments
  were run. Human review remains pending.

## 2026-12-05 — KKL observer with kernel readout

- Artifact: `KERNEL_KKL_OBSERVER_PRIOR_ART_SCREEN.md`, P195, and
  cross-references in `FOUNDATIONS.md`, `PRIOR_ART.md`,
  `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`, `DESIGN_SPACE.md`,
  `PHASE_STATUS.md`, `PITFALLS.md`, `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Sources: Wentao Tang, “Data-Driven State Observers for Measure-Preserving
  Systems,” arXiv:2509.20596v2; Kazantzis and Kravaris (1998), publisher
  record and abstract for the earlier KKL observer lineage.
- Work performed: inspected the arXiv HTML for the KKL recurrence, the
  injectivity theorem, Koopman/RKHS connection, KRR objective and inference
  readout, support-state use, three data regimes, error bounds, and stated
  Lorenz experiments. Independently wrote the causal finite-prefix lift and
  proved that composition with the source's state-space Mercer kernel is PSD.
  Also derived the exact order-one recurrence match with K0 under the
  invertible state scaling \(s=z/(1-\beta)\); this is not full-model
  equivalence because the readouts and tasks differ.
- Result: this is broad mechanism-family prior art for causal fixed-size
  observer state plus an operative kernel readout. The kernel read uses
  dataset-level support states; it does not retrieve current-stream
  token-indexed values. The paper is not a generic sequence learner. This
  screen does not decide equivalence to any individual K0–K18 candidate. No
  candidate was opened.
- Scope: focused prior-art screen. Tang's reported results were not
  reproduced and the linked implementation was not audited. No source code,
  data, or figures were copied. No tests or experiments were run. Human
  review remains pending.

## 2026-12-05 — NvoFDE variable-order operator check

- Artifact: `NVOFDE_VARIABLE_ORDER_OPERATOR_AUDIT.md`, P193, diagnostic
  `diagnostics/nvofde_variable_order_inverse_witness.py`, and a scope
  clarification in `LOFT_RNN_PRIOR_ART_AUDIT.md`; cross-references are in
  the phase-status, research-log, pitfalls, and AI-use records.
- Source: Cui et al., “Neural Variable-Order Fractional Differential
  Equation Networks,” AAAI-25 (2025), official proceedings PDF, Section 3.1,
  Eqs. (4), (6), and (7).
- Work performed: used (x(t)=t) and (alpha_\varepsilon(t)=a+\varepsilon t)
  to derive the variable-order Caputo derivative and the first derivative of
  the proposed integral composition at constant order. Checked the analytic
  derivative with high-precision quadrature and centered differences.
- Result: (G'(0)=-\frac{a}{2}(\psi(2)+\frac12)\ne0), so no generic
  variable-order inverse identity holds for these displayed operators. This
  confirms, rather than contradicts, the paper's statement that general
  variable-order differential and integral cases differ.
- Scope: this does not invalidate the integral equation as a separate model,
  does not establish full-model equivalence with LOFT-RNN or KSKBL, and opens
  no candidate. The optional research dependency is isolated from runtime
  code. No KSKBL core, test, or reported experiment was added or reproduced.
  Human review remains pending.

## 2026-12-05 — LOFT-RNN variable-order fractional memory screen

- Artifact: `LOFT_RNN_PRIOR_ART_AUDIT.md`, P192, and cross-references in the
  prior-art, similarity, originality, phase-status, design-space, pitfalls,
  AI-use, research-log, and K9 derivation records.
- Sources: Rajchakit et al., DOI `10.1016/j.neunet.2026.109537`; official
  ScienceDirect and KFUPM records; Crossref metadata; an Ebiotrade page dated
  2026-08-22; Cui et al., AAAI-25 and arXiv:2503.16207; Huang et al., DOI
  `10.1016/j.cam.2019.112633`.
- Work performed: compared the exposed state/input-conditioned Caputo order
  with earlier adaptive variable-order fractional neural and recurrent
  mechanisms; checked full-history cost and the KSKBL kernel admission rule;
  separated DOI deposit, issue, and secondary abstract dates.
- Result: adaptive fractional order is occupied component-family prior art.
  The fractional lag operator alone is not a proved PSD sequence kernel.
  LOFT-RNN's exact online-first date and full-text equations remain
  unresolved; no complete-model equivalence or Keyless certification is
  made. No KSKBL candidate was opened.
- Scope: direct LOFT-RNN full-text access failed. The NvoFDE official paper
  was inspected at equation level; the 2020 source was checked through its
  publisher record and indexed excerpts. No code, data, figures, or reported
  results were copied or reproduced. Human review remains pending.

## 2026-12-05 — Echo prior-art and causality audit

- Artifact: `ECHO_PRIOR_ART_CAUSALITY_AUDIT.md`, P191, and
  `diagnostics/echo_sequence_max_causality_witness.py`; cross-references in
  the prior-art, similarity, originality, phase-status, design-space, and
  pitfalls records.
- Source: Sridhar and Johansen, “Echo: KV-Cache-Free Associative Recall with
  Spectral Koopman Operators,” CAIS 2026, DOI
  `10.1145/3786335.3813146`; primary arXiv v1 HTML, Sections 3.2 and 3.5,
  Appendices E, F, and I.
- Work performed: compared the sequence-max normalization with the causal
  chunk statistics; derived the ridge readout's scale dependence and an
  exact-rational scalar K=2 witness; checked the scale degree of each
  accumulated statistic.
- Result: Echo is adjacent prior art for constant-state kernel-ridge
  key-value retrieval, while its explicit query/key read fails the strict
  Keyless gate. Under the published equations, a full-sequence maximum can
  change an earlier output through the fixed ridge term. The suggested
  single squared rescaling does not apply to every statistic.
- Scope: no source implementation, reported result, or full model was
  reproduced. This is not a KSKBL candidate or originality certification.
  No third-party code, data, figures, or result was copied. Human review
  remains pending.

## Research artifact provenance — online RKHS prefix-learning boundary

- Artifact: ONLINE_RKHS_PREFIX_LEARNING_BOUNDARY.md, P187, and cross-
  references in PHASE_STATUS.md, PITFALLS.md, PRIOR_ART.md, ORIGINALITY.md,
  SIMILARITY_AUDIT.md, DESIGN_SPACE.md, RESEARCH_LOG.md, and AI_USAGE.md.
- Sources: Kivinen, Smola, and Williamson, “Online Learning with Kernels,”
  NIPS 2001; Cheng et al., “Implicit Online Learning with Kernels,”
  NeurIPS 2006; He and Kwok, “Simple Randomized Algorithms for Online
  Learning with Kernels,” *Neural Networks* 60 (2014), DOI
  <https://doi.org/10.1016/j.neunet.2014.07.006>.
- Work performed: derived the prefix-example representer update, tracked
  the resulting support expansion, and distinguished RKHS truncation,
  bounded support management, and explicit finite-feature primal updates.
- Result: P187 refines P106. It identifies generic online optimization as
  insufficient by itself to define a new causal sequence operator. No
  complete-model equivalence to KSKBL is asserted; support-set Keyless
  status remains representation-dependent.
- No code, data, figures, tests, experiments, or benchmark results were
  copied or produced. Human review remains pending.

## Research artifact provenance — rolling fingerprint sequence-kernel screen

- Artifact: ROLLING_FINGERPRINT_SEQUENCE_KERNEL_SCREEN.md, P186, and
  cross-references in PHASE_STATUS.md, PITFALLS.md, PRIOR_ART.md,
  ORIGINALITY.md, SIMILARITY_AUDIT.md, DESIGN_SPACE.md, RESEARCH_LOG.md,
  and AI_USAGE.md.
- Sources: Karp and Rabin, “Efficient Randomized Pattern-Matching
  Algorithms,” DOI <https://doi.org/10.1147/rd.312.0249>; Shi et al.,
  “Hash Kernels,” AISTATS 2009,
  <https://proceedings.mlr.press/v5/shi09a.html>; Király and Oberhauser,
  “Kernels for Sequentially Ordered Data,”
  <https://www.jmlr.org/papers/v20/16-314.html>; Wu et al., “Efficient
  Global String Kernel with Random Features,” DOI
  <https://doi.org/10.1145/3292500.3330923> and
  <https://arxiv.org/abs/1911.11121>.
- Work performed: derived the collision-kernel PSD argument, checked its
  relationship to randomized polynomial string fingerprints, and compared
  the construction with hash kernels, sequentialized kernels, and random
  string features used for classification.
- Result: rejected the direction before opening K19 because no distinct
  learner or capability was specified. Component overlap is documented;
  exact complete-model equivalence to one paper is not asserted. This is
  not a global originality determination.
- No code, data, figures, tests, experiments, or benchmark results were
  copied or produced. Human review remains pending.

## Research artifact provenance — predictive-relevance problem screen

- Artifacts: `PREDICTIVE_RELEVANCE_COMPRESSION_SCREEN.md`, P176–P178, and
  cross-references in `PRIOR_ART.md`, `DESIGN_SPACE.md`,
  `SIMILARITY_AUDIT.md`, `PHASE_STATUS.md`, `RESEARCH_LOG.md`, and
  `AI_USAGE.md`.
- Sources: Schmidhuber, “Learning Unambiguous Reduced Sequence
  Descriptions” (NIPS 1991), official record;
  Schmidhuber, Mozer, and Prelinger, “Continuous History Compression”
  (1993), author-hosted full text; Broadbent, Whiteley, Allison, and Lovett,
  “Conditional Distribution Compression via the Kernel Conditional Mean
  Embedding” (NeurIPS 2025), official paper and DOI 10.52202/085713-2665;
  Fukumizu, Gretton, Sun, and Schölkopf, “Kernel Measures of Conditional
  Dependence” (NIPS 2007), official proceedings abstract and author-hosted
  full paper; Schmidhuber, “Netzwerkarchitekturen, Zielfunktionen und
  Kettenregel” (Habilitation thesis, TUM, 1993), author-hosted full text and
  HTML Chapter 7.
- Work performed: derived a counterexample separating event surprisal from
  future-law change, defined a conditional future-law MMD diagnostic under
  explicit qualifications, and inspected Section 5 of the 1993 paper for its
  future-law noise criterion and reverse-chunker update proposal. Screened
  against conditional distribution compression, RKHS dependence measures,
  surprise-weighted RAAM history compression, and existing K4/K14 records.
  Derived the conditional-independence null for the diagnostic under a
  characteristic kernel, recording it as an elementary property rather than
  a new theorem. Flagged the Habilitation HTML's internally inconsistent
  example for its update-strength function and kept its reported historical
  RAAM results separate from reproduced evidence.
- Result: substantial overlap in the problem and memory-control direction
  was identified; no equivalence to the exact MMD diagnostic or complete
  KSKBL model is claimed. No distinct causal bounded-state mechanism or
  learning contribution was established. No K18 was opened; no originality
  claim was made. No code, tests, experiments, source data, or figures were
  copied or reproduced. Historical experiment results were not independently
  reproduced. Human review remains pending.

## Research artifact provenance — sequence-kernel admission clarification

- Artifacts: `FOUNDATIONS.md`, `KERNEL_OPERATIONALITY_GATE.md`, P179,
  `PHASE_STATUS.md`, `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Sources: the private project specification's definition requirements and the
  existing KSKBL mathematical definitions and candidate-admission contract.
  No new external source was used in this clarification.
- Work performed: reviewed the Keyless, Sequence, Kernel-Based, Learning,
  and core-operator predicates against the supplemental kernel operationality
  checklist. Identified that naming tokens as an allowed kernel domain could
  be read as allowing a token kernel alone to satisfy the sequence-kernel
  requirement. Clarified that a token kernel may be a component only when the
  candidate specifies a positive-definite sequence-level lift or causal
  history feature map and shows that the lift materially affects inference.
  Preserved the full-function ban on query-addressed retrieval of historical
  token values.
- Result: no algorithm, candidate, or originality assessment changed. The
  updated gate is a project-specific definition and audit constraint, not a
  mathematical novelty claim. K0–K17 remain rejected; no core code or tests
  were added.

## Research artifact provenance — OHSVGP gate classification audit

- Artifacts: `KERNEL_OPERATIONALITY_GATE.md`,
  `HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`, `FOUNDATIONS.md`,
  `PHASE_STATUS.md`, `PITFALLS.md` P180, and cross-references in
  `DESIGN_SPACE.md`, `ORIGINALITY.md`, `SIMILARITY_AUDIT.md`,
  `WHITEPAPER.md`, `AI_USAGE.md`, and `RESEARCH_LOG.md`.
- Sources: Chen et al., “Recurrent Memory for Online Interdomain Gaussian
  Processes,” official arXiv v4 full text at
  <https://arxiv.org/html/2502.08736v4> and official NeurIPS 2025 record at
  <https://proceedings.neurips.cc/paper_files/paper/2025/hash/c402501846f9fe03e2cac015b3f0e6b1-Abstract-Conference.html>.
- Work performed: compared the source's process-input covariance, time-varying
  HiPPO interdomain functionals, recurrent covariance updates, and online
  variational inference with the project's tightened kernel-operationality
  definition. Separated the broad operational prior-art classification from
  the absence of an explicit pairwise kernel over observed complete histories
  and from equivalence to a deterministic neural architecture.
- Result: retained OHSVGP as direct broad prior art for kernel-dependent
  causal history memory; made no complete-history Mercer-kernel, full-model
  equivalence, or KSKBL originality claim. This is an equation-level project
  inference, not a classification stated by the source authors. No code,
  tests, or experiments were added or run. Human review remains pending.

## Research artifact provenance — adaptive kernel dictionary screen

- Artifacts: `KERNEL_DICTIONARY_ADAPTATION_PRIOR_ART_SCREEN.md`, P181, and
  cross-references in `PRIOR_ART.md`, `DESIGN_SPACE.md`, `ORIGINALITY.md`,
  `SIMILARITY_AUDIT.md`, `PHASE_STATUS.md`, `RESEARCH_LOG.md`, and
  `AI_USAGE.md`.
- Source: Chafic Saide, Régis Lengelle, Paul Honeine, Cédric Richard, and
  Roger Achkar, “Nonlinear Adaptive Filtering Using Kernel-Based Algorithms
  with Dictionary Adaptation,” *International Journal of Adaptive Control
  and Signal Processing* 29(11), 1391–1410 (2015), DOI
  <https://doi.org/10.1002/acs.2548>. The publisher record and
  author-hosted full paper were inspected.
- Work performed: checked Eqs. 5–9 for the supervised center adaptation
  objective, gradient step, and coherence constraint; compared the operator
  with K8 and K17 and screened its sequence-kernel and Keyless scope.
- Result: recorded direct component-level prior art for adaptive kernel
  support centers. No exact K8/K17 or complete-model equivalence is claimed.
  The paper's experiments were not reproduced. No candidate, code, tests, or
  originality claim was added; human review remains pending.

## Repository provenance

- Project: Keyless Sequence Kernel-Based Learning (KSKBL).
- Research organization: Isvik-Team.
- Local checkout path: omitted from the public record.
- Initial inspection date: 2026-12-04 (Asia/Shanghai).
- Archive checkpoint: 2026-12-05.
- Git history: initialized for archival on 2026-12-05. The earlier candidate
  work predates Git history and has no per-candidate commits; the first commit
  is a source snapshot, not a reconstruction of the development timeline.
- Remote archive: personal repository, public as verified on 2026-12-06
  https://github.com/AbyssGG/Keyless-Sequence-Kernel-Based-Learning.
- Initial inspection found only the local internal instruction file. The
  archive snapshot contains 35 non-generated files; the virtual environment,
  caches, and build metadata are excluded by .gitignore.
- Existing license: none found. No license was selected or modified.
- Third-party research code copied: none.
- Third-party figures, datasets, or benchmark results copied: none.
- Dependency versions and license metadata for the local environment are
  inventoried in THIRD_PARTY_NOTICES.md and research/third_party_inventory.json.

## 2026-12-06 — first-party dual-license selection

- Project owner selected Apache-2.0 OR MIT for Isvik-Team first-party material
  in the current public source tree. Users may choose either license.
- License texts are stored separately as `LICENSE-APACHE` and `LICENSE-MIT`.
  Package metadata, citation metadata, contribution terms, and English and
  Chinese project documentation record the same selection.
- Third-party materials remain under their respective terms. Private internal
  materials and earlier repository snapshots are outside the license scope.
  This selection does not rewrite repository history or grant rights to
  third-party works in that history.
- At the time this license-selection checkpoint was recorded, no package had
  been uploaded, no release tag had been created, and no DOI had been issued.
- AI assistance helped update metadata and documentation. The project lead
  remains responsible for reviewing the scope and license texts.

## Candidate provenance

| Candidate | Date | Independent starting point | Related work and disposition | Commit |
| --- | --- | --- | --- | --- |
| K0: constant-decay accumulation | 2026-12-04 | Minimize per-token arithmetic while retaining a fixed-size state and a causal linear recurrence. | Restricted n = 1 case of the 2017 String Kernel NN recurrence with a learned decay vector; shared-decay subcase of the 2019 recurrent kernel-machine linear memory update; diagonal LTI system; invertibly rescaled simple exponential smoother. Its normalized λ = 1 boundary overlaps Average Attention. Rejected as a KSKBL core; retained as a diagnostic implementation. | No contemporaneous commit; predates Git initialization. |
| K1-A: finite-horizon characteristic-kernel future embedding | 2026-12-04 | Preserve the conditional law of a finite future block under a characteristic positive-definite kernel. | Exact restricted state-representation specialization of HSE-PSR under singleton action, matching finite test horizon/kernel, and population conditional operators; not full-algorithm equivalence. PSRNNs also cover predictive feature states and learned updates. The marginal state is not recursively closed in general. Rejected as a KSKBL core. An exact finite-distribution counterexample was written locally and tested. | No contemporaneous commit; predates Git initialization. |
| K1-B: bounded-information predictive compression | 2026-12-04 | Derive a state objective from a memory-rate constraint and predictive log loss. | Algebraically reduces to predictive rate-distortion / past-future information bottleneck. Rejected as a novel objective; no state transition was derived. | No contemporaneous commit; predates Git initialization. |
| K1-C: all-horizon predictive-equivalence quotient | 2026-12-04 | Preserve every finite-horizon conditional future law with the coarsest exact history partition. | Established PSR and causal-state representation. Rejected as a new mechanism; retained as a baseline definition of exact sufficiency. | No contemporaneous commit; predates Git initialization. |
| K2: finite-state predictive-law packing bound | 2026-12-04 | Quantify the minimum number of finite states needed to uniformly decode a separated family of finite-horizon conditional laws. | Derived the triangle-inequality packing bound and an exact point-mass witness. Rejected as a novel theorem or algorithm because the result is elementary and finite-state prediction / recursive-memory capacity have direct prior art. The exact-arithmetic script and tests check the point-mass formula; exhaustive assignments through six laws check only the combinatorial largest-cluster term. They do not prove the analytic TV minimax result, the general packing theorem, or a sequence model. A 2026-12-05 supplement derives the standard worst-case finite-block log-loss conversion from Pinsker; it does not change K2's disposition. The targeted existing test was rerun with 15 passes and did not expand the scope of verified claims. | No contemporaneous commit for the original derivation; it predates Git initialization. The supplements are archived in the 2026-12-05 research updates. |
| K3: antisymmetric ordered-pair state | 2026-12-05 | Distinguish order under a causal fixed-shape state and a positive-semidefinite sequence kernel. | Rejected as a novel core: the state is a fixed linear projection of established ordered second-order tensor features. An isolated PyTorch diagnostic checks the derived recurrence. | See Git history for this record. |
| K4: continuation-sensitive predictive distance | 2026-12-05 | Define a bounded-continuation behavioral distance to test whether approximate state merges remain stable after shared inputs. | Rejected before implementation: the semantic distance belongs to established behavioral-pseudometric and trace-equivalence work; it supplies neither a learned update nor a justified positive-definite kernel. | Initial record snapshot: `baf8f7e`. |
| K5: Hankel-rank predictive realization | 2026-12-05 | Use sequence prefix/suffix probabilities to derive a finite-state recursively updateable predictor. | Rejected before implementation: its finite-rank state and per-symbol transition matrices are established weighted-automaton/spectral-PSR realization machinery; the candidate specifies no positive-definite kernel. | Initial record snapshot: `baf8f7e`. |
| K6: discounted continuation kernel | 2026-12-05 | Test whether a discounted continuation-behavior distance can induce a PSD similarity over states. | Rejected before implementation: discounted trace distances are established; the exponential transform is a generic Schoenberg kernelization; no learned sequence state or learning rule results. | Initial record snapshot: `baf8f7e`. |
| K7: Hellinger-quantized predictive filtering | 2026-12-05 | Test whether finite-precision recursive predictive filtering can be made into a keyless kernel learner using a belief-space kernel. | Rejected before implementation: recursive quantized Bayesian filtering and differentiable HMM filtering are established; the Hellinger kernel is a standard metric substitution, and a positive two-state HMM counterexample rules out directly transferring Hilbert contraction. | Initial record snapshot: `2afa30e`; Hellinger expansion counterexample: `b465ee5`. |
| K8: basis-transported kernel mean state | 2026-12-05 | Preserve the semantics of a bounded RKHS history statistic when an online kernel basis changes, deriving transport from coordinate invariance. | Rejected before core implementation: it is the recursive empirical kernel mean followed by projection into a supplied moving subspace; its moment-based instantiation collides on reversal, the basis update is unspecified, and adaptive RKHS subspace filtering is prior art. An isolated NumPy identity witness is not core code. | Archive commit 6f9bd84. |
| K9: positive exponential-mixture history kernel | 2026-12-05 | Approximate a causal power-law lag response with a finite positive exponential mixture and use recurrent prefix features as a kernel map. | Rejected before core implementation: FRAC has an exactly matching fixed-bank K9 filter intersection under diagonal state rescaling; FRACTAL supplies adjacent fractional Jacobi/HiPPO projection-memory prior art and an unaugmented real LTI mode-filter intersection under matched rates and reads, without specifying KSKBL's required sequence-history Mercer kernel. VORT shares the fixed exponential-mode component but has a different GL coefficient law and keyed retrieval, and its displayed SOE theorem has scoped equation inconsistencies. Song (2026, arXiv:2610.08816v2, Theorem 1) also supplies a state-count/forecast-risk rate for the index-aligned power-law filter under a specified stationary process and linear-state class; this is external target-specific theory, not a K9 result or token-learning guarantee. The isolated NumPy witness is diagnostic only. See candidates/K9/DERIVATION.md, `FRACTAL_PRIOR_ART_AUDIT.md`, `VORT_PRIOR_ART_AUDIT.md`, P150–P152. | Archive commit fa1a608; prior-art scope follow-ups 2026-12-05. |
| K10: query-free stable weighted pooling | 2026-12-05 | Test whether itemwise relevance scoring can produce a stable causal fixed-memory summary with exact chunk combination. | Rejected before core implementation: query-free weighted pools, stable online softmax normalization, and weighted-value accumulation are established. The terminal itemwise summary is permutation invariant and has no kernel-dependent learning rule. One isolated NumPy witness checks identities only. See candidates/K10/DERIVATION.md. | `a9dc83d` (research archive); `b3c16e5` (provenance record). |
| K11: RKHS prediction and innovation correction | 2026-12-05 | Screen whether a causal RKHS state could be updated by a transition prediction and a feature-space observation innovation while avoiding per-token address retrieval. | Rejected as a core direction before implementation: the generic prediction/innovation update is equation-level component overlap with the Kernel Kalman Rule and conditional-embedding filters; no unmet task-level gap was established. See candidates/K11/DERIVATION.md. | `e932684` (research and audit record). |
| K12: finite-group product state with kernel readout | 2026-12-05 | Explore a causal order-sensitive fixed state by composing finite-group elements, then define a PSD kernel over the terminal states. | Rejected before implementation: equation-level review of Marchetti et al. (ICML 2026) establishes direct overlap in cumulative-product task and decoded prefix computation, while not establishing identity of latent state parameterizations or arbitrary kernel readouts. The state kernel is a standard pullback, and the product quotient loses distinctions not invariant to that product. No task-level gap or separate learning rule was established. See candidates/K12/DERIVATION.md. | `d3b642c` (initial archive); `b95d067` (full-text equation audit). |
| K13: truncated path-signature state | 2026-12-05 | Derive an order-sensitive finite tensor state from path increments and induce a sequence kernel from its feature map. | Rejected as a distinct core mechanism: it is a truncated path-signature feature state with standard chunk multiplication and inner-product kernel; direct signature-kernel and recurrent signature-feature prior art applies. See `candidates/K13/DERIVATION.md`. | `f03520c` (candidate disposition); `0643f1e`, `8351896`, `c83762c` (subsequent signature-prior-art screens). |
| K14: predictive-law quotient kernel | 2026-12-05 | Preserve only distinctions between finite-alphabet histories that change the entire conditional future law; construct a positive-definite kernel over those laws. | Rejected before implementation: the base weighted shared-prefix kernel has exact component-level prior art in Hamzi and Hutter (2026, Eq. 16), up to the empty-prefix term and extension to infinite paths. Predictive-law state semantics and conditioning/shift evolution also overlap kernel causal states and HSE-PSRs. The embedding distance is standard MMD under that kernel, and the Gaussian is a standard radial transform. The exact feature is infinite; finite truncation is not recursively closed for unrestricted processes. A follow-up derives the standard lower bound H >= q^m - 1 for a continuous exact encoder of every q-symbol horizon-m law; it is a scoped design constraint, not a new theorem or candidate. See `candidates/K14/DERIVATION.md` and the provenance note below. | `8912f63` (K14 derivation and audit); `599513a` (MMD decomposition and prior-art extension). |
| K15: circular predictive moments | 2026-12-05 | Track posterior information about a latent circular phase for causal next-symbol prediction, then test whether a finite positive kernel embedding yields a closed state update. | Rejected before implementation: the moment recurrence is circular Bayesian filtering, finite Fourier circular filters are established, positive kernel weights are removable coordinate scalings, and unrestricted finite moments are not closed. A restricted uniform-prior count filter is an exact Bayesian control with growing bit width, not a kernel mechanism. No learning experiment or core code was produced. See `candidates/K15/DERIVATION.md`; human review remains pending. | `72d9ce91df537078589fb61fb5f504cd01bb81b4` (candidate and initial diagnostics); `9cf1659fd5a2bd492d9bff79838a0822b8f72429` (conjugacy proof and restricted-process control). |
| K16: kernel-smoothed renewal-age hazard | 2026-12-05 | Predict the next event of an intermittent binary sequence from its elapsed time since the previous event, with an age-domain Mercer kernel. | Rejected before implementation: renewal age and discrete hazard are standard; kernel-smoothed renewal hazard and kernel-weighted risk-set estimation are prior art. The kernel is operative in prediction readout, but no new estimator or transition was found. Direct support storage and work scale with distinct training ages; no task-level novelty was established. See `candidates/K16/DERIVATION.md`. | Current research record; no implementation commit. |
| K17: RKHS projection transition | 2026-12-05 | Seek a norm-bounded, order-sensitive causal transition by projecting onto the current token's normalized RKHS section. | Rejected before implementation: its finite-feature transition is the generalized Householder family in DeltaProduct and matches SRM's tracking-channel equation under matched maps; exact infinite-RKHS support can grow with sequence length. No distinct task or learning contribution was established. See `candidates/K17/DERIVATION.md`. | Research artifact commit recorded in the section below; no implementation commit. |
| K18: discounted finite-history kernel regression | 2026-12-05 | Adapt a finite causal history-kernel predictor to drift while keeping persistent storage independent of stream length. | Rejected before implementation: the objective is standard exponentially weighted least squares in explicit sequence-kernel features. Discounted ridge yields standard EW-RLS; fixed ridge adds an isotropic correction without producing a distinct estimator. KRLS-T, DynaPOLK, and recursive nonstationary RKHS methods constrain the direction, without establishing complete-model equivalence. No distinct sequence operator, capability, or guarantee was established. No code, tests, or experiments were made. See `candidates/K18/DERIVATION.md`. | Research artifact record in this section; no implementation commit. |

## K16 candidate provenance

- Candidate: `research/candidates/K16/DERIVATION.md`.
- Date: 2026-12-05. Starting problem: next-event prediction in a binary
  discrete renewal process using elapsed time and an age-domain Mercer
  kernel.
- Independent work: derived the discrete renewal hazard, scalar age update,
  Bernoulli likelihood factorization, and a kernel-weighted empirical hazard
  estimator from the task definition. This derivation established no new
  mathematical result.
- Prior art: Türkmen et al. (2021), Gámiz and Lindqvist (2016), and Chen
  (2024), as cited in the candidate record. The first and third full texts
  were inspected; the second was accessible only as an abstract and
  bibliographic record.
- Disposition: rejected before implementation due to standard renewal-state
  and kernel-hazard estimator overlap. The kernel is operative in the
  prediction readout, but no distinct update or estimator was established;
  support storage grows with the number of distinct ages. Added and ran
  `research/diagnostics/renewal_hazard_identity.py`, a standard-library
  arithmetic witness; it is not model code or a learning experiment. No
  third-party code/data or reported experiments were used or reproduced.
  Human review remains pending; no originality certification was made.

## K16 streaming-hazard prior-art follow-up

- Artifact: `research/K16_STREAMING_HAZARD_PRIOR_ART_SCREEN.md` and its
  cross-references in `PRIOR_ART.md`, `ORIGINALITY.md`,
  `SIMILARITY_AUDIT.md`, `DESIGN_SPACE.md`,
  `PHASE_STATUS.md`, `RESEARCH_LOG.md`, `AI_USAGE.md`, and P154.
- Sources: Douma, Mokkadem, and Pelletier (2018),
  <https://doi.org/10.1016/j.jspi.2017.10.011>; Aurouet and Patilea (2025
  preprint/2026 journal), <https://arxiv.org/abs/2503.08356> and
  <https://doi.org/10.1007/s10985-025-09686-7>; Musta and Patilea (2026),
  <https://arxiv.org/abs/2611.22477>.
- Work performed: inspected the 2018 publisher abstract and indexed
  introduction, the Aurouet–Patilea arXiv full text and publisher record,
  and the Musta–Patilea arXiv full text. Distinguished recursive/one-pass
  statistical estimators from token-level causal sequence state. The
  2018 full text was unavailable; no exact equation comparison is claimed.
- Disposition: K16 remains rejected. No candidate, implementation, test,
  dataset, or learning experiment was added. No originality certification
  was produced; human review remains pending.

## Human responsibility

This is an AI-assisted working record, not an authorship determination or a
certification of originality. The project owner must verify citations, decide
whether further investigation is adequate, and review any future research
claim.

## Research artifact provenance — predictive sufficiency boundary

- Date: 2026-12-05.
- Artifact: `research/PREDICTIVE_SUFFICIENCY_BOUNDARY.md`.
- Type: AI-assisted mathematical derivation and literature-scoping note; not
  a numbered candidate and not an originality claim.
- Starting point: conditional Bayes risk for a state that is a deterministic
  function of sequence history.
- Sources: Gneiting and Raftery (2007) for strictly proper scoring rules;
  Littman, Sutton, and Singh (2001) and Brodu and Crutchfield (2022) for
  predictive-state and kernel causal-state prior art.
- New source code, copied code, datasets, and experiments: none.
- Repository tests: not run; no implementation was changed.
- Status: requires project-owner review; candidate registry and dispositions
  are unchanged.

## Research artifact provenance — prequential kernel-score screen

- Date: 2026-12-05.
- Artifact: `research/PREQUENTIAL_KERNEL_SCORE_SCREEN.md`.
- Type: AI-assisted Phase 1 prior-art and Phase 2 design-boundary screen; no
  numbered candidate and no originality claim.
- Sources: Bonnier and Oberhauser (arXiv:2111.06314); Pacchiardi et al.
  (JMLR 25, 2024); Dodson and Dutta (arXiv:2510.19110v2).
- Primary source materials inspected: official arXiv HTML, official JMLR
  full-text PDF, and official arXiv v2 HTML, respectively.
- New/copied code, data, figures, and reproduced experiments: none.
- Repository tests: not run; no implementation was changed.
- Candidate dispositions: unchanged; human review remains pending.

## Research artifact provenance — strict-score quotient and score cost

- Date: 2026-12-05.
- Artifacts: additions to `PREDICTIVE_SUFFICIENCY_BOUNDARY.md`,
  `PREQUENTIAL_KERNEL_SCORE_SCREEN.md`, and related audit records.
- Type: AI-assisted derivation of a standard strict-propriety consequence
  and source-specific operation-count analysis; not a candidate or novelty
  claim.
- Primary evidence: the inspected Gneiting–Raftery scoring-rule paper and
  the inspected Dodson–Dutta arXiv v2 equations and complexity discussion.
- New/copied code, data, figures, and reproduced experiments: none.
- Repository tests: not run; no implementation was changed.
- Status: K0–K12 dispositions unchanged; human review remains pending.

## Research artifact provenance — predictive-state and compression screen

- Date: 2026-12-05.
- Artifact: `research/PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md` and
  updates to the prior-art and originality audit records.
- Type: AI-assisted Phase 1 source review and Phase 2 design constraint; no
  candidate and no originality claim.
- Primary sources: Boots, Gordon, and Gretton (UAI 2013), including the
  author-hosted full text and Eqs. 17, 20–22, and 56–57; Hahn and Futrell
  (Entropy 2019), including the predictive rate-distortion objective and
  recurrent encoder/decoder equations.
- New/copied code, data, figures, and reproduced experiments: none.
- Repository tests: not run; no implementation was changed.
- Candidate dispositions: K0–K12 unchanged; human review remains pending.

## Research artifact provenance — K13 truncated path-signature screen

- Date: 2026-12-05.
- Artifacts: `candidates/K13/DERIVATION.md`, `PRIOR_ART.md`,
  `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`, `PHASE_STATUS.md`, and P25 in
  `PITFALLS.md`.
- Type: Independent derivation of the standard truncated path-signature
  recurrence followed by equation-level comparison to signature-kernel and
  recurrent signature-feature prior art. This is a rejected candidate, not
  an originality claim.
- Sources: Király and Oberhauser (JMLR 2019); Salvi et al. (SIAM J. Math.
  Data Sci. 2021); Tóth et al. (AISTATS/PMLR 2025). Primary publisher records
  were checked; no source implementation was copied or run.
- New/copied code, data, figures, and experiments: none.
- Repository tests: not run; no implementation was changed.
- Candidate disposition: K13 rejected before implementation. K0–K13 remain
  rejected as cores; human review remains pending.
- Git commit: `f03520c` (candidate derivation and audit records).

## Research artifact provenance — SSM kernel terminology audit

- Date: 2026-12-05.
- Artifacts: `FOUNDATIONS.md`, `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
  `PHASE_STATUS.md`, `RESEARCH_LOG.md`, and P75 in `PITFALLS.md`.
- Type: Independent two-step counterexample verifying that a cited SSM
  impulse-response coefficient matrix need not be a Mercer/RKHS kernel. This
  is a terminology clarification and prior-art record, not a candidate or
  originality claim.
- Source: Anonymous, double-blind manuscript *On Structured State-Space
  Duality*, OpenReview PDF marked “Under review as a conference paper at ICLR
  2026”; equations 3.2–3.3 and the first-page abstract were inspected.
- New/copied code, data, figures, and experiments: none.
- Repository tests: not run; no implementation was changed.
- Candidate dispositions: K0–K13 unchanged; human review remains pending.
- Git commit: `d8227bb` (definition, counterexample, prior-art, and audit records).

## Research artifact provenance — Bai–Xue temporal-kernel screen

- Date: 2026-12-05.
- Artifacts: `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `PHASE_STATUS.md`,
  `RESEARCH_LOG.md`, and P76 in `PITFALLS.md`.
- Type: Scoped prior-art review of an attention-derived temporal-kernel
  forecasting method. The exact mechanism remains unresolved because the
  full article was not accessible. This is not an equivalence or originality
  claim and did not open a KSKBL candidate.
- Source: Bai and Xue (2025), *Knowledge-Based Systems* 320, 113623,
  https://doi.org/10.1016/j.knosys.2025.113623. Inspected official publisher
  metadata, abstract, introduction, and methodology summary only. Full
  equations, code, and experimental results were not inspected or reproduced.
- New/copied code, data, figures, and experiments: none.
- Repository tests: not run; no implementation was changed.
- Candidate dispositions: K0–K13 unchanged; human review remains pending.
- Git commit: `92d089c` (scoped prior-art and audit records).

## Research artifact provenance — kernel-core admission clarification

- Date: 2026-12-05.
- Artifacts: `FOUNDATIONS.md`, `PREDICTIVE_SUFFICIENCY_BOUNDARY.md`,
  `PREQUENTIAL_KERNEL_SCORE_SCREEN.md`, and `PITFALLS.md` (P69).
- Type: AI-assisted consistency correction to the project-specific admission
  contract, based on the project requirement that the inference-time core be
  a Keyless Sequence Kernel mechanism; no candidate or originality claim.
- New/copied code, data, figures, and experiments: none.
- Repository tests: not run; no implementation was changed.
- Candidate dispositions: K0–K12 unchanged; human review remains pending.

## Research artifact provenance — restricted K1-A/HSE-PSR mapping

- Date: 2026-12-05.
- Artifacts: `candidates/K1/DERIVATION.md`,
  `PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md`, and audit-log updates.
- Type: AI-assisted algebraic comparison of state representations; standard
  operator reduction, not a new theorem, candidate, or originality claim.
- Source: Boots, Gordon, and Gretton (UAI 2013), HSE-PSR Eq. 17 and its
  singleton-action specialization; source record and full text are linked in
  the screen.
- New/copied code, data, figures, and experiments: none.
- Repository tests: not run; no implementation was changed.
- Candidate dispositions: K0–K12 unchanged; human review remains pending.

## Research artifact provenance — K12 equation-level source review

- Date: 2026-12-05.
- Artifacts: K12 derivation, prior-art and similarity records, originality
  summary, phase status, research log, and P77 in PITFALLS.md.
- Type: Equation-level source audit that refines the scope of an existing
  rejected candidate; it does not introduce a candidate or originality claim.
- Sources: Marchetti et al., ICML 2026 PMLR record and authors' arXiv v2 full
  HTML, Sections 5.1–5.2, Eqs. 19–26. The review checked the quadratic RNN
  recurrence and constructive weights, decoded prefix-product property,
  fixed-in-sequence-length width, parallel tree, and explicit limitation that
  the construction does not analyze optimizer convergence. Fukumizu et al.,
  NeurIPS 2008 full paper remains the group-kernel source.
- New/copied code, data, figures, and reproduced experiments: none.
- Repository tests: not run; no implementation changed.
- Candidate disposition: K12 remains Rejected; human review remains pending.
- Git commit: b95d067 (equation-level review); this provenance update follows.

## Research artifact provenance — RFSF-TRP streaming recurrence audit

- Date: 2026-12-05.
- Artifacts: RFSF_STREAMING_AUDIT.md,
  diagnostics/rfsf_trp_streaming_identity.py, PRIOR_ART.md,
  SIMILARITY_AUDIT.md, DESIGN_SPACE.md, PHASE_STATUS.md, RESEARCH_LOG.md,
  and P80 in PITFALLS.md.
- Type: Equation-level prior-art review and independent derivation of an
  online recurrence from the published RFSF-TRP feature equation. No new
  KSKBL candidate or originality claim was created.
- Sources: Tóth, Oberhauser, and Szabó, Random Fourier Signature Features,
  SIAM Journal on Mathematics of Data Science 7(1), 329–354 (2025),
  DOI 10.1137/23M1620478; full arXiv:2311.12214v2 HTML inspected, including
  Eqs. 17–26 and 37–42, Theorems 3, 6, and 9, Remarks 4, 7, and 10, and
  Algorithms 1–3. Publisher full text was access-restricted. Author code and
  reported experiments were not reproduced.
- New/copied code, data, and figures: The diagnostic script was written
  independently and uses NumPy only; no third-party code or data was copied.
- Diagnostic: Seeded enumeration/recurrence identity over 8 prefixes had
  maximum absolute error 1.776e-15; one realized feature Gram matrix had
  minimum eigenvalue 0.6419. This is not a test-suite, theorem, learning, or
  performance result.
- Repository tests: not run; no core implementation changed.
- Candidate disposition: K0–K13 unchanged; human originality review remains
  pending. Phases 4–6 remain incomplete.
- Git commit: 0643f1e (RFSF audit); this provenance update follows.

## Research artifact provenance — RFSF-DP recurrence follow-up

- Date: 2026-12-05.
- Artifacts: updates to RFSF_STREAMING_AUDIT.md,
  diagnostics/rfsf_trp_streaming_identity.py, PRIOR_ART.md,
  SIMILARITY_AUDIT.md, DESIGN_SPACE.md, ORIGINALITY.md,
  candidates/K13/DERIVATION.md, PHASE_STATUS.md, RESEARCH_LOG.md, and P80–P82
  in PITFALLS.md.
- Type: Further equation-level review of RFSF-DP and independent recurrence
  derivation. No new candidate or originality claim was created.
- Source: The same full arXiv v2 HTML, specifically Definition 5, Eq. 31,
  Theorem 6, Remark 7, and Algorithm 2. The publisher full text remains
  access-restricted.
- Diagnostic: The explicit tensor sums and recurrence matched over 8
  prefixes (maximum absolute error 8.882e-16); the realized Gram matrix
  minimum eigenvalue was 0.09017. The initial comparison failed because the
  two diagnostic feature vectors used different direct-sum block orderings;
  the layout was corrected and the failure recorded as P81.
- Repository tests: not run; no core implementation changed.
- Style checks: Pyink check passed; Pylint rated the diagnostic 10.00/10 after
  fixing findings without disabling rules.
- Candidate disposition: K0–K13 unchanged; human originality review remains
  pending. Phases 4–6 remain incomplete.
- Git commit: 8351896 (RFSF-DP recurrence follow-up); provenance update follows.

## Research artifact provenance — infinite-memory predictive-state review

- Date: 2026-12-05.
- Artifacts: PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md, PRIOR_ART.md,
  SIMILARITY_AUDIT.md, DESIGN_SPACE.md, ORIGINALITY.md, PHASE_STATUS.md,
  RESEARCH_LOG.md, and P83–P84 in PITFALLS.md.
- Type: Equation- and theorem-level prior-art review, followed by an explicit
  finite-rank-kernel derivation and conjugate-state inference. These are
  independent mathematical interpretations of the cited assumptions, not
  source-attributed claims. No new candidate or originality claim was created.
- Sources: Michael Wieck-Sosa and Cosma Rohilla Shalizi, arXiv:2609.38524v4,
  revised 2026-11-17. Full arXiv HTML inspected for Eqs. 3–17, Theorems 1–5,
  Sections 2.1–2.4, and the stated assumptions and experiment setup. Tal Amir,
  Steven J. Gortler, Ilai Avni, Ravina Ravina, and Nadav Dym, NeurIPS 36
  (2023), DOI 10.52202/075280-1845. The official proceedings paper and
  abstract were inspected to trace the finite-witness theorem that the 2026
  paper applies. Proofs and reported 2026 experiments were not independently
  reproduced.
- New/copied code, data, figures, and experimental results: none.
- Repository tests: not run; no implementation changed.
- Candidate disposition: K0–K13 unchanged; no candidate was opened. Human
  originality review remains pending. Phases 4–6 remain incomplete.
- Git commits: f447522 (initial predictive-state source review), 8921e42
  (provenance for the initial review), 7012fef (corrected induced-kernel
  interpretation and P84), and this follow-up for the correction's hash.

## Research artifact provenance — KAPS-related eigenfunction-filter audit

- Date: 2026-12-05.
- Artifacts: KAPS_TRANSFER_AUDIT.md, PRIOR_ART.md, SIMILARITY_AUDIT.md,
  DESIGN_SPACE.md, K8 derivation, ORIGINALITY.md, PHASE_STATUS.md, RESEARCH_LOG.md,
  and P78–P79 in PITFALLS.md.
- Type: Equation-level review of a related prior-art paper and an independent
  finite-dimensional counterexample for its weight-transfer choices. No
  KSKBL candidate or originality claim was created.
- Sources: Li and Príncipe, arXiv:2501.08989v1 full HTML, Eqs. 18–38 and
  Algorithms 1–5; official publisher-indexed abstract/introduction for the
  2026 KAPS article. The exact version relationship was not verified, and the
  2026 article's full equations were inaccessible. The audit compares the
  preprint equations only. Hallgren and Northrop's incremental kernel-PCA
  paper and Bunch, Nielsen, and Sorensen's rank-one eigenproblem paper were
  checked as cited antecedents.
- New/copied code, data, figures, and reproduced experiments: none.
- Repository tests: not run; no implementation changed.
- Candidate dispositions: K0–K13 unchanged; K8 remains Rejected and human
  originality review remains pending.
- Git commit: 53c8fd5 (equation audit and prior-art record).

## Research artifact provenance — Spectral Mean Flows screen

- Date: 2026-12-05.
- Artifacts: `SPECTRAL_MEAN_FLOW_SCREEN.md`, updates to `PRIOR_ART.md`,
  `SIMILARITY_AUDIT.md`, `DESIGN_SPACE.md`, `ORIGINALITY.md`, `PITFALLS.md`,
  `PHASE_STATUS.md`, `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Type: AI-assisted equation-level review of adjacent prior art, an
  independently checked mathematical scope distinction, and documentation.
  No KSKBL candidate or originality claim was created.
- Sources: Jinwoo Kim, Max Beier, Petar Bevanda, Nayun Kim, and Seunghoon
  Hong, “Sequence Modeling with Spectral Mean Flows,” NeurIPS 38 (2025),
  DOI 10.52202/085713-4422. The official 37-page proceedings PDF and the
  arXiv v1 HTML appendix were inspected for the sequence mean embedding,
  product kernel, HMM conditional mean operators, spectral approximation,
  tensor-network expression, flow-matching objective, complexity statement,
  experiments, and limitations. The primary source is linked in the screen.
- Scope: Classed as substantial adjacent prior art for global sequence-kernel
  generation and operator factorization. No causal prefix-state equivalence
  was identified in the inspected equations. This is not an exhaustive
  literature search.
- New/copied code, data, figures, and reproduced experimental results: none.
- Repository tests: not run; no implementation changed.
- Candidate disposition: K0–K13 unchanged; no candidate was opened. Human
  originality review remains pending. Phase 3 remains open; Phases 4–6 remain
  incomplete and Phases 7–8 remain not started.
- Git commit: 1415d50 (initial source and audit record); this provenance
  follow-up records its hash.

## Research artifact provenance — memory-bounded kernel selection screen

- Date: 2026-12-05.
- Artifacts: `ONLINE_KERNEL_SELECTION_MEMORY_SCREEN.md`, updates to
  `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `DESIGN_SPACE.md`, `ORIGINALITY.md`,
  `PITFALLS.md`, `PHASE_STATUS.md`, `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Type: AI-assisted primary-source review of adjacent online kernel-learning
  work and a scoped comparison to the KSKBL causal-state requirements. No
  candidate or originality claim was created.
- Sources: Jun-Fan Li and Shi-Zhong Liao, “Learnability in Online Kernel
  Selection with Memory Constraint via Data-dependent Regret Analysis,”
  *Journal of Computer Science and Technology* 40 (2025), 73–84, DOI
  10.1007/s11390-024-2896-z; arXiv:2407.00916. The arXiv full text was
  inspected for the setup, algorithms, main theorem statements, and
  experimental methodology. Code and reported experiments were not
  reproduced.
- New/copied code, data, figures, and reproduced results: none.
- Repository tests: not run; no implementation changed.
- Candidate disposition: K0–K13 unchanged; no candidate was opened. Human
  originality review remains pending. Phase 1 remains in progress; Phase 3
  remains open and Phases 4–6 remain incomplete.
- Git commit: 8fc4786 (initial source and audit record); this provenance
  follow-up records its hash.

## Research artifact provenance — selective SSM rough-path screen

- Date: 2026-12-05.
- Artifacts: SELECTIVE_SSM_ROUGH_PATH_SCREEN.md and updates to
  FOUNDATIONS.md, PRIOR_ART.md, SIMILARITY_AUDIT.md, DESIGN_SPACE.md,
  ORIGINALITY.md, PITFALLS.md, PHASE_STATUS.md, RESEARCH_LOG.md, and
  AI_USAGE.md.
- Type: AI-assisted review of a primary-source theory paper, a scoped
  mathematical derivation of the state-feature Gram kernel, and documentation.
  No KSKBL candidate or originality claim was created.
- Source: Nicola Muca Cirone, Antonio Orvieto, Benjamin Walker, Cristopher
  Salvi, and Terry Lyons, “Theoretical Foundations of Deep Selective
  State-Space Models,” NeurIPS 37 (2024), DOI 10.52202/079017-4041. The
  official proceedings paper was inspected for the CDE formulation,
  approximation theorems, signature expansion, and experiment setup. Code,
  data, figures, and reported results were not copied or reproduced.
- Mathematical scope: For any fixed finite-dimensional prefix map, the Gram
  identity proves positive semidefiniteness and rank at most the state
  dimension. The resulting scope criterion distinguishes this post-hoc
  interpretation from an operative kernel-derived algorithm; it does not
  prove characteristicness, full-model equivalence, or novelty.
- Repository tests: not run; no implementation changed.
- Candidate disposition: K0–K13 unchanged; no candidate was opened. Human
  originality review remains pending. Phase 1–2 remain in progress; Phase 3
  remains open and Phases 4–6 remain incomplete.
- Git commit: 38425fb (initial source and audit record); this provenance
  follow-up records its hash.

## Research artifact provenance — kernel occupation readout screen

- Date: 2026-12-05.
- Artifacts: KERNEL_OCCUPATION_READOUT_SCREEN.md and updates to
  PRIOR_ART.md, SIMILARITY_AUDIT.md, DESIGN_SPACE.md, ORIGINALITY.md,
  PITFALLS.md, PHASE_STATUS.md, RESEARCH_LOG.md, AI_USAGE.md, and
  docs/WHITEPAPER.md.
- Type: AI-assisted primary-source review, an independently derived
  occupation-kernel identity and order-invariance check, and documentation.
  No KSKBL candidate or originality claim was created.
- Source: Yuto Inui, Masahiro Ikeda, Takuya Konishi, and Yoshinobu Kawahara,
  “Kernel Occupation Readout for Oscillatory Recurrent Neural Networks,”
  Proceedings of the 40th Annual Conference of the Japanese Society for
  Artificial Intelligence (2026), session 4M4-GS-2e-03, DOI
  10.11517/pjsai.JSAI2026.0_4M4GS2e03. The official four-page J-STAGE paper
  was inspected. Code, data, figures, and reported results were not copied
  or reproduced.
- Mathematical scope: The exact occupation KME induces a PSD kernel on
  hidden-state trajectories and is invariant to permutations of the hidden
  state list. This does not show permutation invariance of the upstream RNN,
  a causal next-token operator, or novelty.
- Repository tests: not run; no implementation changed.
- Candidate disposition: K0–K13 unchanged; no candidate was opened. Human
  originality review remains pending. Phase 1–2 remain in progress; Phase 3
  remains open and Phases 4–6 remain incomplete.
- Git commit: 63c71fa (initial source and audit record); this provenance
  follow-up records its hash.

## Research artifact provenance — K-prop temporal-filter screen

- Date: 2026-12-05.
- Artifacts: TEMPORAL_FILTER_KERNEL_SCREEN.md and updates to
  FOUNDATIONS.md, PITFALLS.md, PRIOR_ART.md, SIMILARITY_AUDIT.md,
  DESIGN_SPACE.md, PHASE_STATUS.md, RESEARCH_LOG.md, and AI_USAGE.md.
- Type: AI-assisted primary-source review, an independently derived
  two-point symmetry check, and documentation. No KSKBL candidate or
  originality claim was created.
- Source: Bingkun Liu, Paul Haider, Federico Benitez, Mihai A. Petrovici,
  and Walter Senn, “K-prop: Deep Online Learning by Backpropagating Temporal
  Kernels,” arXiv:2611.12530 (2026), accepted at NeurIPS 2026. The complete
  arXiv HTML/PDF and official conference downloads listing were inspected.
  No code, data, figures, or reported results were copied or reproduced.
- Mathematical scope: The paper's causal exponential impulse response
  fails symmetry when interpreted as a lag function. This only rejects that
  displayed object as a standard Mercer kernel; it does not rule out a
  distinct symmetric kernel constructed from a filter.
- Repository tests: not run; no implementation changed.
- Candidate disposition: K0–K13 unchanged; no candidate was opened. Human
  originality review remains pending. Phase 1–2 remain in progress; Phase 3
  remains open and Phases 4–6 remain incomplete.
- Git commit: 8bd63ce (initial source and audit record); this provenance
  follow-up records its hash.

## Research artifact provenance — kVNN Volterra kernel screen

- Date: 2026-12-05.
- Artifacts: KVNN_PRIOR_ART_SCREEN.md and updates to PRIOR_ART.md,
  SIMILARITY_AUDIT.md, DESIGN_SPACE.md, PITFALLS.md, ORIGINALITY.md,
  PHASE_STATUS.md, RESEARCH_LOG.md, AI_USAGE.md, and docs/WHITEPAPER.md.
- Type: AI-assisted primary-source review, independent equation-level
  comparison, and documentation. No KSKBL candidate or originality claim
  was created.
- Source: Haoyu Yun, Hamid Krim, and Yufang Bao, “KVNN: Learnable
  Multi-Kernel Volterra Neural Networks,” arXiv:2604.15141 (2026); the
  official NeurIPS 2026 downloads listing uses the title “kVNN: Learnable
  Volterra Network Kernels.” The complete arXiv HTML was inspected. No code,
  data, figures, or reported results were copied or reproduced.
- Mathematical scope: kVNN's learned-center polynomial-kernel atoms
  directly overlap this component of any candidate using the same local
  operator. Its full convolutional image/video architecture is not
  established as equivalent to a causal KSKBL sequence model.
- Repository tests: not run; no implementation changed.
- Candidate disposition: K0–K13 unchanged; no candidate was opened. Human
  originality review remains pending. Phase 1–2 remain in progress; Phase 3
  remains open and Phases 4–6 remain incomplete.
- Git commit: c83762c (initial source screens and audit updates); this
  follow-up records the artifact commit.

## Research artifact provenance — weighted-automata sequence-kernel screen

- Date: 2026-12-05.
- Artifacts: `research/WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md`, updates
  to `research/PRIOR_ART.md`, `research/FOUNDATIONS.md`,
  `research/DESIGN_SPACE.md`, `research/PITFALLS.md`,
  `research/ORIGINALITY.md`, `research/PHASE_STATUS.md`,
  `research/RESEARCH_LOG.md`, `research/AI_USAGE.md`,
  `research/SIMILARITY_AUDIT.md`, and `docs/WHITEPAPER.md`.
- Type: AI-assisted discovery and scope-limited publisher-abstract review.
  No KSKBL candidate, implementation, test, experiment, or paper result was
  created or reproduced.
- Sources: Slimane Bellaouar, Hadda Cherroun, Attia Nehar, and Djelloul
  Ziadi, “Weighted Automata Sequence Kernel,” ICMLC 2017, pp. 48–55, DOI
  `10.1145/3055635.3056637`; and “Weighted automata sequence kernel:
  Unification and generalization,” *Knowledge-Based Systems* 212 (2021),
  article 106654, DOI `10.1016/j.knosys.2020.106654`. The ACM and Elsevier
  publisher records and abstracts were inspected. The full texts were
  unavailable; a public pre-proof preview contained corrupted placeholder
  text and was not used as full-text evidence. PSD assumptions, full
  equations, state growth, and complexity were not independently checked.
- Mathematical scope: prior art for the reported weighted-automaton
  representation of subsequence features and pairwise string-kernel
  evaluation through automata intersections. The 2021 article formalizes and
  generalizes the 2017 framework. The abstracts do not establish an online
  fixed-width causal predictor or complete-model equivalence to KSKBL.
- Repository tests: not run; no implementation changed.
- Candidate disposition: K0–K13 unchanged; no K14 was opened. Human review
  remains pending. Phase 1 remains in progress; Phase 3 remains open;
  Phases 4–8 remain incomplete or gated.
- Git commits: `6b453b5` (initial screen) and `0f7bd75` (2017 predecessor
  and source-access follow-up).

## Research artifact provenance — discrete history operator screen

- Date: 2026-12-05.
- Artifacts: `research/DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md`,
  updates to `research/PRIOR_ART.md`, `research/SIMILARITY_AUDIT.md`,
  `research/DESIGN_SPACE.md`, `research/FOUNDATIONS.md`,
  `research/ORIGINALITY.md`, `research/PITFALLS.md`,
  `research/PHASE_STATUS.md`, `research/RESEARCH_LOG.md`,
  `research/AI_USAGE.md`, `research/candidates/K0/DERIVATION.md`,
  `tests/test_prior_art_equivalence.py`, and `docs/WHITEPAPER.md`.
- Type: AI-assisted primary-source review, independent closure-condition
  argument, K0 state-rescaling derivation, diagnostic regression test, and
  documentation. No KSKBL candidate was created.
- Source: Bin Zhou, Rong Gao, and Zhao-Yan Li, “Discrete History Operators:
  Exact State-Space Realization for Sequence Memory,” arXiv:2611.07396
  (2026). The primary arXiv full text was inspected. No source code, data,
  figures, or reported results were copied or reproduced.
- Mathematical scope: The source establishes exact realization results for
  prescribed linear history analyses in its stated admissible class. The
  order-one Meixner recurrence is K0's scalar exponential smoother up to
  invertible state/output scaling. The paper defines no Mercer kernel or
  kernel-learning objective; no complete-model equivalence to KSKBL is
  claimed.
- Test: `.venv\Scripts\python.exe -m pytest -q
  tests/test_prior_art_equivalence.py` reported 3 passed in 2.41 seconds
  with Python 3.14.7 and PyTorch 2.15.0+cpu (24 CPU threads). This checks
  diagnostic prior-art identities only. After seeding the witness inputs,
  the rerun reported 3 passed in 2.26 seconds; Pyink left the test unchanged
  and Pylint rated it 10.00/10.
- Full-suite regression: `.venv\Scripts\python.exe -m pytest -q` reported
  68 passed in 2.25 seconds on Python 3.14.7 and PyTorch 2.15.0+cpu. This
  suite covers diagnostics and audit tests, not an accepted KSKBL core.
- Candidate disposition: K0–K13 unchanged; no K14 was opened. Human review
  remains pending. Phases 1–2 remain in progress; Phase 3 remains open;
  Phases 4–6 remain incomplete.
- Git commit: `53bd155` (the source screen, mathematical audit, diagnostic
  regression, and documentation updates).

## Research artifact provenance — kernel state-space model screen

- Date: 2026-12-05.
- Artifacts: `research/KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md`, updates to
  `research/FOUNDATIONS.md`, `research/PRIOR_ART.md`,
  `research/SIMILARITY_AUDIT.md`, `research/DESIGN_SPACE.md`,
  `research/ORIGINALITY.md`, `research/PITFALLS.md`,
  `research/PHASE_STATUS.md`, `research/RESEARCH_LOG.md`,
  `research/AI_USAGE.md`, and `docs/WHITEPAPER.md`.
- Type: AI-assisted primary-source review and independent equation-level
  comparison. No new candidate or originality claim was created.
- Sources: Siyahjani et al., “Online Geometric Human Interaction
  Segmentation and Recognition,” ICME 2014, DOI
  `10.1109/ICME.2014.6890330`; Motiian et al., “Online Human Interaction
  Detection and Recognition With Multiple Cameras,” IEEE TCSVT 2017, DOI
  `10.1109/TCSVT.2016.2606998`; Chan and Vasconcelos, “Probabilistic Kernels
  for the Classification of Auto-Regressive Visual Processes,” CVPR 2005,
  DOI `10.1109/CVPR.2005.279`. Full author-hosted PDFs of the KSS papers were
  inspected. No code, data, figures, or reported results were copied or
  reproduced.
- Mathematical scope: KSS is direct family-level prior art for finite latent
  linear dynamics with an RKHS observation model and a kernel comparing
  modeled sequences. This establishes neither complete-model equivalence to
  an unspecified KSKBL learner nor global originality/non-originality of any
  future candidate.
- Repository tests: not run; no implementation changed.
- Candidate disposition: K0–K13 unchanged; no K14 was opened. Human review
  remains pending. Phases 1–2 remain in progress; Phase 3 remains open;
  Phases 4–6 remain incomplete.
- Git commit: `bd0b819` (the artifact commit for this source screen).

## Research artifact provenance — EWS and Volterra-signature screens

- Date: 2026-12-05.
- Artifacts: `EWS_PRIOR_ART_SCREEN.md` and
  `VOLTERRA_SIGNATURE_PRIOR_ART_SCREEN.md`, with updates to
  `FOUNDATIONS.md`, `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`,
  `DESIGN_SPACE.md`, `PITFALLS.md`, `PHASE_STATUS.md`, `RESEARCH_LOG.md`,
  `AI_USAGE.md`, `candidates/K13/DERIVATION.md`, and `docs/WHITEPAPER.md`.
- Type: AI-assisted primary-source review, independently derived feature
  kernel identity, equation-level comparison, and documentation. No
  candidate or originality claim was created.
- Sources: Alexandre Bloch, Benjamin Walker, Joël Mouterde, Sam Morley,
  Samuel N. Cohen, and Terry Lyons, “Extending SSMs with the Exponentially
  Weighted Signature,” arXiv:2603.19198v3; Paul P. Hager, Fabian N. Harang,
  Luca Pelizzari, and Samy Tindel, “The Volterra Signature,”
  arXiv:2603.04525v2. Complete arXiv HTML versions were inspected. No code,
  data, figures, or reported results were copied or reproduced.
- Mathematical scope: The EWS finite feature map induces a PSD path kernel
  by the feature-map Gram identity. Volterra signature defines an induced
  path kernel separately from its temporal response (K(t,s)). EWS and
  Volterra signature coincide at level one in the stated exponential case
  and differ at higher levels. These are scoped prior-art findings, not
  complete-model equivalence or proof of KSKBL originality.
- Repository tests: not run; no implementation changed.
- Candidate disposition: K0–K13 unchanged; no new candidate was opened.
  Human review remains pending. Phase 1–2 remain in progress; Phase 3 remains
  open and Phases 4–8 remain incomplete or gated.
- Git commit: c83762c (initial source screens and audit updates); this
  follow-up records the artifact commit.


## Research artifact provenance — finite-rank prefix-kernel closure

- Date: 2026-12-05.
- Artifacts: `KERNEL_FEATURE_CLOSURE_CONSTRAINT.md`, with updates to
  `FOUNDATIONS.md`, `DESIGN_SPACE.md`, `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
  `ORIGINALITY.md`, `PITFALLS.md`, `PHASE_STATUS.md`, `RESEARCH_LOG.md`, and
  `AI_USAGE.md`.
- Type: AI-assisted mathematical derivation and adversarial prior-art review.
  No candidate, algorithm implementation, test, experiment, or originality
  claim was created.
- Sources: Arrivault et al., “Sp2Learn: A Toolbox for the Spectral Learning
  of Weighted Automata,” PMLR 57 (proceedings record 2017; PDF copyright
  2016), official publisher PDF inspected; Bellaouar et al. (2017, 2021),
  publisher records and abstracts only; Zhou et al. (2026),
  arXiv:2611.07396.
- Mathematical scope: Proved the exact dependency-preservation criterion for
  finite-rank PSD prefix features under affine symbol-append updates. The
  finite-alphabet lifted system is a weighted-automaton linear representation.
  A rank-two count-kernel counterexample shows exact closure does not imply
  order-sensitive prediction. The DHO relation is recorded only as a
  structural analogy.
- Repository checks: `git diff --cached --check` passed; no tests were run
  because this change is mathematical documentation only.
- Candidate disposition: K0–K13 unchanged; no K14 was opened. Human review
  remains pending. Phases 1–2 remain in progress; Phase 3 remains open;
  Phases 4–6 remain incomplete.
- Git commit: `1fcce91` (artifact commit).


## Research artifact provenance — Kernel Dynamical Modeling screen

- Date: 2026-12-05.
- Artifacts: `KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md`, with updates to
  `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`, `FOUNDATIONS.md`,
  `DESIGN_SPACE.md`, `PITFALLS.md`, `PHASE_STATUS.md`, `RESEARCH_LOG.md`,
  `AI_USAGE.md`, `README.md`, `docs/WHITEPAPER.md`, and the prior
  finite-rank prefix-feature closure note.
- Type: AI-assisted primary-source research and scoped mechanism comparison.
  No candidate, implementation, test, reproduction, or originality claim
  was created.
- Source: Liva Ralaivola and Florence d'Alché-Buc, “Dynamical Modeling with
  Kernels for Nonlinear Time Series Prediction,” NIPS 2003, pp. 129–136.
  The official NeurIPS paper page and complete PDF were inspected, including
  Eqs. (2)–(8) and the experiment sections. No reported result was copied as
  a KSKBL result; no experiment was reproduced.
- Mathematical scope: The paper defines an RKHS observation feature state,
  fits affine feature-space dynamics by maximum likelihood, uses a finite
  training-trajectory subspace, and learns a preimage SVR. This is
  family-level prior art for keyless kernel-driven causal prediction under
  the project's operational definition, not complete-model equivalence to a
  general fixed-width KSKBL architecture.
- Repository checks: `git diff --cached --check` passed. Tests were not run
  because this change is documentation and prior-art analysis only.
- Candidate disposition: K0–K13 unchanged; no K14 was opened. Human review
  remains pending. Phase 1 is in progress; Phase 3 remains open; Phases 4–6
  remain incomplete.
- Git commit: `aa478b3` (artifact commit).


## Research artifact provenance — 2003 Kernel Kalman Filter screen

- Date: 2026-12-05.
- Artifact: `KERNEL_KALMAN_FILTER_2003_SCREEN.md`, with updates to the K11
  derivation, prior-art register, similarity audit, originality register,
  foundations, KDM screen, pitfalls, phase status, research log, AI usage,
  and README.
- Type: AI-assisted primary-source research and scoped equation comparison.
  No candidate, implementation, test, training run, or originality claim was
  created.
- Source: Liva Ralaivola and Florence d'Alché-Buc, “Filtrage de Kalman non
  linéaire à l'aide de noyaux” [“Nonlinear Kalman Filtering using Kernels”],
  GRETSI 2003, pp. 1006–1009. The official archive record and complete
  French paper were inspected. The screen records the Mercer feature-state
  model, Kalman prediction/covariance and innovation equations, finite-span
  kernel calculations, and stated task scope. No reported experiment was
  reproduced.
- Mathematical scope: Direct family-level prior art for kernel-feature
  state filtering and observation-innovation correction. The paper's target
  is latent-state filtering, smoothing, and parameter identification; it is
  not asserted equivalent to a general neural token predictor. Keyless
  classification depends on the concrete use of its finite landmark basis.
- Repository checks: `git diff --cached --check` passed. No tests were run
  because this artifact is research documentation and prior-art analysis.
- Candidate disposition: K0–K13 remain rejected; no K14 was opened. Human
  review remains pending. Phase 1 remains in progress; Phase 3 remains open;
  Phases 4–6 remain incomplete.
- Git commit: `fae3e55` (artifact commit).


## Research artifact provenance — Kernel Analog Forecasting screens

- Date: 2026-12-05.
- Artifacts: `KERNEL_ANALOG_FORECAST_PRIOR_ART_SCREEN.md` and
  `STREAMING_KERNEL_ANALOG_FORECAST_SCREEN.md`, with updates to the prior-art
  register, similarity audit, design space, foundations, phase status,
  pitfalls, research log, AI usage, README, and white paper.
- Type: AI-assisted primary-source research and scoped mathematical
  mechanism comparison. No candidate, implementation, test, reproduction,
  or originality claim was created.
- Sources: Faheem Gilani, Dimitrios Giannakis, and John Harlim,
  “Kernel-based prediction of non-Markovian time series,” *Physica D* 418
  (2021), DOI 10.1016/j.physd.2020.132829, and arXiv:2007.04286; Dimitris
  Giannakis, Amelia Henriksen, Joel A. Tropp, and Rachel Ward, “Learning to
  Forecast Dynamical Systems from Streaming Data,” *SIAM Journal on
  Mathematics of Data Science* 5(1) (2023), DOI 10.1137/21M144983X, and
  arXiv:2109.09703. The full first preprint and the complete author-hosted
  technical draft for the second paper were inspected, with publisher
  metadata checked. Reported experiments were not reproduced.
- Mathematical scope: The 2021 work is prior art for delay-window kernel
  regression of future observables in partially observed non-Markovian
  systems. The 2023 work is prior art for finite-feature streaming kernel
  forecasting without inference-time training-sample lookup when approximation
  dimensions are fixed. Under the project's operational restriction, this
  inference path satisfies the no-token-address-lookup condition in its
  forecasting setting. Neither screen asserts a kernel on arbitrary token
  prefixes or complete-model equivalence to an unspecified KSKBL core.
- Repository checks: `git diff --cached --check` passed. Tests were not run
  because this change contains research documentation only.
- Candidate disposition: K0–K13 remain rejected; no K14 was opened. Human
  review remains pending. Phase 1 remains in progress; Phase 3 remains open;
  Phases 4–6 remain incomplete.
- Git commit: `af204c0` (artifact commit).


## Research artifact provenance — SPARE prior-art screen

- Date: 2026-12-05.
- Artifact: `SPARE_PRIOR_ART_SCREEN.md`, with updates to the prior-art
  register, similarity audit, design space, foundations, phase status,
  pitfalls, research log, AI usage, README, and white paper.
- Type: AI-assisted primary-source research and scoped mathematical
  mechanism comparison. No candidate, implementation, test, reproduction,
  or originality claim was created.
- Source: Ke Wan, Zaiyi Zheng, and Chen Chen, “SPARE: State-Aware Recurrent
  Memory Compression for Efficient Hybrid Language Models,” arXiv:2611.07552
  version 3, dated 2026-11-30. The complete v3 PDF was inspected, including
  the state projection objective, Mamba-2 and Gated DeltaNet recurrences,
  invariant-subspace exactness condition, calibration/rank allocation, and
  reported evaluation setup. No reported result was reproduced.
- Mathematical scope: SPARE is direct prior art for fixed-subspace
  compression of recurrent matrix states and includes a Mamba-2 path without
  token-addressed retrieval. It does not define a positive-definite kernel on
  sequence histories or a kernel-based learning objective. The exactness
  condition is conditional on representable initialization and invariant
  write directions; it is not lossless for arbitrary trajectories.
- Repository checks: `git diff --cached --check` passed. Tests were not run
  because this change contains research documentation only.
- Candidate disposition: K0–K13 remain rejected; no K14 was opened. Human
  review remains pending. Phase 1 remains in progress; Phase 3 remains open;
  Phases 4–6 remain incomplete.
- Git commit: `b0ce185` (artifact commit).

## Research artifact provenance — recurrent state-rank and compression screen

- Date: 2026-12-05.
- Artifact: RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md, with updates to
  the prior-art register, similarity audit, design space, foundations,
  pitfalls, phase status, research log, AI-use record, README, and white paper.
- Type: AI-assisted primary-source literature review and scoped mathematical
  comparison. No algorithm candidate, implementation, test, or experiment
  was created.
- Sources: Nazari and Rusch, “On State Reduction in Linear Attention”
  (ICML 2026); Sun et al., “State Rank Dynamics in Linear Attention LLMs”
  (arXiv:2602.02195); Menezes and Kyrillidis, “GHOST” (ICML 2026); Shang,
  Cao, and Han, “Balanced State Subspaces with Spectral Rank Allocation for
  Mamba-2 State Compression” (arXiv:2610.36617v2); and Jiang et al.,
  “SinkState” (arXiv:2611.14246v1); Ezoe and Sato's S4/DSS balanced
  truncation (IEEE Access 2024, DOI 10.1109/access.2024.3446642); and
  Schwerdtner, Berman, and Peherstorfer's Hankel singular-value
  regularization (NeurIPS 2025, DOI 10.52202/085713-4481); and Gwak, Moon,
  Ko, and Park's LAST (NeurIPS 2024, DOI 10.52202/079017-0339). Primary-source
  full texts or official publication records were inspected. All reported
  experiments remain unverified here.
- Mathematical scope: The works are prior art for recurrent-state rank,
  coordinate pruning, balanced subspace reduction, layer-wise rank allocation,
  adaptive low-rank serving, balanced S4/DSS model reduction, and training-
  time Hankel singular-value regularization, and \(\mathcal{H}_\infty\)-based
  layer-adaptive pruning. None of the inspected mechanisms defines a
  positive-definite kernel on causal sequence histories or a KSKBL learning
  objective. Component overlap does not imply complete-model equivalence.
  Mamba-2 branches are called keyless only under the repository's operational
  no-token-address criterion.
- Repository validation: Documentation diff and link review only; no tests
  were run because no source implementation changed.
- Candidate disposition: K0–K13 remain rejected. No candidate was admitted.
  Phase 1 remains in progress, Phase 3 remains open, Phases 4–6 remain
  incomplete, and human review is pending.
- Artifact commit: `0c2c8db`.

- Supplemental source screened before this artifact commit: Sakamoto and
  Sato, “A Deep State-Space Model Compression Method using Upper Bound on
  Output Error,” arXiv:2510.14542v3 (2026-11-03).
- Scope: finite-horizon layer-coupled output-error bounds and model-order
  allocation for stable LQO cascades with residual connections and LayerNorm.
  The displayed recurrence unrolling received a coefficient-consistency
  check; the proof was not fully audited, reported experiments were not
  reproduced, and the bound is not a minimax prediction-risk guarantee.
- Additional screened paper: Sakamoto and Sato, “Compression Method for Deep
  Diagonal State Space Model Based on H2 Optimal Reduction,” IEEE Control
  Systems Letters 9 (2025), DOI 10.1109/LCSYS.2025.3591023,
  [accepted arXiv manuscript](https://arxiv.org/abs/2507.10078v2). Its
  finite-time H2 model-order reduction and reported compression results are
  prior art; results were not reproduced.
- Closely related output-error record: Sakamoto and Sato, “A Deep State-Space
  Model Compression Method with Guaranteed Upper Bounds on Output Error,”
  Japan Joint Automatic Control Conference (2025), DOI 10.11511/jacc.68.0_347.
  The conference source and arXiv:2510.14542 have closely matching titles and
  abstract-level contributions. Exact equation-level version equivalence was
  not established in this review.

## Research artifact provenance — bounded-memory online kernel classifiers

- Date: 2026-12-05.
- Artifact: `research/BOUNDED_MEMORY_ONLINE_KERNEL_SCREEN.md`, P106, and
  cross-references in prior-art, design-space, phase-status, research-log,
  README, and AI-use records.
- Type: AI-assisted primary-source review and scoped mechanism comparison;
  not a candidate or originality certification.
- Sources: Orabona, Keshet, and Caputo, “The Projectron: a Bounded
  Kernel-Based Perceptron,” ICML 2008, DOI 10.1145/1390156.1390247, and
  “Bounded Kernel-Based Online Learning,” JMLR 10 (2009); Liao et al.,
  “Ahpatron: A New Budgeted Online Kernel Learning Machine with Tighter
  Mistake Bound,” AAAI 2024, DOI 10.1609/AAAI.V38I12.29284. The full primary
  papers were inspected.
- Mathematical scope: These methods bound support representations of online
  RKHS classifier hypotheses. Substituting sequence prefixes for examples
  retains similarity retrieval against stored support histories and does
  not define a fixed-size keyless recurrent sequence state. This is adjacent
  prior art, not full-model equivalence to an unspecified KSKBL learner.
- New or copied code, datasets, figures, and reproduced experiments: none.
- Repository tests: not run; no implementation changed. Markdown references
  and repository diff formatting were checked.
- Candidate dispositions: K0–K14 remain rejected; no K15 was opened. Phase 1
  remains in progress, Phase 3 remains open, Phases 4–6 remain incomplete,
  and human review remains pending.

## Research artifact provenance — K15 and finite-bit diagnostic

- Date: 2026-12-05. K15 is a phase-prediction screening hypothesis rejected
  before implementation; its full derivation, counterexample, prior-art scope,
  and human-review status are in `candidates/K15/DERIVATION.md`.
- Sources: Pfaff, Kurz, and Hanebeck, Fusion 2015 primary paper; Bhatt,
  Nazer, Ordentlich, and Polyanskiy, 2021 author manuscript, Section V.
- The independent diagnostic `research/diagnostics/finite_bit_copy_witness.py`
  checks the separate copy task, not K15 or an accepted core. The diagnostic
  `research/diagnostics/circular_moment_witness.py` checks K15's prior-class
  counterexample and the restricted uniform-prior count filter by periodic
  quadrature. It does not prove a reachable-history collision for a fixed
  process. The scripts' commands and
  finite results are in `FINITE_BIT_COPY_RISK.md`, `candidates/K15/DERIVATION.md`,
  and `PHASE_STATUS.md`. No model was trained and no external code, data, or
  experimental result was copied.
- The suite `.venv\Scripts\python.exe -m pytest -q` reported 68 passed in
  3.38 seconds after the restricted-process diagnostic extension. It does
  not exercise K15, either standalone witness, or an accepted core. Both
  witness scripts were run separately; Pyink reported both unchanged,
  Pylint rated both 10/10, and Mypy reported no issues.
- K0–K15 are rejected as cores. Phase 3 remains open and Phases 4–6 remain
  incomplete. See Git history for the archival commit; human review remains
  pending.

## Research artifact provenance — KRA prior-art screen

- Date: 2026-12-05.
- Artifacts: `KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`, updated KRA entries
  in `PRIOR_ART.md`, `FOUNDATIONS.md`, and `DESIGN_SPACE.md`, and P115–P116
  in `PITFALLS.md`; related records are in the research log, similarity
  audit, originality register, phase status, and AI-use disclosure.
- Type: AI-assisted primary-source equation and prior-art audit; not a KSKBL
  candidate, implementation, or originality certification.
- Sources: Haowei Chen, Yichen Wang, and Congfu Xu, “Kernel Ridge Attention:
  Nonlinear Memory with Selective Forgetting,” arXiv:2611.23896v1, posted
  2026-11-18; Simo Särkkä and Ángel F. García-Fernández, “Temporal
  Parallelization of Bayesian Smoothers,” 2019 preprint and 2021 *IEEE
  Transactions on Automatic Control* publication, DOI
  10.1109/TAC.2020.2976316. The full KRA arXiv HTML equations in Sections
  2–5 and Appendices A–E were inspected. The Särkkä–García-Fernández
  primary text and official publication metadata were checked for the
  associative filtering and scan claim.
- Independent derivation: conditional Gaussian calculations with an OU
  latent state and unit observation noise recover the stated dual
  query-to-history KRR read. The complete calculation is recorded in the
  screen; it verifies a prior-art identity, not an original KSKBL result.
- Scope: KRA is direct prior art for kernel-feature recursive ridge memory,
  covariance-guided writes, content-dependent OU forgetting, a product
  content-time kernel, and recurrent/dual regression equivalence. Its primal
  state has no explicit token-key table, but its exact dual function is
  query-to-key regression, which fails the repository's full function-level
  Keyless rule. KRA cites the established associative filtering framework
  for Riccati-map composition; no complete equivalence to the smoother is
  claimed.
- New or copied code, datasets, figures, and reproduced experiments: none.
- Source-reported experiments: not reproduced; one model seed is disclosed
  in the paper and the published measurements are not KSKBL evidence.
- Repository tests: not run because no implementation changed. Markdown
  references and `git diff --check` were reviewed.
- Git: the artifact set was first archived in commit `844725b`
  (`docs(research): screen kernel ridge attention`). This provenance update
  records that identifier; it does not backdate the research or imply that
  KRA was a KSKBL candidate.
- Candidate dispositions: K0–K14 remain rejected; no K15 was opened. Phase 1
  remains in progress, Phase 2 has no admitted candidate, Phase 3 remains
  open, Phases 4–6 remain incomplete, and human review remains pending.

## Research artifact provenance — finite-bit copy and KRA correction

- Date: 2026-12-05.
- Artifacts: `FINITE_BIT_COPY_RISK.md`, the fixed-design and initial-state
  correction in `KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`, P117, and
  corresponding research log and phase-status notes.
- Method: AI-assisted entropy argument and adversarial review. The uniform
  copy baseline is a standard finite-state counting consequence, not a novel
  KSKBL algorithm or a claim of a new information-theoretic theorem.
- Sources: Feng and Meng, arXiv:2611.13760v1; proceedings abstracts for
  Braverman et al. (ICML 2020) and Han et al. (COLT 2024); KRA primary
  arXiv full text. Source-specific review limits are in the artifact.
- No code, test, dataset, result, or figure was added or reproduced. Human
  review remains pending. See Git history for the archival commit.

## Research artifact provenance — finite-horizon predictive-law dimension bound

- Date: 2026-12-05.
- Artifact: the follow-up section in `research/candidates/K14/DERIVATION.md`.
- Type: AI-assisted mathematical derivation and prior-art scoping; not a
  numbered candidate, algorithm, or originality claim.
- Starting point: determine whether K14's raw finite-horizon cylinder
  coordinate count is minimal for a universal exact predictive-law state.
- Result: for the full simplex of laws on q-symbol words of length m, every
  continuous injective encoder into real state dimension H must satisfy
  H >= q^m - 1. The proof restricts to the simplex interior and applies
  Brouwer's invariance-of-domain theorem.
- Additional bound: the weighted cylinder-feature tail gives
  0 <= K_(gamma,m) - K_gamma <= gamma * 2^(1-m), uniformly over pairs of
  future laws. This controls kernel values only, not prediction risk or
  recursive-update error.
- Scope: the result does not cover restricted reachable-law families,
  approximate prediction, bit precision, or recursive closure. It is close
  methodologically to the project's existing fixed-state characteristicness
  argument and Alvarez (2026, Lemma 11), not new topology.
- Validation: proof assumptions and the embedding-dimension implication were
  checked against the displayed definitions. No code, test, or experiment
  was warranted or run. Human review remains pending.
- Sources: the original Brouwer scan and Alvarez primary full text are
  listed in `research/FIXED_STATE_CHARACTERISTICNESS.md` and the K14 source
  list; this is a scoped application, not independent validation of a new
  theorem.

## Research artifact provenance — HiPPO Functional Memory screen

- Date: 2026-12-05.
- Artifact: `research/HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`, P108–P112,
  and cross-references in the prior-art, similarity-audit, design-space,
  phase-status, originality, AI-use, research-log, and whitepaper records.
- Type: AI-assisted primary-source mechanism and equation audit; not a
  candidate, implementation, or originality certification.
- Source: Zhaodong Guo and Haoyun Feng, “HiPPO Functional Memory:
  Coordinate-Queryable Attention for Irregular Time Series,”
  arXiv:2611.28465. The official arXiv HTML was inspected for the
  kernel-smoothed HiPPO-Legendre feature maps, regularized Gram solve,
  coordinate read, finite-rank RKHS interpretation, and query-key encoder.
- Related primary source: Wenlong Chen et al., “Recurrent Memory for Online
  Interdomain Gaussian Processes,” NeurIPS 2025. The official arXiv full text
  was inspected for the HiPPO-induced cross-covariance ODE, discrete
  recurrence, inducing-covariance evolution, RFF approximation, online ELBO,
  and Appendix E posterior-transport pseudocode. The official arXiv source
  archive was also inspected. The printed
  cross-covariance equation's row/column convention is ambiguous; the audit
  records a dimensionally consistent column-vector reading. A separate
  Gaussian-conditioning derivation found apparent missing inverse factors
  in the Appendix E transport formulas; the released implementation was not
  inspected.
- Mathematical scope: HiPPO Functional Memory is direct prior art for a
  kernel-dependent, coordinate-readable functional-history operator that
  is Keyless in isolation; its complete encoder also uses query-key
  self-attention. OHSVGP provides related recurrent kernel-functional
  updates and, in its time-series setting, meets the broad operational
  Keyless, Sequence, Kernel-Based, and Learning criteria by equation-level
  inference. Its GP model class differs from the target neural architecture,
  but this does not erase broad category overlap; its kernel is over process
  inputs, not complete histories. The source reports its
  direct covariance ODE as empirically less stable than RFF; this was not
  reproduced. The cross-covariance equation's row/column notation is
  ambiguous, and the audit records a dimensionally consistent column
  interpretation. The pseudocode discrepancy is not treated as proof that
  the full method is invalid. No exact append recurrence for HiPPO-FM's
  changing support-normalized coordinates was found in its inspected method.
  This is a scoped observation, not an impossibility theorem.
- New or copied code, data, figures, or reproduced experiments: none.
- Repository tests: not run; no algorithm implementation changed. Markdown
  links and repository diff formatting were checked.
- Candidate dispositions: K0–K14 remain rejected; no K15 was opened. Phase
  1 remains in progress, Phase 3 remains open, Phases 4–6 remain incomplete,
  and human review remains pending.

## Research artifact provenance — TKRNN temporal-filter screen

- Date: 2026-12-05.
- Artifacts: `research/TKRNN_PRIOR_ART_SCREEN.md`, P107, clarifications in
  `research/candidates/K0/DERIVATION.md` and `SIMILARITY_AUDIT.md`, and
  cross-references in the prior-art, design-space, README, phase-status,
  research-log, AI-use, and temporal-filter screen records.
- Type: AI-assisted primary-source equation audit and terminology boundary;
  not a candidate or originality certification.
- Source: Ilya Sutskever and Geoffrey Hinton, “Temporal-Kernel Recurrent
  Neural Networks,” *Neural Networks* 23(2), 239–243 (2010), DOI
  10.1016/j.neunet.2009.10.009. The full author-hosted manuscript was
  inspected.
- Mathematical scope: The paper's causal exponential lag profile reduces to
  a fixed-width leaky-trace recurrence. Written as a two-time causal function,
  the profile is asymmetric and is not itself a real Mercer kernel on
  histories. This is component-level recurrence overlap, not complete-model
  equivalence to K0 or an unspecified KSKBL learner.
- New or copied code, datasets, figures, and reproduced experiments: none.
- Repository tests: not run; no implementation changed. Markdown links and
  repository diff formatting were checked.
- Candidate dispositions: K0–K14 remain rejected; no K15 was opened. Phase 1
  remains in progress, Phase 3 remains open, Phases 4–6 remain incomplete,
  and human review remains pending.

## Research artifact provenance — finite-feature Bayesian closure

- Date: 2026-12-05.
- Artifacts: `FINITE_FEATURE_BAYES_CLOSURE.md`, P120, and cross-references in
  `DESIGN_SPACE.md`, `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
  `ORIGINALITY.md`, `PHASE_STATUS.md`, `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Type: AI-assisted Phase 2 mathematical design constraint; not a candidate,
  new-theorem claim, implementation, or originality certification.
- Derivation: Started from the unnormalized Bayesian correction
  \(q\mapsto Lq\). Exact linear moment closure for all priors forces the
  feature span to be invariant under the multiplication operator. The
  constant feature then forces every power of \(L\) into the span; infinite
  image and polynomial independence give the contradiction.
- Sources: Hazewinkel, Marcus, and Sussmann (1983), author-hosted full text and
  institutional record; Brigo, arXiv:0901.1952, for selected exact
  finite-dimensional filter families. Neither source is treated as proving
  the proposition verbatim or as equivalent to a KSKBL sequence model.
- New or copied code, data, figures, or reproduced experiments: none.
- Tests: not run; no executable behavior changed. Repository diff formatting
  was checked. Human review remains pending; no candidate was opened.


### Scope and source follow-up

The finite-feature closure result was extended to normalized moment states:
for the same all-priors setting, no deterministic update function can map a
finite vector of continuous feature expectations to its exact Bayesian
posterior feature expectations. The proof uses bounded same-state
probability perturbations to recover likelihood-multiplication invariance.
This remains a scoped elementary argument, not a novelty claim. Ferrante and
Runggaldier (1990) was added as close prior art for general necessary
conditions on discrete-time finite-dimensional filters; only the publisher
abstract was available, so equation-level overlap remains unresolved.


### Additional finite-filter prior-art check

Taylor & Francis publisher metadata and its indexed abstract were reviewed for Günther Sawitzki (1981), "Finite dimensional filter systems in discrete time," *Stochastics* 5(1–2), 107–114, DOI 10.1080/17442508108833176.
The abstract states an exponential-family characterization of finite-dimensional filter systems under regularity conditions. The article full text was unavailable, so its exact relation to the finite-feature closure propositions remains unresolved. This is close prior-art context, not evidence of novelty or equation-level equivalence. No code, data, tests, or experiments were added.

### Restricted-family finite-filter source check

Reviewed Wolfgang J. Runggaldier and Fabio Spizzichino (2001), “Sufficient conditions for finite dimensionality of filters in discrete time: a Laplace transform-based approach,” *Bernoulli* 7(2), 211–221, DOI 10.2307/3318736. The Project Euclid article record and the University of Rome institutional catalog were checked; the full text used for equation-level reading was a non-publisher mirror.
The paper defines a finite-dimensional filter by closure of a selected finite-parameter family of filter densities under the dynamic Bayes update, then gives sufficient constructions for selected models and exponential-family observations. This is direct background for restricted-family closure, but does not match the all-priors finite-moment quantifiers in `FINITE_FEATURE_BAYES_CLOSURE.md`. No code, data, tests, or experiments were added.

Reviewed O. Barndorff-Nielsen and K. Pedersen (1968), “Sufficient Data Reduction and Exponential Families,” *Mathematica Scandinavica* 22, 197–202, DOI 10.7146/math.scand.a-10883. The official journal record and scanned publisher PDF were checked. The theorem statements were read from an OCR-indexed reproduction because the publisher PDF had no extractable text in the available path. The paper concerns low-dimensional continuous sufficient statistics for fixed-size IID samples under positivity, continuity, and differentiability assumptions; it is adjacent to, not equivalent with, the all-priors finite-moment update constraint. This source-access limitation and comparison are recorded in `PRIOR_ART.md`. No code, data, tests, or experiments were added.


### Proof-scope correction — infinite likelihood image

A follow-up proof audit removed compact connectedness as a necessary hypothesis. For the normalized and unnormalized moment arguments on a nonempty compact metrizable domain, the polynomial-independence step needs only that the continuous positive likelihood have infinite image. Connectedness with a nonconstant likelihood is a sufficient, not necessary, condition. Compact metrizability also guarantees a full-support Borel probability for the normalized-moment perturbation proof. This correction narrows assumptions and does not claim a new theorem or algorithm. No code, tests, or experiments were added.

### Finite-image Bayesian boundary control

For a continuous likelihood with finite positive image values ℓ₁,…,ℓₘ, the preimages of the values form clopen level sets Eᵣ. The normalized prior masses p(Eᵣ) update exactly to ℓᵣ p(Eᵣ) / Σᵤ ℓᵤ p(Eᵤ). This is an elementary finite-state control clarifying why the preceding no-closure result assumes an infinite likelihood image. It is not a candidate, learning mechanism, or novelty claim. No code, tests, or experiments were added.

Derived the finite-observation-family corollary in `FINITE_FEATURE_BAYES_CLOSURE.md` from the existing multiplication-invariance argument. It characterizes the common invariant feature space generated by a finite set of likelihood functions and its finite-profile partition boundary. This is elementary mathematical analysis, not a candidate or originality claim. Prior-art context is Ferrante and Runggaldier (1990); only the publisher abstract was available for their general finite-dimensional-filter result, so exact theorem overlap remains unresolved. No third-party code, dataset, tests, or experiments were used.

## 2026-12-05 — orthogonal-polynomial and moment-filter screen

AI-assisted source discovery and equation-level review covered Zhao and
Sarmavuori (2023) and Bordenkircher and Niu (2026) using arXiv HTML, plus
Nagel and Sudret (2015/2016) using the arXiv abstract and official publisher
record. Rosić et al. (2012) were checked through the author-affiliated
University of Twente institutional record and indexed publisher material;
the publisher page was inaccessible, so full-text equation review is not
claimed. The screen records component-level overlap only. No candidate,
source code, data, tests, or experiments were created, and no third-party
implementation was copied. See `MOMENT_FILTER_PRIOR_ART_SCREEN.md`.

## 2026-12-05 — canonical recurrent realization screen

Reviewed Grigoryeva and Ortega (2021), “Dimension reduction in recurrent
networks by canonicalization,” using arXiv:2007.12141v2 HTML for the
input-forgetting and continuation-equivalence definitions, canonicalization
theorem statements, linear fading-memory realization, and state-induced RKHS
readout equations. Journal metadata was checked against the publisher record
for *Journal of Geometric Mechanics* 13(4), 647–677, DOI
10.3934/jgm.2021028. The review was targeted, not an independent proof audit.
No candidate, code, data, test, or experiment was created. See
`CANONICAL_RECURRENT_REALIZATION_SCREEN.md`.

## 2026-12-05 — stable kernel sequence prediction screen

AI-assisted web research inspected the primary arXiv HTML for Scandella,
Bin, and Parisini, including its finite-lag predictor, kernel viability
restriction, RKHS-norm constraint, and stability results. IEEE publication
metadata and DOI 10.1109/TAC.2026.3713076 were cross-checked against
institutional records; the final publisher version was not separately
equation-audited. The full arXiv HTML for van Waarde and Sepulchre was
inspected for operator-valued RKHS learning, nonexpansiveness, causality, and
incremental dissipativity; publication metadata was checked against an
institutional record. An elementary uniform-contraction recall bound was
derived directly from the stated Lipschitz assumptions and marked as a
design constraint, not a new theorem. No candidate, source code, data, test,
or experiment was created, and no third-party implementation was copied.
See STABLE_KERNEL_SEQUENCE_SCREEN.md.

## 2026-12-05 — kernel history and fading-memory follow-up

AI-assisted research inspected Huo, Chaffey, and Sepulchre's arXiv v4 full
text for the fading-memory normed history domain, positive-definite kernel,
regularized memory-functional readout, representer expansion, and incremental
small-gain condition. The IEEE TAC DOI and issue metadata were cross-checked
against institutional and bibliographic records; the arXiv manuscript was
used for equation review. Boyd and Chua's primary 1985 paper was inspected
for fading-memory definitions and finite-window nonlinear moving-average
approximation. Bainier et al.'s primary arXiv v2 full text was inspected for
the state-space fading-memory definition and the scoped delta-ISS implication.
These sources were recorded as prior art, not as proof of KSKBL equivalence
or originality. The contraction estimate remains an elementary corollary,
not a new result. No candidate, code, data, tests, or experiments were
created. See STABLE_KERNEL_SEQUENCE_SCREEN.md.

## 2026-12-05 — recursive temporal kernel screen

AI-assisted research inspected Ce Wang's primary arXiv HTML
(arXiv:2610.34430v1) for the reservoir update, paired-history kernel
definition, positive-definiteness argument, scalar recurrence, asymptotic
assumptions, and stated finite-dimension error. The paper's benchmark results
were not reproduced. The mechanism was recorded as prior art for recursive
sequence-kernel computation, not as equivalent to a complete KSKBL core.
No candidate, implementation, test, or dataset was created or copied. See
STABLE_KERNEL_SEQUENCE_SCREEN.md.

## 2026-12-05 — kernel gamma filters and recursive RKHS filtering

AI-assisted research inspected the primary 2009 gamma-filter paper hosted by
Universidad Carlos III de Madrid, including the `P`-tap recurrence, SVM
support-vector readout, and sum, tensor-product, and cross-information
composite kernels. It also inspected the author-posted 2011 RKHS gamma-filter
full-text OCR and the primary EURASIP/arXiv 2017 recursive multikernel paper.
The latter corrects a missing summation in Tuia et al.'s 2014 journal
recursive Gram formula. Its reference [13] maps to that 2014 article, not
to the 2011 conference precursor. A prior internal draft made that
misattribution and it was corrected after checking the bibliography. The
state recurrence was independently unrolled and the corrected double-sum
partition derived under zero prehistory. The compact common-upper-limit sum
in 2011 Eq. (9) was reconciled with the 2017 split limits by Gram symmetry,
index ordering, and zero prehistory. The 2014 journal
follow-up was checked only through institutional records and abstracts; its
full equations remain unreviewed. A follow-up search checked the UPM
publication record and REDI repository record, which marks access as
restricted. Direct IEEE Xplore access returned a JavaScript verification
page, so no full text was retrieved. Bibliographic page numbers for the 2017
conference paper conflict across sources and are omitted. Reported
experiments were not reproduced. Mouattamid and Schaback's primary text was
checked to distinguish interpolation-subspace kernel recursion from temporal
sequence recursion. No candidate, implementation, data, test, or experiment
was created. See `KERNEL_GAMMA_FILTER_SCREEN.md`.

## Finite-rank prefix-state realization: 2026-12-05

AI-assisted review inspected the Carlyle–Paz publisher record and abstract,
Fliess's Numdam archive record, and the full text of Lacroce et al. (2024)
for the finite-Hankel-rank characterization of weighted-automaton
realizability and its minimum-state consequence. The affine-state
homogenization and Hankel factorization bound were derived independently in
this repository. No third-party code, data, or figures were used. No
implementation, test, or experiment was created or claimed. The 2024 paper
states the theorem and cites Carlyle and Paz (1971) and Fliess (1974); the
older full texts were not both independently reviewed at equation level.
See FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md.

## Arbitrary-token Hankel extension and LPV prior art: 2026-12-05

AI-assisted review inspected Mihály Petreczky, Roland Tóth, and Guillaume
Mercère's arXiv:1601.02777 full text and the author manuscript of the 2017
IEEE Transactions on Automatic Control article for its affine static
scheduling model, impulse-response condition, Hankel-rank realization
theorem, and minimality claim. A direct residual-function-space proof for
arbitrary token sets was independently derived and recorded; it is an
elementary algebraic extension, not a novelty claim. Bibliographic metadata
was cross-checked against the Eindhoven University of Technology record.
No third-party code, data, or figures were used. No implementation, test, or
experiment was added for this derivation. See
FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md.

## Kernelized LPV/bilinear subspace identification: 2026-12-05

AI-assisted review inspected the Elsevier publisher record and abstract for
Verdult and Verhaegen (2005), then checked the hosted article text for
equations 1–8, the Gram-matrix formula, the least-squares and regularization
steps, state-sequence reconstruction, and the conclusion. Publisher full-text
access was restricted; the hosted copy supplied equation-level access.
Reported simulations were not reproduced. No third-party code, data, or
figures were used, and no implementation or test was added. The source is
recorded as adjacent prior art, not complete-model equivalence or novelty
evidence. See KERNEL_LPV_SUBSPACE_PRIOR_ART_SCREEN.md.

### Kernel recurrent system and KRTRL screen: 2026-12-05

Reviewed Pingping Zhu's University of Florida dissertation, *Kalman Filtering in
Reproducing Kernel Hilbert Spaces* (2013), Appendix E, from the
institution-hosted full text. The equation-level screen covers the product-RKHS
transition, representer expansion over prior state-input supports, KRTRL
sensitivity recursion, coefficient growth, and the reported per-iteration
complexity. The product-kernel query identity was derived from the
tensor-product feature map. No third-party code, data, or figures were used. The
reported experiments and stability discussion were not reproduced. This is
mechanism-family prior art, not complete-model equivalence or originality
certification. See research/KERNEL_RTRL_PRIOR_ART_SCREEN.md.

### KeRNL temporal eligibility screen: 2026-12-05

Inspected Roth, Kanitscheider, and Fiete's ICLR 2019 primary manuscript and
Marschall, Cho, and Savin's JMLR 2020 analysis. The review covered KeRNL's
exponential eligibility trace, sensitivity-factor approximation to the recurrent
influence tensor, perturbation-based learning of time scales, and fixed-width
online memory. It also checked whether the displayed temporal filter satisfies
the project's pairwise positive-definite kernel requirement and whether it
affects inference. No code, data, or figures were used; reported experiments
were not reproduced. This is adjacent prior art for a training rule, not a KSKBL
forward-core equivalence or originality certification. See
KERNL_PRIOR_ART_SCREEN.md.

## Lattice orthogonal state recurrence screen: 2026-12-05

AI-assisted web research reopened the arXiv v2 full text of Mahdi Karami,
Razvan Pascanu, and Vahab Mirrokni's *Lattice: Learning to Efficiently
Compress the Memory* (arXiv:2504.05646). I inspected the normalized decoder,
online reconstruction-gradient update, per-column orthogonal projector,
normalization, query read, and the appendix's Delta-rule relation. I derived
the cross-slot inner-product expression to delimit what the projector proves,
and compared the main-text and appendix gradients: the former omits the factor
2 for a squared loss, which is absorbed by the scalar step size; the appendix
includes it. No third-party code, dataset, figure, or experimental result was
reproduced. This is a targeted prior-art screen, not complete-model
equivalence or an originality certification. No KSKBL candidate,
implementation, test, benchmark, or experiment was created. See
`ORTHOGONAL_STATE_RECURRENCE_PRIOR_ART_SCREEN.md` and P142.

## Dynamical Kernel Attention screen: 2026-12-05

AI-assisted web research located and reviewed the official arXiv v2 HTML
full text of Peter Racioppo's *Dynamical Kernel Attention: Estimating the
Present from a Record of the Past* (arXiv:2610.24026v2). I inspected its SDE
and stationary-prior derivation, robust attention logits, query/key/value
path, null-slot update, cache-eviction proposition, complexity description,
and experimental setup. The screen distinguishes a bounded cache-eviction
error from a Keyless recurrent state and notes that the inference score is
not established as a symmetric PSD history kernel. I did not reproduce the
paper's experiments or use its code, data, or figures. No KSKBL candidate,
implementation, test, benchmark, or experiment was created. This is a scoped
prior-art review, not an originality certification. See
`DYNAMICAL_KERNEL_ATTENTION_PRIOR_ART_SCREEN.md` and P143.

## Algebraically Periodic RNN screen: 2026-12-05

AI-assisted browsing located and reviewed the publisher full text of Kostadin
Yotov's “Algebraically Periodic RNN Cells with Algebraic-Metric
Stabilization—Trainable Exact Finite-Order Kernels via Orthogonal
Conjugation,” *Mathematics* 14(23), 4494 (2026). I inspected its finite-order
matrix condition, AP-D similarity family, AP-Q orthogonal conjugacy, Givens
parameterization, and standard recurrent-cell equations. The screen
distinguishes the source's recurrent-matrix use of “kernel” from a PSD Mercer
sequence kernel and limits the overlap to fixed-state recurrent-operator
constraints. I did not use its code, data, or figures or reproduce its
experiments. No KSKBL candidate or implementation was created. See
`ALGEBRAICALLY_PERIODIC_RNN_PRIOR_ART_SCREEN.md` and P144.

## Constant-memory linear attention screen: 2026-12-05

AI-assisted web research located the publisher page and full text for Liu,
Du, and Eriksson's 2026 article, “Achieving Constant Memory Complexity in
Long Context Transformers Through Linear Attention.” I inspected its
feature-state recurrence, query-state read, feature-map definition, and
normalization claim. I derived the query-key expansion and a two-coordinate
centered-LayerNorm counterexample to the stated positivity implication. I did
not use its code, data, or figures or reproduce its reported experiments. A
local NumPy sanity check evaluated only the counterexample's scores and Gram
eigenvalues. No KSKBL candidate or implementation was created. See
`CONSTANT_MEMORY_LINEAR_ATTENTION_SCREEN.md` and P145.

## Hit-and-run random-feature dynamical-map screen: 2026-12-05

AI-assisted web research located the PubMed Central full text for Mandal and
Gottwald's 2025 *Nature Communications* article. I inspected its one-step
state map, ridge objective, data-informed feature selection, tendency skip,
depth, and localization. I inferred the PSD state-domain feature kernel and
distinguished autonomous iteration from an arbitrary-history memory update.
I did not use the source's code or data or reproduce its reported results.
No KSKBL candidate or implementation was created. See
`HIT_AND_RUN_RANDOM_FEATURE_MAP_PRIOR_ART_SCREEN.md` and P146.

## RNN NTK ergodic-data prior-art screen — 2026-12-05

AI-assisted web research located and reviewed the official arXiv abstract
and HTML v4 for Lam, Sirignano, and Spiliopoulos (arXiv:2308.14555). I
inspected the recurrent state equation, online training setup, Theorem 3.3,
and limiting NTK equation (3.12), then compared the mathematical domain and
role of that training kernel with the project's inference-time sequence
operator definition. The screen classifies the relation as partial
component overlap, not candidate-level equivalence. I did not reproduce the
proof or reported results and did not use code, data, or figures. No KSKBL
candidate or implementation was created. See
`RNN_NTK_ERGODIC_DATA_PRIOR_ART_SCREEN.md` and P147.

## Tensor-power recurrent-model prior-art screen — 2026-12-05

Reviewed the official AISTATS 2021 proceedings page and main PDF for Qiu et
al. I compared the degree-\(p\) transition \(G\cdot(x_t,h_{t-1})^{\otimes p}\)
with the K3 and K13 state updates and derived their restricted degree-two
polynomial embeddings under constant-coordinate augmentation. I recorded
only recurrence-component overlap; the paper does not define their
positive-definite sequence kernels or learning objectives. The source's
reported experiments were not reproduced, and no source code or data were
used. No candidate, implementation, or test was created. See
`TENSOR_POWER_RNN_PRIOR_ART_SCREEN.md` and P148.

## Research artifact provenance — withdrawn long-context capacity audit

- Artifact: `research/LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md`, P149,
  and cross-references in the research indexes.
- Source: Yan Zhou, arXiv:2605.05066v1 (2026-05-06). The official record marks
  v2 as withdrawn and states the proof errors summarized in the audit.
- Work performed: inspected the official arXiv v1 paper and withdrawal notice;
  checked the recall definitions and information-theoretic proof; independently
  wrote a conditional-Fano derivation conditioning on all value-independent
  task randomness.
- No source code, data, figures, reported experiments, or architecture
  implementations were copied or reproduced. No KSKBL candidate or originality
  certification was produced. Human review remains pending.

## Research artifact provenance — K9 power-law forecast-risk prior-art recheck

- Artifact: K9 derivation and cross-references in `ORIGINALITY.md`,
  `SIMILARITY_AUDIT.md`, `DESIGN_SPACE.md`, `PRIOR_ART.md`, `PHASE_STATUS.md`,
  and P150.
- Source: Yuheng Song (2026), arXiv:2610.08816v2, revised 2026-11-25;
  official record: <https://arxiv.org/abs/2610.08816v2>.
- Work performed: inspected the official abstract, Theorem 1, the definition
  of the finite-context linear-state class, and Appendix B.9. Independently
  aligned K9's zero-based lag `w_l = (1 + l)^(-alpha)` to the paper's
  one-based forecast coefficient `a_j = w_(j - 1) = j^(-alpha)` and recorded
  the theorem's target, process, loss, state-class, and exponent limits.
- The paper's proof, constants, code, data, figures, and reported experiments
  were not reproduced or used. No source implementation or data was copied.
  No K9 candidate was admitted, and no originality certification was made.

## Research artifact provenance — VORT prior-art and equation audit

- Artifact: `research/VORT_PRIOR_ART_AUDIT.md`, P151, and K9 cross-references
  in `candidates/K9/DERIVATION.md`, `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
  `DESIGN_SPACE.md`, and `PHASE_STATUS.md`.
- Source: Nabil Mlaiki, arXiv:2605.08966v1, submitted 2026-05-09;
  official record: <https://arxiv.org/abs/2605.08966v1>.
- Work performed: inspected the official abstract and full HTML. Compared
  the GL coefficient sequence, exponential-mode update, order routing, and
  query-key retrieval to K9. Independently re-derived the beta/Laplace
  identity and checked the stated lower-tail cutoff, transformed quadrature
  coefficient, and Proposition 4.2 normalization.
- The audit identifies equation-level discrepancies in the displayed v1
  text; it does not claim that corrected SOE approximation is impossible.
  No code, data, figures, or experiments were reproduced or used. No KSKBL
  candidate was opened, and no originality certification was made.

## Research artifact provenance — FRACTAL prior-art and equation audit

- Artifacts: `research/FRACTAL_PRIOR_ART_AUDIT.md`,
  `research/diagnostics/verify_fractal_v1_equations.py`, P152, and cross-references
  in the K9 derivation, design-space, prior-art, originality, similarity,
  phase-status, research-log, and AI-use records.
- Source: Li, Lin, Yang, and Li, arXiv:2605.08833v1, submitted 2026-05-09;
  official record: <https://arxiv.org/abs/2605.08833v1>; ICML 2026 PMLR 306
  record: <https://proceedings.mlr.press/v306/li26cx.html>.
- Work performed: inspected official arXiv v1 HTML for the measure, Jacobi
  basis, LTV update, LTI relaxation, diagonal mode form, and matrix derivation.
  Compared its unaugmented scalar LTI filter to K9's general fixed-readout
  mode family and distinguished that intersection from full-model equivalence
  and from KSKBL's Mercer sequence-kernel requirement. Derived an endpoint
  divergence in the stated Galerkin integral and documented the operator
  mismatch, degree-preservation proof gap, and inconsistent ZOH input
  coefficient sign between the main text and Appendix H Eq. (59).
- Diagnostic: the new standard-library script evaluates the exact truncated
  singular integral at three cutoffs and compares the main-text scalar ZOH
  coefficient with direct integration. The executed values are recorded in
  the audit; it does not test the authors' implementation.
- Scope: findings apply to the inspected arXiv v1 equations. The intended
  regularized operator, proofs, authors' code, data, figures, and reported
  experiments were not reproduced or used. No third-party code was copied.
  No KSKBL candidate was opened or admitted, and no originality certification
  was made.

## Research artifact provenance — K16 Gaussian age-kernel rank boundary

- Artifacts: `research/K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md`, P155–P156, and
  scoped updates to the K16 derivation, design-space, prior-art,
  phase-status, originality, similarity, research log, pitfalls, AI-use, and
  provenance records.
- Primary source: Charles A. Micchelli (1986), “Interpolation of scattered
  data: Distance matrices and conditionally positive definite functions,”
  *Constructive Approximation* 2(1), 11–22,
  DOI 10.1007/BF01893414. DOI record:
  <https://doi.org/10.1007/BF01893414>. The inspected full-text PDF is linked
  from the Gaussian rank-boundary note.
- Independent work: derived the Gaussian Fourier quadratic-form identity and
  Vandermonde strict-positivity argument for distinct integer ages, then
  derived the exact bounded-age event/exposure count table for K16's ratio.
- Scope: this proves only unbounded feature rank for the specified Gaussian
  kernel and exact count-table equivalence on the capped age domain. It does
  not prove an impossibility for arbitrary nonlinear finite states or a
  novelty claim. No third-party code, data, or experiments were used. No
  KSKBL candidate was admitted or implemented.

## Research artifact provenance — associative kernel-state composition boundary

- Artifacts: `research/ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md`,
  `research/diagnostics/verify_quadratic_composition_degree.py`, P157, and
  scoped additions to phase status, research log, prior-art, originality,
  similarity, design-space, AI-use, and prefix-scan records.
- Sources: Liang et al. (NeurIPS 2019), <https://proceedings.neurips.cc/paper/2019/hash/7e9e346dc5fd268b49bf418523af8679-Abstract.html>;
  Bloch et al. (2026), <https://arxiv.org/abs/2603.19198>;
  Hager et al. (2026), <https://arxiv.org/abs/2603.04525>; and Tóth et al.
  (2025), DOI <https://doi.org/10.1137/23M1620478>.
- Independent work: derived the exact summary/action conditions and the
  degree-doubling induction for the specified scalar transition. The
  diagnostic uses independently written standard-library exact-integer
  polynomial arithmetic.
- Scope: this is a representation-specific closure boundary. It neither
  proves general scan impossibility nor establishes a KSKBL candidate or
  originality claim. No third-party code, data, figures, or results were
  copied or reproduced. The cited experiments were not reproduced.

## Research artifact provenance — nonlinear parallel-training prior-art screen

- Artifacts: `research/NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md`,
  P158, and scoped additions to phase status, research log, prior-art,
  originality, similarity, design-space, pitfalls, AI-use, prefix-scan, and
  composition-boundary records.
- Sources: Lim et al., ICLR 2024,
  <https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3bfbd65743e60c685a3845bd61ce15f-Abstract-Conference.html>;
  Gonzalez et al., NeurIPS 2024,
  <https://proceedings.neurips.cc/paper_files/paper/2024/file/0b2b199fdd52089b31d3a0120e400b2a-Paper-Conference.pdf>;
  Danieli et al., ICLR 2026,
  <https://openreview.net/pdf/b1bbe46f56edc2078caf7c9ebf274793c27ab855c.pdf>;
  Hess et al., <https://arxiv.org/abs/2605.12683>; Gaudreault and Mao,
  <https://arxiv.org/abs/2605.17108>.
- Work performed: compared fixed-size summary scans with iterative
  whole-sequence Newton solves and tree-defined recurrence semantics. Source
  details and access limits are recorded in the screen.
- Scope: no source implementation, code, data, benchmark, or result was
  copied or reproduced. The review establishes prior-art constraints, not a
  KSKBL candidate, equivalence result, or originality conclusion.

## Research artifact provenance — recurrent signature-RKHS screen

- Artifacts: `research/RNN_SIGNATURE_RKHS_PRIOR_ART_SCREEN.md`, P159, and
  additions to phase status, research log, prior-art, originality, similarity,
  design-space, pitfalls, AI-use, and provenance records.
- Source: Adeline Fermanian, Pierre Marion, Jean-Philippe Vert, and Gérard
  Biau, “Framing RNN as a Kernel Method: A Neural ODE Approach,” NeurIPS
  2021, <https://proceedings.neurips.cc/paper_files/paper/2021/file/18a9042b3fc5b02fe3d57fea87d6992f-Paper.pdf>.
- Work performed: recorded the signature feature map, PSD consequence, and
  conditional RNN output representation; separated this mathematical
  characterization from an online fixed-size kernel-state algorithm.
- Scope: no source implementation, text, data, figures, or experiments were
  copied or reproduced. This is prior-art analysis, not a KSKBL candidate,
  equivalence finding, or originality conclusion.

## Research artifact provenance — kernel-operationality gate

- Artifacts: `research/KERNEL_OPERATIONALITY_GATE.md`, the focused extension
  in `research/FOUNDATIONS.md`, P160, and updates to phase status, research
  log, prior-art, originality, similarity, design space, pitfalls, AI-use,
  and provenance records.
- Sources: the PSD argument is derived directly from the feature-map
  definition. Relevant sequence-kernel prior art is cross-referenced in
  `RNN_SIGNATURE_RKHS_PRIOR_ART_SCREEN.md`,
  `ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md`, and `PRIOR_ART.md`.
- Work performed: proved the rank-one predictor-kernel and finite-state
  feature-kernel identities, then specified how a candidate must show that a
  non-circular kernel participates in inference.
- Scope: this is a standard mathematical consequence and a project-specific
  screening rule, not an original theorem, algorithm, or novelty result. No
  implementation or experiment was added.

## Research artifact provenance — state-feature conjugacy boundary

- Artifacts: `research/STATE_FEATURE_CONJUGACY_BOUNDARY.md`, the added
  admission check in `research/KERNEL_OPERATIONALITY_GATE.md`, P162, and
  updates to phase status and the research log.
- Sources: direct induction from the recurrent transition definition;
  related predictive-state and realization boundaries are cross-referenced
  in `PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md` and
  `CANONICAL_RECURRENT_REALIZATION_SCREEN.md`.
- Work performed: derived input-output equivalence under an injective
  feature-coordinate conjugacy and stated the readout/transition consistency
  conditions for a non-injective quotient.
- Scope: this is a standard representation argument and a screening rule,
  not an original theorem, KSKBL candidate, or originality conclusion. No
  third-party code, data, or experiments were used.

## Research artifact provenance — sparse online Koopman operator screen

- Artifacts: `research/KOOPMAN_SPARSE_ONLINE_PRIOR_ART_SCREEN.md`, P163, and
  updates to `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `DESIGN_SPACE.md`,
  `PHASE_STATUS.md`, `ORIGINALITY.md`, `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Source: Boya Hou, Sina Sanjari, Nathan Dahlin, Alec Koppel, and Subhonmesh
  Bose, “Nonparametric Sparse Online Learning of the Koopman Operator,”
  [arXiv:2405.07432v4](https://arxiv.org/abs/2405.07432v4), last revised
  2026-04-15. The lead author's publication page lists it as to appear in
  SICON 2026: <https://boyahou.github.io/>.
- Work performed: inspected the RKHS/CME and Koopman relationship, the
  regularized operator loss, the online sample-centered operator update,
  error-threshold dictionary sparsification, and the stated convergence
  scope. Compared the physical Markov-state assumption and adaptive support
  against KSKBL's arbitrary-sequence and fixed-state requirements.
- Scope: this records prior art, not a KSKBL algorithm, full-model
  equivalence, or global originality conclusion. No code, data, figures,
  tests, or experiments were copied, added, or run.

## Research artifact provenance — history-space shift-append screen

- Artifacts: `research/HISTORY_SPACE_SHIFT_APPEND_PRIOR_ART_SCREEN.md`, P164,
  and updates to `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `DESIGN_SPACE.md`,
  `PHASE_STATUS.md`, `PITFALLS.md`, `ORIGINALITY.md`, `RESEARCH_LOG.md`, and
  `AI_USAGE.md`.
- Source: Lennon J. Shikhman, “HS-FNO: History-Space Fourier Neural Operator
  for Non-Markovian Partial Differential Equations,”
  [arXiv:2605.09523v2](https://arxiv.org/abs/2605.09523), submitted
  2026-05-10 and last revised 2026-05-12.
- Work performed: inspected the official v2 full text for the history-state
  definition, shift-append equation, learned slice predictor, training
  objective, complexity statement, finite-dimensional analysis, and stated
  limitations. Compared its explicit finite-window state with KSKBL’s
  operative sequence-kernel and fixed-state requirements.
- Scope: this is a targeted prior-art screen, not a candidate, complete-model
  equivalence finding, or originality certification. No source code, data,
  figures, tests, or experimental results were copied or reproduced.

## Research artifact provenance — recurrent state migration screen

- Artifacts: `research/REPLAY_FREE_STATE_MIGRATION_PRIOR_ART_SCREEN.md`,
  P165, and updates to `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
  `DESIGN_SPACE.md`, `PHASE_STATUS.md`, `PITFALLS.md`,
  `ORIGINALITY.md`, `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Source: Khizar Qureshi, “Information Limits of Replay-Free Recurrent
  State Migration,” [arXiv:2611.19345v2](https://arxiv.org/abs/2611.19345),
  submitted 2026-11-14 and last revised 2026-11-17.
- Work performed: inspected the official v2 text for the migration task,
  reachable coefficient-space theorem, scalar-input bound, finite-horizon
  tolerance and bit results, causal construction, and explicit scope limits.
- Scope: this is an adjacent prior-art screen, not a KSKBL theorem, candidate,
  complete-model equivalence finding, or originality certification. No code,
  data, or experiments were copied or reproduced.

## Research artifact provenance — fixed-matrix associative recall screen

- Artifacts: research/FIXED_MATRIX_ASSOCIATIVE_RECALL_PRIOR_ART_SCREEN.md,
  P166, and updates to PRIOR_ART.md, SIMILARITY_AUDIT.md, DESIGN_SPACE.md,
  PHASE_STATUS.md, PITFALLS.md, ORIGINALITY.md, RESEARCH_LOG.md, and
  AI_USAGE.md.
- Source: Samuel Larson, “Constant-Memory Recall: Learned Associations in a
  Fixed Matrix State,” [arXiv:2610.00232v1](https://arxiv.org/abs/2610.00232),
  submitted 2026-09-23.
- Work performed: inspected the official v1 full text for the episode task,
  key/value state update, query readout, state-memory accounting, reported
  controls, and stated limitations; compared these with the KSKBL Keyless,
  Kernel-Based, and capacity-analysis requirements.
- Scope: targeted adjacent prior-art screen only. The experiment was not
  reproduced; code and ancillary artifacts were not audited. No candidate,
  KSKBL theorem, or originality certification was created.

## Research artifact provenance — weighted-automata source access audit

- Artifacts: WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md, P167, and updates
  to PRIOR_ART.md, SIMILARITY_AUDIT.md, ORIGINALITY.md, PHASE_STATUS.md,
  PITFALLS.md, RESEARCH_LOG.md, and AI_USAGE.md.
- Sources: Slimane Bellaouar, “Noyaux de mots et d’arbres : efficacité et
  unification,” doctoral thesis, 2018, HAL tel-01832502; Bellaouar et al.,
  “Weighted Automata Sequence Kernel,” ICMLC 2017, DOI
  10.1145/3055635.3056637; Bellaouar et al., “Weighted automata sequence
  kernel: Unification and generalization,” Knowledge-Based Systems 212
  (2021), DOI 10.1016/j.knosys.2020.106654.
- Work performed: searched for accessible full-text copies and inspected the
  official publisher abstracts, HAL thesis search record, and indexed
  excerpts identifying the GASWA chapter. The direct HAL file was denied by
  the available reader; the Academia text extraction is corrupted.
- Scope: source discovery and access audit only. Search snippets were not
  treated as full-text equation or proof verification. No source code, data,
  or experiment was copied or reproduced.

## Research artifact provenance — recurrent process-composition audit

- Artifacts: FUNCTORIAL_PROCESS_SEQUENCE_AUDIT.md, P168, and updates to
  PRIOR_ART.md, SIMILARITY_AUDIT.md, DESIGN_SPACE.md, PHASE_STATUS.md,
  ORIGINALITY.md, PITFALLS.md, RESEARCH_LOG.md, and AI_USAGE.md.
- Source: Shanfeng Hu, “Proc-to-Spec: A Functorial Map of Network
  Processes,” Transactions on Machine Learning Research, February 2026,
  [official full text](https://openreview.net/pdf?id=pT84Ii6igG).
- Work performed: inspected the stated process and recurrent-model
  definitions and Theorems 1–2 with their appendices; derived the standard
  monoid action induced by deterministic per-observation state transitions;
  scoped the paper's path-versus-endpoint comparison to endpoint-only
  process semantics.
- Scope: focused mathematical audit of the recurrent-model comparison.
  The full Proc-to-Spec framework, released code, and experiments were not
  audited or reproduced. No KSKBL candidate or originality certification
  was created.

## Research artifact provenance — Mamba-3 prior-art screen

- Artifacts: `MAMBA3_PRIOR_ART_SCREEN.md`, P169, and updates to
  `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `DESIGN_SPACE.md`, `PHASE_STATUS.md`,
  `ORIGINALITY.md`, `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Source: Aakash Lahoti, Kevin Y. Li, Berlin Chen, Caitlin Wang, Aviv Bick,
  J. Zico Kolter, Tri Dao, and Albert Gu, “Mamba-3: Improved Sequence
  Modeling using State Space Principles,” arXiv:2603.15569 (2026), ICLR
  2026, <https://arxiv.org/abs/2603.15569>.
- Work performed: inspected the full arXiv HTML for §§2.2–3.4, Propositions
  1–4, MIMO/chunked equations, and the SSD discussion; compared the stated
  equations with K0–K16's recorded mechanism families.
- Result: component-level recurrence prior art is recorded; complete-model
  equivalence to a KSKBL candidate is not established. No new candidate,
  implementation, test, experiment, or performance claim was added.
- Scope: targeted literature screen, not an exhaustive search, code audit,
  experiment reproduction, or human originality certification.

## Research artifact provenance — LRKOL/SRKOL coverage recheck

- Artifacts: P170, plus entries in `RESEARCH_LOG.md` and `AI_USAGE.md`.
- Sources: Fan and Song, “A Linear Recurrent Kernel Online Learning
  Algorithm with Sparse Updates,” *Neural Networks* 50 (2014),
  [DOI 10.1016/j.neunet.2013.11.011](https://doi.org/10.1016/j.neunet.2013.11.011);
  Fan et al., “Kernel Online Learning Algorithm with State Feedbacks,”
  *Knowledge-Based Systems* 89 (2015),
  [DOI 10.1016/j.knosys.2015.07.001](https://doi.org/10.1016/j.knosys.2015.07.001).
- Work performed: searched exact-title/DOI results and checked the existing
  prior-art, research-log, and pitfall records. The LRKOL PubMed record and
  publisher-indexed SRKOL preview did not provide complete equations in the
  returned material.
- Result: the check confirmed existing mechanism-level prior art and access
  limits; it did not change candidate status or support an originality claim.
- Scope: coverage recheck only. No equations were inferred from snippets,
  and no code, tests, data, or experiments were copied or reproduced.
## Research artifact provenance — KMED-PrO prior-art screen

- Artifacts: PRO_FILTERING_KMED_PRIOR_ART_SCREEN.md, P171, and updates to
  PRIOR_ART.md, SIMILARITY_AUDIT.md, DESIGN_SPACE.md, PHASE_STATUS.md,
  ORIGINALITY.md, RESEARCH_LOG.md, AI_USAGE.md, and
  KERNEL_OPERATIONALITY_GATE.md.
- Source: Linfeng Wang, Nikolas Nüsken, and Chris J. Oates, “PrO Filtering
  via Kernel Mean Embedding Dynamics,” arXiv:2611.34809v1,
  <https://arxiv.org/abs/2611.34809>; Linfeng Wang and Nikolas Nüsken,
  “Measure Transport with Kernel Mean Embeddings,” arXiv:2401.12967v2,
  <https://arxiv.org/abs/2401.12967>; Aimee Maurais and Youssef Marzouk,
  “Sampling in Unit Time with Kernel Fisher-Rao Flow,” ICML 2024,
  <https://proceedings.mlr.press/v235/maurais24a.html>.
- Work performed: inspected the 2026 PrO paper's full arXiv HTML for
  Sections 2.1–2.5, Algorithm 1, cost, and limitations; inspected the KME v2
  full HTML and the KFR-flow v3 full HTML for their update equations and
  relationship. Compared the particle-transport family with KSKBL's stated
  sequence-learning task and kernel criteria.
- Result: recorded adjacent mechanism-family prior art for kernel-dependent
  online state evolution. No equation-level equivalence to K0–K16 or an
  unspecified KSKBL core was established. No candidate, code, test, or
  experiment was added.
- Scope: targeted prior-art screen only. The papers' reported experiments,
  implementations, and code were not reproduced; no human originality
  certification follows.

## Research artifact provenance — finite-state prediction problem screen

- Artifacts: `FINITE_STATE_KERNEL_PREDICTION_PROBLEM_SCREEN.md`, P172, and
  cross-references in `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
  `DESIGN_SPACE.md`, `PHASE_STATUS.md`, `ORIGINALITY.md`, `RESEARCH_LOG.md`,
  and `AI_USAGE.md`.
- Source: Santiago Cifuentes, Santiago Figueira, Ariel Bendersky, and
  Martín Moroni, “Probabilistic, Quantum, and Counter Automata Cannot Beat
  Deterministic Automata at Predicting Sequences,” arXiv:2612.03834v1,
  <https://arxiv.org/abs/2612.03834>.
- Work performed: inspected the arXiv v1 HTML for the model definitions,
  probabilistic finite-state Proposition 1 and Corollary 1, asymptotic
  Theorem 1, quantum result, and pushdown separation. Separately derived
  the state-cardinality class inclusion and scoped its minimax consequence.
- Result: recorded adjacent finite-state prediction theory and rejected the
  state-cardinality-only research question before candidate generation. No
  algorithm, code, test, or experiment was added.
- Scope: the cited work's loss is 0–1 miss rate on individual binary
  sequences. No extension to log loss, stationary ergodic laws, exact-real
  neural states, or resource-matched compute was proved. Human originality
  review remains pending.

## Research artifact provenance — primitive-recursive superpredictor screen

- Artifacts: `PRIMITIVE_RECURSIVE_SUPERPREDICTOR_PRIOR_ART_SCREEN.md`, P173,
  and cross-references in `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
  `DESIGN_SPACE.md`, `PHASE_STATUS.md`, `ORIGINALITY.md`, `RESEARCH_LOG.md`,
  and `AI_USAGE.md`.
- Source: Amir Leshem, “Universal Individual-Sequence Prediction with a
  Primitive-Recursive Superpredictor,” arXiv:2607.25712v1,
  <https://arxiv.org/abs/2607.25712>.
- Work performed: inspected the full arXiv v1 HTML for definitions, the
  countable expert mixture, Theorem IV.3 and its regret bound, the
  stationary-ergodic Bayes-error result, the finite-state separation, and
  stated computational limits.
- Result: recorded adjacent prior art that bounds universal-prediction
  claims for fixed computable models. No KSKBL candidate, implementation,
  test, or experiment was added.
- Scope: the source uses individual binary sequences and conditional
  zero-one loss. No log-loss theorem or resource-matched finite-state
  baseline was derived. No proof, code, or experiment was independently
  reproduced; human originality review remains pending.

## Research artifact provenance — K17 and adjacent prior-art screens

- Artifacts: `candidates/K17/DERIVATION.md`,
  `DELTAPRODUCT_PRIOR_ART_SCREEN.md`,
  `STREAMING_RECURRENT_MEMORY_PRIOR_ART_SCREEN.md`,
  `DYNAMIC_COMPRESSION_PRIOR_ART_SCREEN.md`, P174–P175, and cross-references
  in `ORIGINALITY.md`, `SIMILARITY_AUDIT.md`, `PRIOR_ART.md`, `DESIGN_SPACE.md`,
  `PHASE_STATUS.md`, `RESEARCH_LOG.md`, `AI_USAGE.md`, and `PITFALLS.md`.
- Sources: Siems et al., “DeltaProduct: Improving State-Tracking in Linear
  RNNs via Householder Products,” NeurIPS 2025,
  [DOI 10.52202/085713-5141](https://doi.org/10.52202/085713-5141) and
  [arXiv:2502.10297v7](https://arxiv.org/abs/2502.10297); Elsayed et al.,
  [“Streaming Recurrent Memory”](https://arxiv.org/abs/2610.34833),
  arXiv:2610.34833v1; Pari et al., [“Dynamic Compression in Recurrent
  Networks”](https://arxiv.org/abs/2608.17896), arXiv:2608.17896v1; and
  Mhammedi et al., [“Efficient Orthogonal Parametrisation of Recurrent Neural
  Networks Using Householder Reflections”](https://proceedings.mlr.press/v70/mhammedi17a.html),
  ICML 2017.
- Work performed: derived K17 from an RKHS projection constraint and then
  compared the exact state transition with primary-source equations. Audited
  finite-feature and exact-RKHS storage costs, KSKBL Keyless and kernel gates,
  and raw-history re-scanning memory.
- Result: K17 was rejected before implementation because the finite-feature
  transition is a known generalized Householder family and the exact
  infinite-dimensional realization has no demonstrated bounded state or
  distinct task contribution. The sources are component/adjacent prior art;
  complete-model equivalence is not claimed.
- Scope: targeted literature review only. No code, tests, experiments,
  source data, figures, or results were copied or reproduced. Human review
  remains pending. First archival commit: `811d408ecb0230849aad826fe028c356b861dca9`.

## Research artifact provenance — Functional Wiener Filter screen

- Artifact: `FUNCTIONAL_WIENER_FILTER_PRIOR_ART_SCREEN.md`, P182, and
  cross-references in `FOUNDATIONS.md`, `KERNEL_OPERATIONALITY_GATE.md`,
  `DESIGN_SPACE.md`, `PRIOR_ART.md`, `ORIGINALITY.md`,
  `SIMILARITY_AUDIT.md`, `PHASE_STATUS.md`, `RESEARCH_LOG.md`,
  `AI_USAGE.md`, and `PITFALLS.md`.
- Sources: Colburn et al., “A Closed-Form Solution for Kernel Adaptive
  Filtering,” *Signal Processing* 244 (2026), DOI
  [10.1016/j.sigpro.2026.110543](https://doi.org/10.1016/j.sigpro.2026.110543),
  and arXiv:2402.03497v3; Colburn et al., “The Functional Wiener Filter,”
  arXiv:2301.00291.
- Work performed: checked the 2026 full arXiv HTML equations, assumptions,
  finite feature approximation, induced feature-time second-moment matrix,
  pseudoinverse MMSE readout, finite-lag interpretation, and paper-reported
  complexity. Checked the publisher-indexed article metadata. Reviewed only
  the 2023 predecessor's primary arXiv abstract and metadata.
- Result: FWF is direct prior art for broad keyless finite-history nonlinear
  RKHS filtering, but no full-model equation equivalence to K0–K17 was
  established. No K18 was opened and no candidate status changed.
- Scope: targeted review; no code, data, figures, or results were copied or
  reproduced. The paper's experiments were not reproduced, code was not
  audited, and human review remains pending.

## Research artifact provenance — K18 and nonstationary kernel adaptation

- Artifacts: `candidates/K18/DERIVATION.md`,
  `NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md`, P183, and cross-
  references in `PRIOR_ART.md`, `FOUNDATIONS.md`,
  `KERNEL_OPERATIONALITY_GATE.md`, `DESIGN_SPACE.md`, `ORIGINALITY.md`,
  `SIMILARITY_AUDIT.md`, `PHASE_STATUS.md`, `RESEARCH_LOG.md`,
  `AI_USAGE.md`, and `PITFALLS.md`.
- Sources: Van Vaerenbergh et al., “Kernel Recursive Least-Squares Tracker
  for Time-Varying Regression,” DOI
  <https://doi.org/10.1109/TNNLS.2012.2200500>; Bedi et al., “Nonstationary
  Nonparametric Online Learning: Balancing Dynamic Regret and Model
  Parsimony,” <https://arxiv.org/abs/1909.05442>; Zhang and Li,
  “Convergence Conditions of Online Regularized Statistical Learning in
  Reproducing Kernel Hilbert Space With Non-Stationary Data,”
  <https://arxiv.org/abs/2404.03211>.
- Work performed: derived discounted normal equations for explicit causal
  history features; verified the fixed-ridge and discounted-ridge recurrences
  separately; compared the resulting estimator and state costs with the
  inspected primary sources. The source screen records inspected sections
  and access scope.
- Result: K18 passes the project's operational kernel and Keyless checks but
  was rejected before implementation because its learning rule is standard
  discounted least squares and no distinct contribution was established.
  This is not complete-model equivalence to one source and not a global
  novelty determination. No implementation, tests, or experiments were
  produced; human review remains pending.
- Scope: targeted literature review; cited experiments were not reproduced.
  No code, datasets, figures, or reported results were copied.

## Research artifact provenance — finite-dimensional LTI lag-filter screen

- Artifact: `RATIONAL_LAG_FILTER_PRIOR_ART_SCREEN.md`, P184, and cross-
  references in `PRIOR_ART.md`, `KERNEL_OPERATIONALITY_GATE.md`,
  `DESIGN_SPACE.md`, `ORIGINALITY.md`, `SIMILARITY_AUDIT.md`,
  `PHASE_STATUS.md`, `RESEARCH_LOG.md`, `AI_USAGE.md`, and `PITFALLS.md`.
- Sources: Ho and Kalman, “Effective Construction of Linear State-Variable
  Models from Input/Output Functions,” *Regelungstechnik* 14 (1966),
  545–548; the NASA NTRS bibliographic record was inspected, but the full
  original paper was not available through that record. De Schutter,
  “Minimal State-Space Realization in Linear System Theory: An Overview,”
  *Journal of Computational and Applied Mathematics* 121(1–2) (2000),
  331–354, DOI <https://doi.org/10.1016/S0377-0427(00)00341-1>; the
  author-hosted TU Delft report and journal metadata were checked. Liang
  et al., “Kernel-Based Approaches for Sequence Modeling: Connections to
  Neural Methods,” NeurIPS 2019; the official proceedings paper was
  inspected.
- Work performed: independently factored the Markov-parameter Hankel
  matrix through observability and controllability operators; checked the
  scope of the minimal-realization and rational-transfer claims against
  the reviewed systems-theory source; compared this LTI subfamily with
  existing KSKBL kernel and recurrent-kernel screens.
- Result: finite-dimensional LTI lag filters and exponential mode banks
  are established realization families. This is not a new theorem or a
  candidate disposition. No K19 was opened, and no equivalence to nonlinear
  or input-dependent KSKBL mechanisms is asserted.
- Scope: targeted prior-art review. No code, tests, experiments, data,
  figures, or historical results were copied or reproduced. Human review
  remains pending.

## Research artifact provenance — nonlinear realization boundary

- Artifact: `NONLINEAR_REALIZATION_HANKEL_BOUNDARY.md`, P185, and cross-
  references in `PRIOR_ART.md`, `DESIGN_SPACE.md`, `ORIGINALITY.md`,
  `SIMILARITY_AUDIT.md`, `PHASE_STATUS.md`, `RESEARCH_LOG.md`,
  `AI_USAGE.md`, and `PITFALLS.md`.
- Sources: Arbib and Manes, “Generalized Hankel Matrices and System
  Realization,” *SIAM Journal on Mathematical Analysis* 11(3) (1980),
  405–424, DOI <https://doi.org/10.1137/0511038>; their 1977 UMass report
  version; Fliess, “Matrices de Hankel” (1974), as cited there; Sussmann,
  “Existence and Uniqueness of Minimal Realizations of Nonlinear Systems,”
  DOI <https://doi.org/10.1007/BF01683278>; and Kotta, Moog, and Tõnso,
  “Minimal Realizations of Nonlinear Systems,” DOI
  <https://doi.org/10.1016/j.automatica.2018.05.007>.
- Work performed: derived an exact scalar streaming recurrence and an
  arbitrarily large full-rank family of ordinary word-Hankel submatrices;
  checked the claim's scope against generalized Hankel and nonlinear
  realization prior art. Distinguished scalar-state coordinate count from
  finite-bit storage.
- Result: P184's LTI rank result is not extended to general nonlinear
  recurrence. This is a scope correction, not a candidate or originality
  claim. K0–K18 remain rejected; no K19, code, tests, or experiments were
  added.
- Access limits: the publisher exposed the 1980 SIAM abstract, not its full
  text. Sussmann's and Kotta et al.'s abstracts/records were inspected, not
  their full papers. Fliess' full paper was not inspected.

## Initial-state sensitivity kernel direction screen — 2026-12-05

- Artifact: `INITIAL_STATE_SENSITIVITY_KERNEL_SCREEN.md`, P188, and
  cross-references in `PRIOR_ART.md`, `DESIGN_SPACE.md`, `ORIGINALITY.md`,
  `SIMILARITY_AUDIT.md`, `PHASE_STATUS.md`, `RESEARCH_LOG.md`, `AI_USAGE.md`,
  and `PITFALLS.md`.
- Sources: Tino, “Dynamical Systems as Temporal Feature Spaces,” JMLR
  21(44):1–42 (2020), official JMLR record and paper;
  Alemohammad et al., “The Recurrent Neural Tangent Kernel,” ICLR 2021,
  official OpenReview proceedings PDF and arXiv full text; Graves,
  *Supervised Sequence Labelling with Recurrent Neural Networks* (2012),
  Section 3.2.5, Springer metadata and author-hosted full text.
- Work performed: defined the initial-state Jacobian feature and proved its
  Frobenius Gram is PSD; derived its exact dependence on sequence length for
  additive LTI transitions; derived the full input Jacobian in that class;
  distinguished this derivative from state features and parameter-gradient
  RNTK features; checked the prior diagnostic use and stated limitation of
  sequential Jacobians in Graves (2012).
- Result: the direction was rejected before K19 registration because the
  bare kernel has no learner or inference-time operator and has an exact
  content-blind LTI subfamily. This is not a theorem about all nonlinear
  sensitivity features and not a global originality assessment.
- Scope: targeted prior-art review. No code, tests, experiments, datasets,
  figures, or reported results were copied or reproduced. Human review
  remains pending.

## 2026-12-05 — supplementary finite-state QRC re-audit

- Artifact: correction to `STABLE_KERNEL_SEQUENCE_SCREEN.md`, `PRIOR_ART.md`,
  `FOUNDATIONS.md`, `SIMILARITY_AUDIT.md`, and `ORIGINALITY.md`; correction
  to P127 and addition of P189 in `PITFALLS.md`.
- Source: Ce Wang, “Emergent Recursive Kernels in Quantum Reservoir
  Computing,” arXiv:2610.34430v1, primary HTML, Sections S2, S4, and S5.
- Work performed: inspected Eqs. S2.1, S4.2–S4.4, and S5.1–S5.2; derived
  the real state-coordinate bound and generic recursive feature-width
  formula from the stated local feature ranks.
- Result: the exact finite reservoir gives a fixed-size physical state and
  linear readout independent of training supports after fitting. Its state
  Gram is an inference-time kernel and the recurrence has no token-addressed
  query-key read, so the model instantiates the project's broad Keyless,
  Sequence, Kernel-Based, and Learning descriptors. The generic Haar feature
  width grows as `3^L - 1`. This corrects the prior screen's unqualified
  claim that the paper had no support-independent predictor and records the
  broad category as established prior art.
- Scope: this is a targeted prior-art correction, not a KSKBL candidate or a
  complete-model equivalence result. The source's experiments were not
  reproduced. No third-party code, data, figures, or results were copied.
  Human review remains pending.

## 2026-12-05 — recurrent-state quantization screen

- Artifact: `RECURRENT_STATE_QUANTIZATION_PRIOR_ART_SCREEN.md`, P190, and
  references in `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`,
  `DESIGN_SPACE.md`, `PHASE_STATUS.md`, and `PITFALLS.md`.
- Source: Zhang et al., “DAMP: Decay-Aware Mixed-Precision Recurrent-State
  Quantization,” arXiv:2608.27513v2, primary HTML Sections 3–6 and Appendices
  A–C.
- Work performed: reviewed the GDN/KDA state and quantization equations;
  independently derived the exact accumulated-error recursion and a
  conditional nonexpansive norm bound.
- Result: DAMP's per-channel score is an empirical finite-horizon allocation
  heuristic. The exact error propagation uses the full key-dependent matrix
  transition, so the scalar decay product is not a general bound. The source
  model uses query-to-key retrieval and does not satisfy the project's
  Keyless criterion.
- Scope: this is prior-art analysis and a standard conditional norm
  calculation, not a KSKBL candidate or new theorem claim. No code or
  experiment was reproduced. Reported source results are not presented as
  Isvik-Team measurements. Human review remains pending.

## Contracting recurrent observer screen: 2026-12-05

- Artifact: `CONTRACTING_RNN_OBSERVER_PRIOR_ART_SCREEN.md`, P194, and
  cross-references in `PRIOR_ART.md`, `DESIGN_SPACE.md`,
  `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`, `PHASE_STATUS.md`, `AI_USAGE.md`,
  and `PITFALLS.md`.
- Source: Vincent Andrieu, Pauline Bernard, Lucas Brivadis, Laurent Praly,
  and Christian Wolf, “Provable State Estimation with Recurrent Models,”
  arXiv:2611.09217v1, full 52-page PDF.
- Work performed: reviewed Theorems 3.4, 3.7, and 5.3, the stated
  observability and filter-rank assumptions, the residual-RNN discretization,
  and the limitations. Independently compared the source's
  same-observation-path contraction with the shared-input contraction bound
  in P125.
- Result: this is adjacent deterministic observer and recurrent-stability
  prior art. It does not define an operative PSD sequence kernel, and it does
  not contradict arbitrary-suffix recall bounds under their stated
  assumptions. No KSKBL candidate or equivalence claim was added.
- Scope: targeted prior-art review. No source code, data, figures, or
  reported results were copied or reproduced. No tests or experiments were
  run. Human review remains pending.

## 2026-12-05 — causal embedding prior-art screen

- Artifact: `CAUSAL_EMBEDDING_PRIOR_ART_SCREEN.md`, P199, and cross-references
  in `FOUNDATIONS.md`, `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
  `ORIGINALITY.md`, `DESIGN_SPACE.md`, `PHASE_STATUS.md`, `PITFALLS.md`,
  `RESEARCH_LOG.md`, and `AI_USAGE.md`.
- Source: G. Manjunath, A. de Clercq, and M. J. Steynberg, “Universal Set of
  Observables for Forecasting Physical Systems Through Causal Embedding,”
  *IEEE Transactions on Neural Networks and Learning Systems* 37(5),
  2391–2399 (2026), DOI `10.1109/TNNLS.2025.3632965`; arXiv:2105.10759v4.
  Inspected the accepted article hosted by the University of Pretoria and
  the arXiv HTML. IEEE Xplore's page required JavaScript in this review.
- Work performed: checked the driven-system recurrence, unique solution
  property and state-input invertibility conditions, the history functional,
  the state-pair embedding theorem, and the RNN forecasting construction;
  compared the exact scope with the project's kernel and Keyless admission
  definitions.
- Result: adjacent representation-level prior art for causal recurrent
  encoding of deterministic infinite histories and state-pair forecasting.
  No Mercer sequence kernel or generic stochastic autoregressive learner is
  defined; no equation-level equivalence to K0–K18 is asserted. No candidate
  was opened.
- Scope: no source code, data, figures, or reported results were copied or
  reproduced. No tests or experiments were run. Human review remains
  pending.

## 2026-12-06 — fixed-feature associative-recall diagnostic

- Artifacts: the associative-recall capacity diagnostic, its PyTorch
  experiment and tests, P224–P226, and the JSON result artifact.
- Data provenance: all token sequences and labels were generated
  deterministically from the stated four-key/four-value bijection protocol.
  No external dataset or third-party code was used.
- Inherited methods: truncated signatures, log-signatures, and TensorSketch
  are established methods. Their sources and attributed status are recorded
  in the candidate and prior-art files; this task experiment does not claim
  those mechanisms as Isvik-Team inventions.
- Work performed: implemented a fixed one-hot feature comparison and
  trainable linear readouts; tested a proposed depth-three witness, rejected
  it after a label-changing counterexample, added train-fitted and oracle
  count-only baselines, then ran the corrected protocol on CPU for three
  mapping-split/initialization seeds.
- Result: depth-three signature test accuracy was 0.927, 0.880, and 0.807;
  the other tested feature conditions were at or below 0.09. The train-fitted
  count-only baseline scored 0.083, 0.083, and 0; the test-label count-only
  oracle scored 0.417, 0.417, and 0.500. The experiment had only 24 possible
  mappings, three splits, and unmatched feature and parameter budgets. It
  provides narrow synthetic evidence only.
- Reproduction: environment, Git revision, and SHA-256 source hashes are
  stored in results/associative_recall_one_hot.json. Tests passed for the
  counterexample and readout autograd path. No runtime comparison or
  originality claim was made; human review remains pending.

## 2026-12-06 — third-level signature CountSketch experiment

- Artifacts: E3 candidate note, focused prior-art screen, PyTorch experiment,
  tests, P227, and results/signature_level3_countsketch.json.
- Inherited methods: the truncated signature recurrence and CountSketch are
  established methods. The implementation applies the documented sparse
  linear map to the dense third-level feature block; no third-party code,
  dataset, figure, or result was used.
- Work performed: specified the projected feature map and PSD argument,
  implemented a readout-only prototype, tested the sparse map against a
  direct reference, exhaustively enumerated tiny maps for the expected
  inner-product identity, and ran four widths on three paired mapping
  splits.
- Result: R=512 used 2,496 readout parameters versus 4,448 for the exact
  readout and achieved mean test accuracy 0.802 versus 0.872. The experiment
  still computed the dense core; it provides no runtime, core-state, or total
  activation-memory measurement.
- Reproduction: software, CPU metadata, Git revision, and source hashes are
  stored in the JSON artifact. The result is an attributed task-specific
  compression study, not an originality claim. Human review remains pending.

## 2026-12-06 — paired embedding-trainability ablation

- Artifacts: `E4_PAIRED_EMBEDDING_TRAINABILITY.md`, the experiment and test
  source, and `results/e4_paired_embedding_trainability.json`.
- Inherited methods: exact truncated signatures and the recursive
  TensorSketch signature adaptation are attributed to the sources recorded
  in the E4 candidate and prior-art screen. No third-party implementation,
  data, figure, or result was used.
- Project contribution: a paired evaluation protocol that copies model
  initialization and shares each sampled split while changing only whether
  the embedding table is trainable. This is an experimental-control
  contribution, not a new sequence-learning mechanism.
- Results: mean trainable-minus-frozen test-accuracy changes were -0.23
  percentage points for exact depth three and +0.88 points for E4 R=32,
  with mixed per-seed signs. No broad learning or originality claim follows.
- Reproduction: the JSON records hardware, software, Git revision, and
  SHA-256 hashes for all eight source files used. All hashes matched the
  current files after execution. Human review remains pending.

## 2026-12-06 — Phase 8 compact baseline comparison

- Artifacts: `PHASE8_FAIR_COMPARISON.md`, the PyTorch comparison and tests,
  and `results/phase8_comparative_evaluation.json`.
- Inherited methods: KSKBL-side signature, log-signature, and TensorSketch
  implementations are attributed to their recorded prior work. The external
  controls use PyTorch's GRU and Transformer modules, following Cho et al.
  (2014) and Vaswani et al. (2017). No third-party source code, dataset,
  figure, or result was copied.
- Protocol: three fresh paired data seeds, identical splits, six compact
  models, similar parameter counts, 201 full-batch Adam epochs, and CPU
  eager inference measurements at batches 1 and 128.
- Result: signature variants and GRU learned the simple order task; the
  44-parameter Transformer remained near chance. On this machine, signature
  variants were slower than GRU. No KSKBL advantage or broad architecture
  conclusion is claimed.
- Reproduction: the result JSON contains seven source hashes, environment,
  commit, per-seed accuracy, training time, persistent buffers, and latency.
  All hashes matched the files used by the completed run. Human review
  remains pending.
## 2026-12-06 — public research whitepaper

- Source records: research/FOUNDATIONS.md, research/PHASE_STATUS.md,
  research/TEST_COVERAGE.md, research/PHASE8_FAIR_COMPARISON.md, the
  associative-recall and E4 research notes, and their linked raw results.
- Work product: docs/WHITEPAPER.md, its README/index/changelog links, and an
  Isvik-Team-created SVG showing the attributed sequence-classification
  data path. No third-party figure or experimental result was used.
- Bibliography: checked primary records for the cited sequence-kernel,
  signature, attention, SSM, GRU, and TensorSketch sources. Corrected an
  unrelated arXiv identifier in the TensorSketch citation; see P236.
- Validation: local links in the edited Markdown files and the SVG XML were
  checked. No experiment or test suite was run for this documentation work.

## Public metadata redaction — 2026-12-06

The public checkout and future source archives exclude the internal instruction
file. Workstation-specific absolute paths were removed from research records
and two result JSON source-hash keys. The relative keys identify the same
source files. Recorded SHA-256 values and measured experiment values were not
changed. A historical local source archive created before this change included
the internal instructions and must not be distributed. The experiment records
mark their source trees dirty, so this privacy pass does not independently
revalidate the digests against their run-time snapshots.

## 2026-12-07 — v0.0.1 public source archive and DOI

- GitHub destination: the personal repository
  `AbyssGG/Keyless-Sequence-Kernel-Based-Learning`; the organization
  repository could not be edited with the connected account. The user accepted
  the personal repository as the release destination.
- GitHub release: pre-release `v0.0.1`, pointing to commit
  `7ea3c5dafeeaf6cf90a141b269dec8e5baeabfab`, published on 2026-12-06.
- Zenodo record: [10.5281/zenodo.24899866](https://doi.org/10.5281/zenodo.24899866);
  concept DOI: [10.5281/zenodo.24899865](https://doi.org/10.5281/zenodo.24899865).
- Archive provenance: uploaded the GitHub v0.0.1 source ZIP to Zenodo as a
  single file (`kskbl-v0.0.1.zip`, 1,578,105 bytes; MD5
  `d224313a86f4534d7dd964fa349f8218`). No wheel or model weights were
  included.
- Zenodo integration: the GitHub release event appeared in Zenodo's version
  list as failed with `Citation metadata load failed`. The DOI record was
  therefore created manually from the tag's GitHub source archive. The cause
  of the metadata-loader failure is not established by this observation.
- Metadata: creator Isvik-Team, resource type Software, version 0.0.1, public
  access, and MIT for the archived record. The public repository's first-party
  source remains Apache-2.0 OR MIT; third-party terms remain separate.
- Release record: the GitHub release description now links the version DOI and
  states that Zenodo archiving was manual after the automatic attempt failed.
  The versioned archive itself remains unchanged.
- Scientific scope: the project is described as a project-level research-
  framing contribution. No distinct KSKBL core has passed originality review;
  no global-priority, broad-capability, or performance-superiority claim is
  made.
- Public-file check: the released source tree does not contain `AGENTS.md`.
  Internal instructions remain outside the public archive.

## 2026-12-07 — documentation and research data license scope

- The project owner selected CC BY 4.0 for first-party documentation and a
  CC0 1.0 dedication for first-party research data.
- First-party software source remains licensed under Apache-2.0 OR MIT.
- Third-party material, private files, and the archived v0.0.1 snapshot remain
  outside the new documentation and data terms.
- The decision is reflected in the README files, contribution guidance,
  documentation and data license notices, and release records. Package
  license metadata remains Apache-2.0 OR MIT because it describes the software.

## Current research data notice

The separate data dedication and its notices were removed from the current
tree. Previously released data remains subject to the terms in effect at
release. The historical decision above is retained for provenance.

## 2026-12-22 — first-party license update

At the project owner's direction, the current first-party software is offered
under MITNC-1.0 or the Isvik-Team No Claude License 1.0. The latter is derived
from the Apache License 2.0 with additional exclusions. The prior license texts
are retained for previously distributed copies. Third-party terms and the
separate CC BY 4.0 documentation option remain unchanged.

## 2026-12-22 — Apache 2.0-NC source correction

The project owner selected [try-works/apachenc](https://github.com/try-works/apachenc/blob/f53c24614fb57326e1c80a996d55b2d6067dd26a/LICENSE) as the source for the Apache 2.0-NC terms. The earlier project-specific draft was replaced. The copyright holder and example link were updated, and the upstream nonbinding automated-agent notice was omitted. The license is a custom derivative of the Apache License 2.0.
