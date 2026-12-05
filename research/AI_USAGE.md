# AI use disclosure

## Phase 1 equation audit — NvoFDE variable-order operators — 2026-12-05

AI assistance inspected the official AAAI-25 source equations and derived a
counterexample to generic inversion between the displayed variable-order
Caputo derivative and fractional integral. It differentiated a scalar
composition analytically using beta and digamma identities and cross-checked
the derivative with high-precision numerical quadrature. The conclusion is
scoped to operator equivalence; the paper itself states that the general
time-dependent-order branches differ. AI assistance also drafted the
standalone diagnostic script; it does not contain a KSKBL algorithm. No
KSKBL candidate, core code, KSKBL test, or reported experiment was produced.
See P193 and
`NVOFDE_VARIABLE_ORDER_OPERATOR_AUDIT.md`.

## Phase 1 prior-art audit — LOFT-RNN — 2026-12-05

AI-assisted research searched and reviewed the publisher record, Crossref
metadata, KFUPM publication record, and a dated secondary abstract page for
LOFT-RNN. It inspected the official AAAI-25 NvoFDE paper at equation level
and checked the publisher record and indexed excerpts for Huang et al.'s
2020 variable-order fractional recurrent network. It recorded the overlap
in adaptive fractional memory, distinguished a causal lag operator from a
PSD sequence-domain kernel, and documented the unresolved LOFT-RNN
online-first date and full-text access limit. No code, tests, experiments,
or reported results were produced or reproduced. No KSKBL candidate or
originality certification was made. See P192 and
`LOFT_RNN_PRIOR_ART_AUDIT.md`.

## Phase 1 prior-art and causality audit — Echo — 2026-12-05

AI-assisted research inspected the primary arXiv v1 HTML equations for
Echo's projected keys and queries, ridge sufficient statistics, whitened
Koopman operator, power filter, causal chunk protocol, and sequence-max
normalization. It derived the scale dependence of the ridge readout and a
small exact-rational scalar witness. The audit records Echo as adjacent
kernel-ridge retrieval prior art that fails the project's strict Keyless
criterion because it reads historical key features with a query. It also
records the equation-level causal dependence introduced by a full-sequence
maximum and fixed ridge term, with the scope limited to the published
equations. No official code or experiment was reproduced; no KSKBL candidate,
core implementation, test, benchmark, or learning experiment was produced.
No originality certification is made. See P191 and
`ECHO_PRIOR_ART_CAUSALITY_AUDIT.md`.

## Initial-state sensitivity-kernel screen — 2026-12-05

The source review also inspected Graves's 2012 sequential-Jacobian diagnostic
and its distinction between sensitivity and contextual importance.

AI assistance was used to formalize an initial-state Jacobian feature for a
causal recurrent transition, prove the standard PSD Gram identity, and derive
an additive LTI counterexample in which the feature ignores all token values
at fixed sequence length. The screen checked official primary sources for
state-induced temporal kernels and recurrent parameter-gradient kernels, and
kept their mathematical objects distinct from the screened feature. The
direction was rejected before candidate registration; no global originality
claim is made. No code, data, figures, or experimental results were copied
or reproduced. No tests or experiments were run. Human review remains
pending. See `INITIAL_STATE_SENSITIVITY_KERNEL_SCREEN.md` and P188.

## Online RKHS prefix-learning boundary — 2026-12-05

AI assistance was used to derive the standard RKHS online gradient update
for causal prefix examples and inspect the official NIPS 2001 and NeurIPS
2006 papers plus the 2014 journal paper on budgeted kernel learning. The
analysis refines the existing P106 bounded-support screen; it does not open
a KSKBL candidate or claim complete-model equivalence. No code, data,
figures, tests, or experiments were copied or produced, and no tests or
experiments were run. Human review remains pending. See
ONLINE_RKHS_PREFIX_LEARNING_BOUNDARY.md and P187.

## Rolling fingerprint sequence-kernel screen — 2026-12-05

AI assistance was used to derive the finite-field collision-kernel PSD proof,
identify its polynomial-fingerprint and hash-kernel components, and conduct
a targeted comparison with sequence-kernel and random-string-feature
literature. The direction was rejected before K19 registration because no
distinct learner or capability was established. No code, data, figure,
test, experiment, or reported result was copied or reproduced. No code,
tests, or experiments were run. The search is not exhaustive and this is not
a global originality claim; human review remains pending. See
ROLLING_FINGERPRINT_SEQUENCE_KERNEL_SCREEN.md and P186.

## Predictive-relevance problem screen — 2026-12-05

AI assistance was used to inspect the official NIPS 1991 record and paper,
the author-hosted 1993 history-compression paper including Sections 3 and 5,
Schmidhuber's 1993 Habilitation Chapter 7 in the author's HTML edition, the
official NeurIPS 2025 paper on conditional distribution compression, and the
official NIPS 2007 record and full paper on RKHS conditional dependence.
Section 5 of the 1993 paper directly states the future-law noise criterion
and proposes reverse chunking with a two-predictor comparison to control an
upper-level memory update. Its Section 3 and the Habilitation chapter also
describe surprise-weighted history compression through a RAAM. The
Habilitation HTML's displayed \(\tau\) example conflicts with its monotonicity
statement; the consistent \(1-P_j\) example appears in the 1993 paper. The
discrepancy is recorded without silently correcting the Habilitation source.
The event-surprisal counterexample and
conditional future-law MMD notation and its zero-score conditional-
independence property are elementary mathematical analysis, not a new
theorem claim. No algorithm, source code, data, figure, or reported
experimental result was copied or independently reproduced. Historical
RAAM results are attributed to the source. No KSKBL candidate or
originality claim was generated. The direction remains a problem/prior-art
screen only. See
`PREDICTIVE_RELEVANCE_COMPRESSION_SCREEN.md` and P176–P178.

## Core-definition gate audit — 2026-12-05

AI assistance was used to cross-check `FOUNDATIONS.md`,
`KERNEL_OPERATIONALITY_GATE.md`, the whitepaper, and screened candidate
records against the requirement that the core be a Keyless sequence-kernel
mechanism. The audit found an ambiguity in the supplemental gate, which
listed a token kernel as an allowed domain without requiring a sequence-level
lift. The gate now distinguishes a token kernel component from a
positive-definite kernel on ordered prefixes or an explicit causal history
representation. It also requires the lifted kernel or feature operator to
change the causal computation and preserves the no-token-address-retrieval
test. This is a definition clarification, not a candidate, algorithm, or
originality claim. No external literature, code, tests, or experiments were
added or used in this audit. See `FOUNDATIONS.md`,
`KERNEL_OPERATIONALITY_GATE.md`, and P179.

## OHSVGP classification audit — 2026-12-05

AI assistance was used to compare the repository's kernel operationality
gate with Chen et al.'s official arXiv v4 full text and NeurIPS proceedings
record for OHSVGP. The source defines a GP covariance over process inputs,
uses time-varying HiPPO interdomain functionals of latent history, and
updates kernel cross-covariances and inducing covariances for online
posterior inference. The project records this as broad direct prior art for
kernel-dependent causal sequence memory by equation-level inference. The
paper does not define a pairwise Mercer kernel over observed complete
histories or an arbitrary observed-prefix feature lift; that distinction
does not remove the broad overlap and does not establish equivalence to a
deterministic neural KSKBL architecture. This is a scope audit, not a
candidate or originality certification. No code, data, or experiments were
added or run. Sources: <https://arxiv.org/abs/2502.08736> and the [official
NeurIPS 2025 proceedings record](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c402501846f9fe03e2cac015b3f0e6b1-Abstract-Conference.html).

## Adaptive kernel dictionary screen — 2026-12-05

AI assistance was used to inspect the publisher record and author-hosted full
text for Saide et al. (2015), “Nonlinear Adaptive Filtering Using
Kernel-Based Algorithms with Dictionary Adaptation.” The review checked the
instantaneous squared-error objective, center-gradient equation, coherence
constraint, and integration with KRLS, KAPA, and KNLMS (Eqs. 5–9). It
classifies the work as component-level prior art for adaptive kernel support
centers, while distinguishing it from K8's coordinate transport and K17's
RKHS projection transition. This is not a candidate or originality
certification. No code, source text, data, or figures were copied; no tests
or experiments were run. Sources: [publisher record](https://onlinelibrary.wiley.com/doi/10.1002/acs.2548)
and [author-hosted full paper](https://www.honeine.fr/paul/publi/15.sp.dictionary.pdf).

## Session record

On 2026-12-04, an AI coding assistant (Codex) supported this Phase 0 session.
The assistant:

- Read the repository research instructions and inspected the local environment.
- Searched public scholarly sources for sequence-modeling prior art.
- Helped derive and audit the K0 constant-decay diagnostic.
- Rechecked K0 against exponential smoothing, diagonal linear RNNs, kernel
  feature attention, the 2017 String Kernel NN, fast-weight memories, and
  input-dependent state spaces.
- Expanded the prior-art review to Recurrent Kernel Networks (2019) and the
  Kernel Ridge Attention preprint (2026), and added a candidate-admission gate.
- Screened additional recurrent kernel-machine, GP-LSTM, kernel-memory,
  temporal restricted-kernel, biological sequence-kernel, and fixed-point RNN
  literature; recorded exact subcase relations separately from broader overlap.
- Rechecked primary records for Lattice, OHSVGP, and MaRK, and reviewed the
  SelectLTI workshop paper record. Added their design-space implications and
  access limitations to the prior-art map.
- Expanded the primary-source review to Keyless Attention, Interdomain
  Attention, Contextual Priority Attention, and MemSizer. Recorded recurrence
  traps and candidate-specific prevention checks in research/PITFALLS.md.
  Documentation only was changed in this latest update; no tests were run.
- Derived and adversarially reviewed three K1 hypotheses based on finite-
  horizon predictive kernel embeddings, bounded-information predictive
  compression, and all-horizon predictive equivalence. The hypotheses were
  rejected against HSE-PSR, PSRNN, predictive rate-distortion, and causal-state
  prior art. Added an exact two-context closure counterexample, a local
  PyTorch diagnostic, five focused tests, and the KSKBL working definitions.
- Added a mathematical design-space note and a test for K0's exponential
  smoothing rescaling identity.
- Added equation-level regression tests for K0's restricted String Kernel NN
  and recurrent-kernel-machine subcases; these tests encode overlap, not
  originality.
- Drafted research records, the Phase 0 technical note, project style
  configuration, PyTorch diagnostic code, tests, and a synthetic experiment.
- Ran the full test suite (43 passed), checked Pyink formatting on eight
  Python files, ran Mypy on eight source files, and ran Pylint on kskbl, tests,
  and experiments (10.00/10). pip check reported no broken requirements.
  PyTorch emitted a warning because NumPy is absent from this CPU-only
  environment.
- After the K1 counterexample was added, reran the full suite (48 passed),
  checked Pyink on both new Python files, ran Pylint (10.00/10), and ran Mypy
  on nine source files with no issues. The K1 pytest run also emitted the
  missing-NumPy environment warning; no K1 benchmark or accelerator test ran.
- Continued the K1 research by deriving a fixed-horizon total-variation
  packing lower bound for finite-state predictive summaries and an exact
  point-mass minimax witness. Searched and inspected primary arXiv texts for
  Alvarez (2026), Feng and Meng (2026), and Song (2026), alongside older
  finite-state universal-prediction records. Rejected the generic bound as a
  novelty claim, added a small exact-arithmetic diagnostic and tests, and
  recorded source scope and access limits in the K2 audit. These recent
  preprints were not independently reproduced or peer-reviewed by the
  project.
- Ran the K2-focused tests (9 passed), the full test suite (57 passed), Pyink
  on the new Python files, Pylint with the repository as its source root, and
  Mypy on the source and test in separate namespace-package invocations.
  Recorded initial PATH and
  duplicate-module invocation failures as P21 and P22 in
  research/PITFALLS.md and corrected both command paths.
- Rechecked the K1 and K2 originality findings against the primary PMLR and
  NeurIPS records, full publisher texts for predictive information-bottleneck
  and neural PRD work, and primary arXiv texts for recent recursive-memory
  and finite-bit capacity results. Added a consolidated K1/K2 adjudication to
  research/ORIGINALITY.md and logged why all four hypotheses remain rejected
  as originality claims. Verified NumPy 2.5.2 in the global Python 3.14
  installation. The isolated project .venv contains PyTorch but lacks NumPy;
  the global interpreter has NumPy but lacks PyTorch.
- Installed NumPy 2.5.5 in the project .venv after confirming the global
  interpreter could not run the PyTorch tests. Updated the environment
  inventory and third-party notice without changing project dependencies.
  The full test suite then passed all 57 tests in 1.48 seconds with no NumPy
  warning.
- Reported only checks that actually ran in this environment.

The assistant is not a human author, investigator, or originality certifier.
All generated mathematical statements, citations, code, and result summaries
require verification by the project owner. No paper authorship or contribution
credit is assigned to the assistant.

## Disclosure limits

This record documents assistance in this development session. It does not
replace policy-specific disclosures required by a journal, preprint server,
conference, or institutional process. Check current submission rules before
any submission.

### Supplemental literature search: 2026-12-04

- Used web search to locate and inspect primary arXiv texts for Brodu and
  Crutchfield (RKHS ε-machines), Wang and Dai (predictive-state preservation),
  and Feng and Meng (recursive memory for prediction and generation). The
  findings were added to the K1/K2 prior-art and originality records.
- Search-result discovery is not a substitute for a systematic database
  search, exhaustive literature review, independent reproduction, or human
  academic review. The 2026 sources are treated as preprints unless their
  publication status is separately verified.

### K2 innovation recheck: 2026-12-05

- Rechecked the K2 proof against finite-state universal-prediction sources.
  Inspected Meron and Feder's author-affiliated metadata/abstract and Dar and
  Feder's arXiv full text. The mathematical classification follows directly
  from rewriting the proposition as a generic packing/covering bound.
- The exact fixed-horizon TV statement was not found in the targeted search.
  This absence is not treated as evidence of originality. Human review and a
  broader literature search remain open.
- Expanded the search to metric entropy/rate-distortion, approximate
  information states, HMM compression, probabilistic automata, and trace
  metrics. Recorded the mathematical differences; adjacent results were not
  labeled as exact equivalents to K2.

- Inspected primary sources for predictive rate-distortion, exact and
  approximate predictive-state representations, and approximate information
  states. K2 was classified as a close formulation-level relation to
  established predictive compression plus a generic packing bound, not as an
  original objective or algorithm. A follow-up equation check recorded that
  predictive rate-distortion conditions its reconstruction law on the code,
  while K2 permits a free decoder law. No code or test result was generated.
- Also inspected primary sources for exact finite-state epsilon-machine
  identifiability and state-budgeted weighted-automaton approximation.
  Recorded their finite-horizon/state-count relevance and the differences in
  exactness, model structure, and error metric from K2.

### K2 proof and diagnostic consistency audit: 2026-12-05

- Re-derived the point-mass minimax decoder radius from the finite-alphabet TV
  definition, then checked the balanced-partition formula and integer bit
  bound. Added an exhaustive assignment test for one through six laws. This
  test checks the combinatorial cluster-size term, not the analytic decoder
  optimization or the general packing theorem.
- Tightened the theorem's conditional-law, finite-epsilon, positive-integer,
  shared-decoder, and side-information assumptions. Added a recursive-closure
  corollary only under a uniform post-prefix guarantee, valid continuations,
  and identical decoder context.
- Ran the focused K2 test module: 15 passed in 0.04 seconds. Pyink reported
  both diagnostic Python files unchanged after formatting. No model was
  implemented or trained, and no experiment or originality certification
  resulted from these checks.

### K2 innovation adjudication: 2026-12-05

- Re-expressed the packing proposition as the generic relation between
  covering and packing numbers, and compared that relation with the cited
  predictive-law compression literature. The result is a domain-specific
  statement but has no new inequality or sequence-learning mechanism.
- Reopened the Marzen and Crutchfield primary full text. Corrected an earlier
  audit overstatement: it gives a general distortion between conditional
  future laws and an f-divergence result, but the inspected text does not
  explicitly name L1 or TV. TV's inclusion follows from representing it as
  an f-divergence on finite alphabets.
- Updated the K2 resource, prior-art, originality, similarity, and research
  log records. No new code, test, model, or experiment was produced. The
  conclusion remains scoped: no substantial KSKBL innovation is established;
  a targeted search cannot prove global absence of an exact statement.

### K3 ordered-pair investigation: 2026-12-05

- Derived and audited a causal antisymmetric ordered-pair diagnostic, then
  compared its tensor features with published sequentialized kernels.
- Added an isolated PyTorch reference and two focused tests; the initial run
  passed. K3 remains rejected as a novel core and requires human review.

- Follow-up audit checked the exact ordered-feature mapping, chunk closure,
  collision counterexamples and empty-input autograd. Four focused tests
  passed and Pyink check passed; no model or performance experiment ran.

- Assessed K3 component by component against ordered sequence kernels and
  signature concatenation. The documented result is a scoped novelty
  assessment, not certification. No tests or experiments ran in that pass.
- Recorded K3 failure controls P27–P29 and added P23–P29 to the candidate
  checklist; updated the historical Git-provenance note. No tests were run.

### Phase 0–6 continuation: recurrent kernel prior-art recheck, 2026-12-05

- Re-read the complete repository `AGENTS.md` and checked the candidate
  register, phase gate, and existing audit records.
- Used web search to inspect the PubMed abstract record for Fan and Song
  (2014) and publisher-indexed abstract/introduction excerpts for Fan et al.
  (2015). Assessed these as mechanism-level prior art only because the full
  papers and update equations were not inspected. No new candidate or core
  algorithm was generated.
- Updated the prior-art, similarity, design-space, pitfalls, phase-status,
  and research-log records. Ran the existing diagnostic suite: 67 passed in
  1.66 seconds on Python 3.14.7 and PyTorch 2.15.0+cpu under Windows 11; the
  run did not test an accepted KSKBL core. No model or learning experiment
  ran.
- Archived the research update in commit `d45a296`; no originality claim was
  made and human review remains outstanding.

### Phase 1 follow-up: multiple-feedback RFF prior art, 2026-12-05

- Used web search to inspect publisher-indexed excerpts for Zhao et al.
  (2024), including the delayed-output feature definition, random Fourier
  feature maps, concatenated readout, and normalized LMS update. Re-derived
  that update as normalized LMS over the concatenated finite features. The
  publisher page was inaccessible, so the full article and experiments were
  not reviewed or reproduced.
- Recorded this as direct prior art for the generic combination of multiple
  delayed output feedback, random kernel features, and normalized online
  adaptation. Did not claim equivalence to a general offline-trained neural
  sequence architecture and did not create a new candidate or implementation.
- Updated prior-art, similarity, design-space, phase-status, and research-log
  records; added P39 to research/PITFALLS.md. No tests were run because only
  documentation changed.

### Phase 1 follow-up: multi-state recurrent kernel prior art, 2026-12-05

- Screened the ScienceDirect publisher record for Zhao, Chen, and Li's
  MSRKGMC article (DOI 10.1016/j.sigpro.2026.110878).
- Recorded its abstract-level claims about multiple previous kernel-state
  feedback, generalized maximum correntropy, joint online adaptation, and
  Lyapunov convergence analysis. Marked the result as mechanism-level prior
  art because the full update equations were not available.
- Recorded the publisher's February 2027 issue date and the unavailable
  explicit online date; did not infer equation-level identity with KSKBL.
- Updated PRIOR_ART.md, SIMILARITY_AUDIT.md, DESIGN_SPACE.md, ORIGINALITY.md,
  PHASE_STATUS.md, and PITFALLS.md. No candidate, code, test, or experiment
  was created.
- Ran a targeted exact-title/PDF search for an open author copy. No open PDF
  appeared in those results; the third-party record exposed only the abstract
  and a paid delivery offer. Recorded this as limited evidence, not proof that
  no lawful open copy exists. Updated the access notes in PRIOR_ART.md,
  SIMILARITY_AUDIT.md, and RESEARCH_LOG.md.

### Phase 1 follow-up: adaptive kernel subspace prior art, 2026-12-05

- Screened Li and Príncipe's ScienceDirect record for KAPS (DOI
  10.1016/j.sigpro.2026.110552), including its indexed abstract and
  introduction.
- Recorded the described eigenfunction subspace, iSPEED rank-one eigenspace
  updates and coefficient transport, siSPEED novelty dictionary, and LMS/RLS
  filtering. Classified this as mechanism-level prior art, not equation-level
  equivalence to a full KSKBL sequence architecture.
- The full update equations and experiments were not accessed or reproduced.
  Updated PRIOR_ART.md, SIMILARITY_AUDIT.md, DESIGN_SPACE.md, ORIGINALITY.md,
  PHASE_STATUS.md, and PITFALLS.md. No candidate, code, or test was added.

### Phase 2–3 follow-up: K8 basis-transported kernel mean, 2026-12-05

- Derived a coordinate update from the requirement that a bounded RKHS
  statistic retain its meaning as the feature basis changes. The update
  reduces to recursive empirical kernel mean estimation plus projection.
- Derived the recursive ambient error identity, its residual-weighted
  cumulative bound, the oracle-reset one-step residual, and orthogonal-basis
  readout invariance. Corrected an initial conflation of oracle-reset and
  recursively deployed state errors. Checked permutation behavior and found
  a two-token reversal collision for the moment-derived basis.
- Compared with recursive kernel mean embedding and KAPS prior art. Rejected
  K8 before core implementation because its central rule is a standard recursion
  under a basis change, it fails general order sensitivity, and no unmet
  task-level gap was established.
- Added research/candidates/K8/DERIVATION.md and an isolated NumPy identity
  witness. Updated research review, provenance, status, and pitfalls records,
  including P43 for representation-created research problems and P44 for
  recursive-error accounting. No PyTorch core code, pytest suite, or learning
  experiment was added.

### Phase 2: fixed-state characteristicness boundary, 2026-12-05

- Used AI assistance to derive and check an application of characteristic
  kernel injectivity and Brouwer's invariance-of-domain theorem. The proof is
  explicitly classified as a design constraint, not original mathematics or
  an algorithm.
- Checked the argument against the project's P36 finite-rank universality
  result and P19 finite-bit prediction-risk discussion. Recorded the distinct
  assumptions and conclusions, limited scope, primary source links, and
  remaining Phase 3–6 blockers in research/FIXED_STATE_CHARACTERISTICNESS.md,
  research/PRIOR_ART.md, research/PITFALLS.md, research/PHASE_STATUS.md, and
  research/RESEARCH_LOG.md.
- No candidate, source code, test, benchmark, or experiment was created.
  Human review and a task-level research gap remain outstanding.
- A later adversarial search inspected Alvarez (2026), arXiv:2610.13881v1,
  including Lemma 11 and Appendix A.1. The similarity review was corrected to
  classify the fixed-state kernel argument as a specialization of an existing
  invariance-of-domain dimension-bound method, not as a new theoretical
  contribution. Updated the prior-art, similarity, phase, and research-log
  records; no algorithm or experiment was added.

### Phase 1 and Phase 7–8 gate review: adaptive forgetting, 2026-12-05

- Used web search to locate and inspect primary arXiv and publisher sources for
  NonSTOP, online spectral density estimation, and adaptive RKHS prediction.
- Independently derived the squared-weight normalization recurrence from the
  published taper definition and checked the paper's printed equation against
  that definition. Recorded the discrepancy as a source consistency note,
  without adopting the source mechanism or making claims about its experiments.
- Screened generic adaptive forgetting, expert switching, and adaptive kernel
  structure as standalone novelty claims. No candidate or code was generated.
- Reviewed Phase 7 and Phase 8 prerequisites in `AGENTS.md`. No performance or
  comparative experiment was run because no candidate passed Phase 3 or Phases
  4–6. Human review and a valid candidate remain outstanding.

### Phase 2–3 and Phase 7–8 gate review: K9 fractional-memory hypothesis, 2026-12-05

- Used AI assistance to derive the Laplace-mixture identity for a power-law
  lag response and to express a finite positive mixture as a diagonal
  recurrent state bank. The derivation is recorded as a rejected hypothesis,
  not as an original algorithm.
- Inspected the primary FRAC and RetNet arXiv full texts, the FRACTAL PMLR record,
  suRNN's primary arXiv full text, the ICLR PSM record, and How Linear
  Attention Remembers. Recorded the exact access limits and classified
  overlaps by component rather than claiming complete-architecture identity.
- Rejected K9 before core implementation because its central finite
  exponential fractional-memory mechanism, recurrent state-kernel
  construction, and scan schedule have established prior art. Added and ran
  only an isolated NumPy witness of the fixed-bank coordinate identity and a
  finite Gram matrix; no core, candidate test suite, profiling, or learning
  experiment was created.
- Reviewed P7/P8 prerequisites. With no candidate admitted through P3 and no
  validated core from P4–P6, the requested performance/comparison stages
  cannot be executed as KSKBL evaluations. Recorded the blocked gate without
  turning it into a performance claim.

### Phase 1–3 screening and K10 rejection: 2026-12-05

- Used AI assistance to formalize an itemwise query-free weighted-pooling
  problem, derive its stable sufficient-statistic recurrence and chunk merge,
  and analyze its order and kernel properties.
- Inspected primary sources: the official AAAI 2018 proceedings PDF and
  record for Long et al.; the author-hosted published PDF for Liu et al.'s
  DuKA; official arXiv v2 texts for online softmax and FlashAttention; and
  official arXiv v3 for Gao and Xu's Keyless Attention, including the
  conditional single-head and multi-head logit-equivalence theorems.
- Rejected K10 because its core is established query-free weighted pooling
  with online-softmax accumulation, its terminal itemwise form is
  permutation-invariant, and no kernel-dependent learning rule was defined.
  Added one isolated NumPy identity witness; no KSKBL core, learning run,
  profiling experiment, or comparative benchmark was added.
- Recorded the terminology distinction, equation scope, access details, and
  failure controls in the candidate, prior-art, similarity, phase, and
  provenance files. The review is AI-assisted and does not certify global
  originality; human review remains pending.

### Phase 1–3: continuation-sufficient memory and kernel attention, 2026-12-05

- Used AI assistance to inspect and compare the relevant primary text of
  Alvarez's *Prediction Is Not a Sufficient Memory State* (arXiv:2610.13881v1)
  against K2's TV-packing bound, the fixed-state characteristicness note,
  K10's query-free pooling, and the KSKBL Keyless criterion.
- Recorded the paper's theorem scopes for exact ridge continuation state,
  finite-bit one-update ridge prediction, and kernel-attention sufficient
  statistics. Classified its kernel-attention operator as query-to-token-key
  retrieval and did not adopt it as a KSKBL mechanism.
- Updated the prior-art, similarity, foundation, K2, phase, README, research
  log, and pitfall records. No candidate formula, code, test, benchmark, or
  experiment was created. The preprint was not independently reproduced and
  human originality review remains pending.

### Phase 1–3: recurrent decayed signature-feature screen, 2026-12-05

- Used AI assistance to search official proceedings and inspect the PMLR
  record, full-text equations, and arXiv HTML for Tóth et al.'s AISTATS 2025
  RFDSF work. Inspected the random Fourier signature feature definition,
  decayed feature equation, level-wise recurrence, variational GP setup,
  objective, and stated complexity.
- Read the authors' public implementation at
  `tgcsaba/rs3gp/src/_s3gp_model/_feature.py` without copying or running it.
  Confirmed that `raw_decay` is trainable and constrained to `[0, 1]`; the
  main-text variational factorization does not include a posterior for decay.
- Treated this as a prior-art boundary against a generic adaptive-decayed
  signature feature candidate. The same state definition and recurrence are
  substantially equivalent at the core-operator level; the paper's full
  Bayesian learner is not claimed equivalent to every KSKBL architecture.
  No code or experiments were independently reproduced.
- Updated the prior-art, foundations, design-space, similarity, phase, and
  pitfall records. No new candidate, code, test, training run, or benchmark
  was created. Human review remains pending.

### Phase 1: recurrent kernel sequence-model screen, 2026-12-05

- Used AI assistance to locate and inspect Liang et al.'s official NeurIPS
  2019 proceedings record and full paper PDF. Read the recurrent-kernel
  construction, memory-cell equations, Mercer-kernel condition, feedback and
  gated variants, and the reported Penn Treebank and WikiText-2 evaluation.
- Classified the RKM as direct prior art for keyless recurrent kernel
  sequence learning under this repository's operational Keyless definition.
  This is an inference from the paper's equations and the project's
  definition, not terminology claimed by the paper. The screen does not
  establish complete-model equivalence to an unspecified KSKBL architecture.
- Updated the prior-art, similarity, foundations/design-space, phase,
  originality, pitfall, and research-log records. No candidate, code, test,
  benchmark, or experiment was produced; the paper's experiments were not
  reproduced. Human review remains pending.

### Phase 1–2: prefix-scan and recurrent-kernel screen, 2026-12-05

- Used AI assistance to inspect the official ICLR 2026 proceedings record
  and full paper for Prefix-Scannable Models (PSMs), including the PSM
  definition, associative affine scan, non-associative fixed-tree semantics,
  binary-counter streaming algorithm, theorem, and stated complexities.
- Compared those results with the equation and sequential-computation note
  in Liang et al.'s NeurIPS 2019 recurrent-kernel paper. Classified PSMs as
  prior art for generic parallel scans and tree aggregation, not as a
  positive-definite kernel mechanism or proof of full RKM/KSKBL equivalence.
- Independently calculated a small non-associativity witness to show why a
  fixed-tree result need not equal a left fold. The witness is not a kernel,
  algorithm candidate, or experiment.
- Added `PREFIX_SCAN_SCREEN.md` and updated the prior-art, design-space,
  similarity, phase, pitfall, and research-log records. No candidate,
  repository implementation or test, benchmark, or model experiment was
  produced. Human review remains pending.
- A separate operation-count audit identified that the displayed online
  pseudocode folds the occupied roots for every emitted prefix. Derived a
  cached-prefix update with `O(log R)` storage and at most one additional
  aggregation per insertion, where `R` is the number of chunks. The standalone
  diagnostic at `research/diagnostics/psm_prefix_cache_audit.py`
  matched exact parenthesized outputs against a static Blelloch tree through
  512 chunks; it is not a benchmark. A bit-gap count bounds root-level
  inspections by `O(R)` across `R` prefixes under unit-cost array-slot access.
  This is an accounting caveat, not a refutation of the paper's result. No
  KSKBL implementation or model test was added.

### Phase 1–3: finite-group state and kernel screen, 2026-12-05

- Used AI assistance to formulate a group-valued state hypothesis from
  associativity and order preservation, then screen it against primary
  sources. Inspected the official ICML 2026 PMLR record/abstract for
  cumulative finite-group sequence composition and the NeurIPS 2008 paper
  *Characteristic Kernels on Groups and Semigroups* for group positive-
  definite kernels.
- Proved directly that a PSD kernel pulled back through the cumulative
  product map is PSD. Derived the fiber-collision counterexample in \(S_3\)
  and compared the update with the known recurrent and parallel composition
  task. The ICML paper's linked PDF was inaccessible; no equation-level
  complete-model equivalence is claimed.
- Rejected K12 before implementation because its state update is known, the
  kernel is generic pullback machinery, and no separate objective or task
  capability was established. Added the candidate record, prior-art and
  similarity analysis, provenance, pitfall, phase status, and research log.
  No code, test, model training, or experiment was produced. Human review
  remains pending.

### Phase 1–2: infinite-memory logistic prediction screen, 2026-12-05

- Used AI assistance to inspect Aggarwal's official arXiv v3 HTML and
  abstract, including the bounded-lag-coefficient source class, minimax
  cumulative excess log-loss, active-lag threshold, ONS update, and
  real-arithmetic storage accounting.
- Derived the monotone-in-horizon active-set fact for each fixed positive
  lag and checked the asymptotic active scales stated for nonincreasing
  exponential and polynomial envelopes. Distinguished online parameter and
  covariance state from the input buffer and from a neural history state.
- Classified the paper as direct task-level prior art, not as a Mercer-kernel
  sequence mechanism or a complete KSKBL architecture. No K13 candidate was
  proposed; no code, tests, model training, or experiments were produced.
  Updated the prior-art, similarity, design-space, pitfall, phase, and
  research-log records. Human review remains pending.

### Phase 1–2: approximate Bayesian online prediction screen, 2026-12-05

- Used AI assistance to inspect Ohn's official arXiv v1 HTML for the
  predictive-regret approximation theorem, Section 4's truncated
  exponential-family posterior, and Section 5's sparse variational GP.
- Checked the model distinctions: the exponential-family example uses
  i.i.d. category contexts and coordinate sufficient statistics; the GP
  example uses pointwise random-design regression and spectral inducing
  features. Both terminal posterior states depend on commutative sample
  aggregates rather than token-history order.
- Recorded the sublinear `O(m)` memory with horizon-growing rank in Section
  4 and the `O(J^2)` covariance update with horizon-growing inducing rank in
  Section 5. Classified these as online-prediction and sparse-kernel prior
  art, not full KSKBL sequence-model equivalence. No candidate, code, test,
  training, or experiment was added; human review remains pending.

### Phase 2: predictive sufficiency boundary, 2026-12-05

- Used AI assistance to derive the finite-alphabet conditional log-loss
  identity for a deterministic state compression and a specified future
  block, and to distinguish almost-sure sufficiency from pairwise statements
  over arbitrary continuous-history fibers.
- Inspected Gneiting and Raftery's authors' PDF for strictly proper scoring
  rule and divergence background, and the official NeurIPS PSR paper for its
  sufficient-future-test definition. The RKHS causal-state primary-source
  review is recorded in the existing audit. The two-step separator example
  is an elementary constructed counterexample, not an experiment.
- Classified the result as an established decision-theoretic constraint,
  not an original theorem. No candidate, code, test, training, or empirical
  result was created. Adversarial review corrected an overbroad draft claim:
  exact one-step sufficiency at every reachable prefix plus exact update
  closure implies all finite-horizon sufficiency. Human review remains
  pending.

### Phase 1: path-kernel scores and prequential sequence training, 2026-12-05

- Used AI assistance to inspect the official arXiv HTML for Bonnier and
  Oberhauser's path-space scoring rules and signature features, the official
  JMLR PDF for Pacchiardi et al.'s prequential objective and kernel-score
  estimator, and Dodson and Dutta's arXiv v2 full text for signature-kernel
  path-score and sliding-window multi-step training equations.
- Classified the overlap as objective/path-kernel component prior art. The
  reviewed weather U-Net is not a fixed-size recurrent kernel-state update;
  no complete-model equivalence or originality claim was made. Results were
  not reproduced, and no candidate or code was generated. Human review is
  pending.

### Phase 2: strict-score equivalence and path-score cost, 2026-12-05

- Used AI assistance to derive that zero excess state-compression risk under
  any strictly proper score is equivalent to preserving the target
  conditional law; characteristic kernel scores share the same exact
  predictive quotient, while non-characteristic kernels may collapse laws.
- Counted ensemble terms in the inspected signature-kernel path objective
  and separated per-kernel solver complexity from generator/backward costs.
  Added P71. This is a standard consequence and source-specific accounting,
  not a new theorem or a measured KSKBL result. No candidate, code, test, or
  experiment was created. Human review remains pending.

### Phase 1: predictive-state and compression prior-art screen, 2026-12-05

- Used AI assistance to inspect the primary PMLR record and author-hosted
  full paper for HSE-PSR, including its conditional predictive-state
  operator, action/outcome update using kernel Bayes' rule, and
  Gram-matrix state weights over training histories.
- Inspected Hahn and Futrell's primary full text for NPRD's
  `I(Z; future) - λ I(past; Z)` objective, finite-context setup, and
  recurrent encoder/decoder equations. This confirms established overlap
  with the objective already rejected for K1-B.
- Classified the HSE-PSR relation as mechanism-level prior art and NPRD as
  objective-level prior art; neither was declared fully equivalent to a
  general KSKBL architecture. No code, tests, training, or experiments were
  added. No candidate status changed. Human review remains pending.

### Phase 1–3: restricted K1-A/HSE-PSR state mapping, 2026-12-05

- Used AI assistance to specialize HSE-PSR Eq. 17 to a singleton action with
  constant feature one and a matching finite future-test feature map.
  Under population conditional operators, direct operator evaluation gives
  K1-A's conditional kernel mean embedding.
- Rewrote K1-B's objective using the `Z-H-F` Markov condition to show that
  it equals NPRD's finite-block predictive information-bottleneck objective
  up to the constant `I(H; F)`. This is objective-level, not full-model,
  equivalence.
- Classified this as exact restricted representation-level equivalence, not
  full-algorithm equivalence; the HSE-PSR test-extension and Kernel Bayes'
  Rule update are not defined by K1-A. Added P73 to document the comparison
  scope. No candidate, code, test, or experiment was created. Human review
  remains pending.

### Phase 0–3: kernel-core admission audit, 2026-12-05

- Used AI assistance to inspect the project foundation against the explicit
  requirement that KSKBL's core computation be a Keyless Sequence Kernel
  mechanism. Found that one checklist item could admit a kernel used only in
  a training objective, despite the separate causal-state-computation gate.
- Clarified that a valid positive-definite kernel or equivalent feature map
  must determine or materially alter inference-time causal state formation,
  transition, or prediction readout. A loss-only kernel is auxiliary. Updated
  `FOUNDATIONS.md`, the predictive-sufficiency and prequential-score screens,
  and P69. No candidate, code, tests, or experiment was added. Human review
  remains pending.

### Phase 1–2: Spectral Mean Flows prior-art screen, 2026-12-05

- Used AI assistance to inspect the official NeurIPS 2025 full paper and the
  arXiv v1 HTML appendix for the sequence-product kernel, tensor-product mean
  embedding, HMM transition-operator spectral factorization, tensor-network
  contraction, flow-matching objective, and stated conditioning limitation.
- Classified the work as strong adjacent prior art for global sequence-kernel
  generation, while limiting the comparison to the published whole-sequence
  parameterization and inference procedure. Recorded that a joint law may
  yield conditional distributions without thereby specifying a fixed-size
  online state.
- Added a binary copy-process example that instantiates K2's existing
  finite-state packing argument. This is not a new theorem, candidate, or
  originality claim. No code, tests, or experiments were added or run; the
  paper's reported experiments were not reproduced. Human review remains
  pending.
- Primary sources: [NeurIPS proceedings paper](https://proceedings.neurips.cc/paper_files/paper/2025/file/c03b51b0d53f9d664572ddd37a876610-Paper-Conference.pdf)
  and [arXiv v1](https://arxiv.org/html/2510.15366).

### Phase 1: memory-bounded online kernel selection screen, 2026-12-05

- Used AI assistance to inspect Li and Liao's full arXiv text for the online
  kernel-selection setup, supervised-example buffer representation, adaptive
  sampling and removal framework, main regret theorem statements, and
  experimental methodology.
- Classified it as direct prior art for memory-bounded online kernel
  selection, not a recurrent sequence-state mechanism. Checked the distinction
  between abstract memory quanta and actual bytes or recurrent state, and
  between support-example retrieval and a learned prefix update.
- No candidate, code, tests, benchmark reproduction, or training experiment
  was created. Reported results were not reproduced; human review remains
  pending.
- Primary sources: [arXiv:2407.00916](https://arxiv.org/abs/2407.00916)
  and [the journal DOI](https://doi.org/10.1007/s11390-024-2896-z).

### Phase 1–2: selective SSM rough-path screen, 2026-12-05

- Used AI assistance to inspect the official NeurIPS 2024 full paper's Linear
  CDE equations, Theorems 4.1–4.3, Corollary 4.4, Proposition 4.5, signature
  expansion, and experiment setup.
- Independently checked the finite-rank PSD identity for the kernel induced by
  a fixed CDE state feature. This is a standard feature-map derivation, not a
  claim that the source proposes a new sequence kernel.
- Derived the general Gram-factorization consequence for any finite-state
  prefix map and documented a project-specific gate against treating a
  post-hoc state kernel as an operative kernel computation.
- Classified the paper as strong component-level prior art for gated,
  keyless causal path features and fixed-state linear readouts. No complete
  model equivalence or KSKBL originality result was asserted.
- No candidate, code, tests, experiment, or reproduced paper result was
  created. Human review remains pending.
- Primary sources: [official NeurIPS proceedings paper](https://proceedings.neurips.cc/paper_files/paper/2024/file/e6231c5f46598cfd09ff1970524e0436-Paper-Conference.pdf)
  and [proceedings record](https://proceedings.neurips.cc/paper_files/paper/2024/hash/e6231c5f46598cfd09ff1970524e0436-Abstract-Conference.html).

### Phase 1–2: kernel occupation readout prior-art screen, 2026-12-05

- Used AI-assisted web search to locate the official J-STAGE proceedings record
  and inspect the full four-page conference paper by Inui et al.
- Independently derived the trajectory occupation-kernel equation and the
  exact permutation-invariance consequence of the empirical KME. Operation
  counts were derived from the published finite RFF formula; they are not
  measured performance results.
- Classified the paper as prior art for kernel embeddings of recurrent
  trajectories and sequence-classification readouts. No complete-model
  equivalence or KSKBL originality result was asserted.
- No candidate, code, test, experiment, or reproduction of the reported
  results was created. Human review remains pending.
- Primary sources: [official J-STAGE paper](https://doi.org/10.11517/pjsai.JSAI2026.0_4M4GS2e03)
  and [full proceedings PDF](https://www.jstage.jst.go.jp/article/pjsai/JSAI2026/0/JSAI2026_4M4GS2e03/_pdf/-char/ja).

### Phase 1–2: K-prop temporal-filter terminology screen, 2026-12-05

- Used AI-assisted source discovery, then inspected the complete arXiv
  HTML/PDF and the official NeurIPS 2026 downloads listing for Liu et al.'s
  K-prop.
- Independently checked that the paper's causal exponential impulse
  response, interpreted as a lag function, is asymmetric and therefore is
  not itself a real Mercer kernel. This does not rule out other symmetric
  kernels constructed from a filter.
- Classified K-prop as adjacent prior art for online gradient propagation
  through temporal filters, not as a KSKBL kernel-based sequence operator.
- No candidate, code, test, experiment, or reproduction of the reported
  results was created. Human originality review remains pending.
- Primary sources: [arXiv paper](https://arxiv.org/abs/2611.12530) and
  [official NeurIPS 2026 downloads](https://nips.cc/Downloads/2026).

### Phase 1–2: kVNN polynomial-kernel Volterra screen, 2026-12-05

- Used AI-assisted source discovery, inspected the complete arXiv HTML for
  Yun et al.'s KVNN paper, and checked the official NeurIPS 2026 downloads
  listing for the conference title.
- Independently compared the polynomial-kernel atom expansion with the
  project's kernel-core and sequence-state requirements. The local
  higher-order operator is direct component prior art; the full image/video
  convolutional architecture is not a causal next-token model.
- No KSKBL candidate, code, test, experiment, or reproduced paper result was
  created. Human originality review remains pending.
- Primary sources: [arXiv paper](https://arxiv.org/abs/2604.15141) and
  [official NeurIPS 2026 downloads](https://nips.cc/Downloads/2026).

### Phase 1–2: EWS and Volterra-signature screening, 2026-12-05

- Used AI-assisted source discovery, then inspected the primary arXiv HTML
  for EWS v3 and Volterra signature v2.
- Independently derived the finite-truncation PSD kernel induced by the EWS
  feature map and compared the two sources' level-wise weight anchors. The
  result identifies mechanism-family overlap and exact level-one versus
  higher-level distinctions; it does not establish full-model equivalence or
  KSKBL originality.
- Added equation-level audit records and cross-references. K0–K13 remain
  rejected; no new candidate, code, test, experiment, or reproduction was
  created. Human review remains pending.
- Primary sources: [EWS](https://arxiv.org/abs/2603.19198) and
  [Volterra signature](https://arxiv.org/abs/2603.04525).

### Phase 1–2: kernel state-space sequence-model screen, 2026-12-05

- Used search to locate primary sources, then inspected the full author-hosted
  2014 ICME and 2017 IEEE TCSVT KSS papers and their defining equations.
- Compared the RKHS observation model, finite latent dynamics, online fitting,
  parity-space residual, and Binet–Cauchy model kernel with the KSKBL gates.
  This is direct family-level prior art, not a complete-model equivalence or
  originality certification.
- No KSKBL candidate, implementation, test, experiment, or source result was
  reproduced. K0–K13 remain rejected; human review remains pending.
- Primary sources: [2014 conference DOI](https://doi.org/10.1109/ICME.2014.6890330),
  [2017 journal DOI](https://doi.org/10.1109/TCSVT.2016.2606998), and the
  cited antecedent [Chan and Vasconcelos (2005)](https://doi.org/10.1109/CVPR.2005.279).

### Phase 1–2: discrete history operator screen, 2026-12-05

- Used search to locate the recent preprint, then inspected the complete
  primary arXiv text for exact closure, minimum state augmentation, Meixner
  realization, and conditioning statements.
- Independently checked the linear kernel-inclusion condition and the
  invertible scaling between the order-one Meixner recurrence and K0.
- No KSKBL candidate was created. One isolated test checks only that
  algebraic identity; no KSKBL learning experiment or performance claim was
  made. Human review remains pending.
- Primary source: [arXiv:2611.07396](https://arxiv.org/abs/2611.07396).

### Phase 1: weighted-automata sequence-kernel screen, 2026-12-05

- Used web search to identify the 2017 conference paper and 2021 journal
  follow-up; inspected both official publisher records and abstracts.
- Recorded only claims visible in the abstract: subsequence features
  represented with weighted automata, pairwise kernel evaluation through
  automata intersection, and a reported sequence-multiset extension.
- The complete papers were unavailable. A public pre-proof preview contained
  corrupted placeholder text. I did not infer positive-definiteness
  assumptions, streaming state bounds, or exact complexity from abstracts.
- Added an access-limited prior-art screen and P96. No candidate, code, test,
  experiment, or originality claim was created.
- Primary sources: [2017 ACM proceedings](https://doi.org/10.1145/3055635.3056637)
  and [2021 journal article](https://doi.org/10.1016/j.knosys.2020.106654).

### Phase 1–2: finite-rank prefix-kernel closure constraint, 2026-12-05

- Derived and proved the affine append-closure criterion for a finite-rank
  PSD prefix feature using dependency preservation in the lifted feature
  span. This is a scoped elementary argument, not an originality claim.
- Inspected the official Sp2Learn PMLR PDF for weighted automata as linear
  representations and the Hankel-rank transition construction. Compared the
  result against K5, DHO, and the access-limited weighted-automata
  sequence-kernel screen.
- Checked the limitation with the exact rank-two count feature: it is PSD and
  append-updatable but identifies `AB` and `BA`, precluding different
  state-only predictions at those histories.
- Added the constraint note and documentation cross-references. No candidate,
  code, test, experiment, or originality claim was created. Human review
  remains pending; Phases 4–6 remain incomplete.
- Primary source inspected: [Sp2Learn
  (PMLR)](https://proceedings.mlr.press/v57/arrivault16.html).


### Phase 1: Kernel Dynamical Modeling prior-art screen, 2026-12-05

- Used search to identify the NIPS 2003 paper, then inspected its complete
  official PDF, including the RKHS transition, maximum-likelihood estimator,
  finite-sample subspace construction, preimage SVR, and reported experiments.
- Classified it as direct family-level prior art for keyless causal prediction
  with an operative kernel feature state. Kept the conclusion scoped: the
  fixed-delay/vector domain and finite-sample basis do not establish complete
  equivalence to a general fixed-width KSKBL architecture.
- Added a source screen, P98, and project-document cross-references. No
  candidate, implementation, test, reproduction, or originality claim was
  created. Human review remains pending; Phases 4–6 remain incomplete.
- Primary sources: [official NIPS record](https://papers.nips.cc/paper_files/paper/2003/hash/8d09e4b85c783cbc30c9b8ae175f2d33-Abstract.html),
  [full paper](https://proceedings.neurips.cc/paper_files/paper/2003/file/8d09e4b85c783cbc30c9b8ae175f2d33-Paper.pdf).


### Phase 1: Kernel Kalman Filter prior-art screen, 2026-12-05

- Used search to locate the official GRETSI proceedings record and inspected
  the complete 2003 paper by Ralaivola and d'Alché-Buc. Compared its
  Mercer-feature state-space model, Kalman innovation equations, finite-span
  basis, and kernel Gram computations with K11.
- Classified the result as direct mechanism-family prior art for
  kernel-feature state filtering. Kept the task boundary explicit: the paper
  studies latent-state filtering and smoothing, not a general neural token
  predictor. No universal Keyless label or full-model equivalence was
  inferred.
- Added a scoped source screen and cross-references; corrected the chronology
  relative to the 2019 Kernel Kalman Rule. No candidate, implementation,
  test, experiment, or originality claim was created. Human review remains
  pending; Phases 4–6 remain incomplete.
- Primary sources: [official GRETSI record](https://www.gretsi.fr/archives/colloque/2003),
  [full paper](https://www.gretsi.fr/data/colloque/pdf/2003_001-0405_13730.pdf).


### Phase 1: Kernel Analog Forecasting prior-art screen, 2026-12-05

- Inspected the full arXiv preprint and journal metadata for Gilani,
  Giannakis, and Harlim's kernel-based non-Markovian time-series prediction.
  Checked the conditional-expectation regression, delay covariates, Nyström
  estimator, kernel smoother, and reported computational-cost boundary.
- Recorded it as prior art for kernel-based prediction from temporal
  covariates. Distinguished sample/eigenfunction-based regression over fixed
  delay windows from a learned recurrent prefix state. No Keyless status was
  inferred without a concrete storage and addressing contract.
- Added a source screen, P100, and cross-references. No candidate,
  implementation, test, or experiment was created. Human review remains
  pending; Phases 4–6 remain incomplete.
- Sources: [journal record](https://doi.org/10.1016/j.physd.2020.132829),
  [authors' full preprint](https://arxiv.org/abs/2007.04286).


### Phase 1: Streaming Kernel Analog Forecasting screen, 2026-12-05

- Inspected the SIAM article record, arXiv preprint, and complete
  author-hosted draft for Giannakis, Henriksen, Tropp, and Ward (2023).
  Compared the random Fourier feature map, covariance sufficient statistics,
  randomized Nyström step, forecast equation, storage boundary, and the
  reported one-pass/two-pass implementation distinction.
- Classified it as strong prior art for finite-feature kernel forecasting
  with streaming training statistics and forecast cost independent of sample
  count when approximation dimensions are fixed. Kept the scope explicit:
  the kernel acts on current covariate/state vectors, not arbitrary token
  prefixes. No full-model equivalence or originality conclusion was inferred.
- Added a source screen and project cross-references. No candidate,
  implementation, test, benchmark, or experiment was created. Human review
  remains pending; Phases 4–6 remain incomplete.
- Sources: [official SIAM record](https://doi.org/10.1137/21M144983X),
  [arXiv preprint and full manuscript](https://arxiv.org/abs/2109.09703).


### Phase 1: SPARE recurrent-state compression screen, 2026-12-05

- Inspected the full arXiv v3 PDF, including its state-PCA construction,
  rank allocation, Gated DeltaNet and Mamba-2 projected recurrences,
  conditional subspace exactness, implementation, and evaluation sections.
- Classified SPARE as direct prior art for low-rank fixed-subspace recurrent
  state compression. The Mamba-2 branch meets the project's no-token-address
  criterion, but the method does not define a kernel on sequence histories or
  a kernel-based learning objective. Its reported experiments were not
  reproduced.
- Added a source screen, P102, and cross-references. No candidate,
  implementation, test, or experiment was created. Human review remains
  pending; Phases 4–6 remain incomplete.
- Source: [arXiv:2611.07552v3, full PDF](https://arxiv.org/pdf/2611.07552v3).

### Phase 1: recurrent state-rank and compression screen, 2026-12-05

AI-assisted primary-source review covered ten works on state-rank theory,
pruning, subspace reduction, rank allocation, online recurrent-state
compression, balanced model reduction, finite-time H2 reduction, Hankel-spectrum training
regularization, and layer-adaptive pruning. Sakamoto and Sato's deep-SSM
preprint adds a deterministic finite-horizon, layer-weighted output-error
bound. It is not a minimax prediction-risk result, and its proof was not fully
audited here. The review records scoped similarities and limitations; it does
not assert a KSKBL originality result. No candidate, source code, test,
benchmark, or experimental result was generated. Human review remains
pending. See RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md.

### Phase 2–3: K14 predictive-law quotient kernel, 2026-12-05

Codex assisted with the problem framing, direct-sum cylinder feature
derivation, positive-definiteness argument, conditioning-and-shift update,
finite-horizon parity counterexample, complexity analysis, primary-source
search, MMD identity decomposition, and adversarial comparison with kernel
ε-machines and HSE-PSRs. The assistant also drafted the candidate record and
its cross-references. The
claims were checked against the displayed definitions and the cited primary
records; this is AI-assisted research documentation, not independent human
verification or an originality certification. The exact cylinder kernel is
not claimed to equal the empirical kernels of the KEM or HSE-PSR methods, and
complete-model equivalence is not claimed. A later targeted search found an
exact formula-level match for the base weighted shared-prefix kernel in
Hamzi and Hutter (2026, Eq. 16); this is recorded as component overlap only.

No source code, test, benchmark, training run, or experiment was created or
executed for K14. The candidate was rejected before implementation because
its base kernel has exact component-level prior art, its predictive-state
semantics and update mechanism have substantive prior-art overlap, and the
exact feature is infinite-dimensional without a proved finite-state
approximation. Human review remains pending. Sources: [KEM preprint](https://arxiv.org/abs/2011.14821),
[HSE-PSR proceedings](https://proceedings.mlr.press/r11/boots13a.html),
[Hamzi and Hutter (2026)](https://www.mdpi.com/1099-4300/28/9/1005),
[Gretton et al. (2012)](https://jmlr.org/papers/v13/gretton12a.html), and
[Schoenberg (1938)](https://doi.org/10.1090/S0002-9947-1938-1501980-0).

### Phase 1: bounded-memory online kernel classifier screen, 2026-12-05

Codex inspected the Projectron/Projectron++ ICML paper and the official AAAI
2024 Ahpatron paper, compared their support-function updates and memory
policies, and drafted the source screen and cross-references. The review
classifies these methods as adjacent prior art for bounded-memory kernel
hypothesis learning. It does not claim complete-model equivalence to a KSKBL
sequence learner. The key distinction recorded is that replacing supervised
examples with token prefixes retains support-history similarity retrieval
instead of defining a recurrent keyless state update. No candidate, code,
test, benchmark, training run, or experiment was created. Reported results
were not reproduced. Human review remains pending. See
`BOUNDED_MEMORY_ONLINE_KERNEL_SCREEN.md` and P106 in `PITFALLS.md`.

### Phase 1: TKRNN temporal-filter screen, 2026-12-05

Codex inspected the full Sutskever–Hinton TKRNN manuscript and derived the
recursive leaky-trace form of its exponential all-past weighting. The review
distinguishes this causal temporal filter from a Mercer kernel: its
two-time causal lag function is asymmetric. The source establishes relevant
fixed-state temporal-filter prior art, not complete-model equivalence to a
KSKBL candidate. Codex drafted the screen and cross-references and clarified
K0's lag-response terminology. No candidate, code, test, benchmark, or
experiment was created. The reported serial-recall result was not reproduced.
Human review remains pending. See `TKRNN_PRIOR_ART_SCREEN.md` and P107 in
`PITFALLS.md`.

## 2026-12-05 — Finite-bit copy baseline and KRA assumption audit

Codex and parallel review agents examined a finite-state copy protocol and
the earlier KRA Gaussian verification. Codex recorded a conditional-entropy
lower bound and its explicit power-of-two construction as a standard resource
baseline, with public-clock, feedback, and no-leakage assumptions. A separate
review identified missing Gaussian, independence, fixed-design, and initial
state conditions in the KRA derivation; the artifact was corrected and P117
records the failure. No code or experiment was created or run, and no
candidate or originality claim follows. See `FINITE_BIT_COPY_RISK.md` and
`KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`.

## 2026-12-05 research disclosure — HiPPO Functional Memory

Codex inspected the official arXiv HTML for Guo and Feng's
arXiv:2611.28465, summarized the feature, Gram, write, and coordinate-read
equations, and compared the full encoder with the repository's operational
Keyless definition. The support-dependent normalization was checked
algebraically for its effect on prior feature coordinates. This was a
targeted prior-art screen, not a complete literature review, novelty
certification, implementation, or reproduced experiment. No code, data,
figures, or source text were copied. Human review remains pending.

The follow-up equation audit inspected Chen et al.'s OHSVGP equations for
HiPPO-induced interdomain cross-covariance and inducing-covariance
evolution. It identified an ambiguous row/column convention in the printed
cross-covariance equation and records a dimensionally consistent
column-vector interpretation rather than copying it unexamined. An
equation-level application of the repository criteria classifies OHSVGP's
time-series setting as broad keyless sequence-kernel-learning prior art,
while preserving the distinction between its probabilistic GP model and
the target neural architecture. Source-reported stability findings were
not reproduced and are not treated as KSKBL evidence. A direct Gaussian
conditioning derivation also found apparent missing inverse factors in the
Appendix E transport pseudocode; the project records the discrepancy without
assuming whether it is a typesetting error or an implementation defect.

## 2026-12-05 — finite-horizon predictive-law dimension check

Codex derived a scoped state-dimension lower bound for the full simplex of
future laws over a finite alphabet. A continuous exact encoder must be
injective; restricting to the simplex interior and applying invariance of
domain gives \(H\geq q^m-1\) coordinates for all length-m laws over q
symbols. The review distinguishes this universal law-class requirement from
restricted processes, approximate prediction, and recursive closure. It also
corrects the interpretation of K14's raw cylinder feature count: shorter
prefix blocks are marginals of the length-m law and are linearly dependent.
The result is a standard theorem application close to prior dimension
arguments, not a KSKBL innovation. Codex also derived the scalar-kernel tail
bound \(0\leq K_{\gamma,m}-K_\gamma\leq\gamma2^{1-m}\). It does not imply a
prediction-risk or recurrence guarantee. No code, tests, or experiments were
run. Human review remains pending. See `candidates/K14/DERIVATION.md`,
`FIXED_STATE_CHARACTERISTICNESS.md`, and P113–P114 in `PITFALLS.md`.

## Phase 1–2 follow-up: KRA and associative-filter prior art, 2026-12-05

Codex re-opened the primary arXiv HTML for Kernel Ridge Attention and checked
its learned Fourier features, OU prediction, recursive ridge equations,
exact dual kernel-regression identity, Riccati and affine block maps,
complexity, and reported experiment metadata. The review separates KRA's
fixed-size primal storage from its query-to-historical-key dual function and
applies the repository's function-level Keyless rule. It also checked the
primary Särkkä–García-Fernández filtering/smoothing source and publication
record, which KRA cites for associative Riccati-map composition.
Codex independently derived the dual read from the conditional mean of a
finite OU latent-state observation model; this verified the equation but did
not reproduce the implementation or experiments.

The resulting artifact is a scoped prior-art audit, not a candidate or
originality certification. No code, data, figures, model, or results were
copied, and no KRA experiment was reproduced. No implementation or test was
changed or run; the repository status and Markdown diff formatting were
checked. K0–K14 remain rejected, no K15 was opened, and human review remains
pending. See `KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md` and P115–P116 in
`PITFALLS.md`.

## 2026-12-05 — K15 and finite-bit copy follow-up

Codex and parallel review agents derived and reviewed the K15 circular
moment hypothesis. The review identified an invertible kernel-weight
rescaling, an unrestricted-prior nonclosure witness, and prior circular
Fourier filtering work. K15 was rejected before implementation. A separate
review derived the arbitrary-state-count copy optimum and modulo-state
construction, and Codex implemented and ran a small exact-arithmetic witness.
These are task-specific information-theoretic checks, not evidence of a new
kernel mechanism or a trained model. Source scope, commands, results and
limitations are in the respective artifacts. Human review remains pending.

## 2026-12-05 — K15 numerical counterexample verification

Codex checked the K15 Fourier-moment derivation against a NumPy periodic-grid
quadrature witness for retained orders 2–8 and added the script to the
research diagnostics. The result is consistent with the analytic prior-class
counterexample; it does not establish reachability from one fixed process or
learning performance. The KIT institutional record and primary-paper link
were checked for bibliographic scope. No third-party code, data, figures, or
reported experiment was copied. The witness is AI-assisted and requires
researcher review; the K15 originality disposition remains Rejected.

Codex also formalized the finite-feature coordinate conjugacy: positive
Fourier kernel weights yield an invertible diagonal scaling, so a specified
moment update and readout can be conjugated without changing predictions.
The derivation is conditional on an update existing and does not construct
one for unrestricted priors. No additional code or experiment was added.

Codex derived a restricted reachable-family control for a fixed uniform
prior over the initial phase and zero phase rotation. The resulting count
sufficient statistic is standard Bayesian filtering. This documents the
scope of K15's prior-class counterexample; it is not a novelty claim. The
existing NumPy diagnostic was extended to check 511 histories from this
restricted family. No third-party code, data, or external algorithm
implementation was used.

## 2026-12-05 — finite-feature Bayesian closure constraint

Codex derived an elementary invariant-subspace obstruction for exact linear
updates of unnormalized moments under repeated likelihood multiplication,
then extended it to arbitrary deterministic update functions on normalized
finite moment vectors using same-state probability perturbations. A later
proof audit removed connectedness as an unnecessary hypothesis: infinite
image is the condition used for linear independence of the likelihood
powers. A finite-image calculation gives an exact partition-mass boundary
control. The assumptions and limitations are recorded in
`FINITE_FEATURE_BAYES_CLOSURE.md`; no candidate or executable implementation
was created.

Primary-source inspection covered Hazewinkel, Marcus, and Sussmann (1983)
and Brigo (arXiv:0901.1952); the former concerns a specific continuous-time
cubic-sensor model and the latter constructs exact filters for selected
model and exponential-family assumptions. Publisher-record review covered
Ferrante and Runggaldier (1990) and the earlier Sawitzki (1981). The Sawitzki
abstract characterizes finite-dimensional discrete-time filter systems
through exponential families under regularity conditions; the Ferrante
abstract gives related necessary conditions. Both full texts were
unavailable. The full text of Runggaldier and Spizzichino (2001), which
constructs selected finite-dimensional filter-conjugate families, was
inspected through a non-publisher mirror after its Project Euclid and
institutional records were checked. Exact theorem overlap remains
unresolved. These works were used to constrain scope, not as evidence that
the derived proposition is novel or equivalent to their theorems. No code,
data, tests, experiments, or third-party implementations were created or
copied. Human review remains pending; no candidate was opened.

For the finite-filter prior-art follow-up, AI-assisted web research located
the 1968 Barndorff-Nielsen–Pedersen paper and inspected an OCR-indexed
reproduction of its theorem statements. The official journal record and
scanned publisher PDF were also checked. The theorem scope was recorded as
adjacent IID sufficient-statistic theory, not as equivalent to the
all-priors finite-moment closure constraint. The OCR access limitation is
disclosed in `PRIOR_ART.md` and `PROVENANCE.md`. No candidate, source code,
test, experiment, or originality certification was generated.

AI-assisted mathematical analysis extended the finite-feature Bayesian
closure constraint to a finite observation-likelihood family. The derivation
uses the existing invariant-subspace proof, finite-set polynomial
interpolation, and an explicit constant-only-state exception. It was recorded
as an elementary corollary with close finite-filter prior art, not as a new
theorem or algorithm. No code, test, experiment, or third-party
implementation was generated or used.

## 2026-12-05 — orthogonal-polynomial and moment-filter prior-art screen

AI-assisted web research inspected the arXiv HTML equations for Zhao and
Sarmavuori (2023) and Bordenkircher and Niu (2026), the arXiv abstract and
publisher record for Nagel and Sudret (2015/2016), and an institutional
record plus indexed publisher material for Rosić et al. (2012). The latter
publisher page was inaccessible, so no full-text equation audit is claimed.
The review classified generic finite-moment/PCE operations as component-level
prior art. It did not establish a complete-model equivalence because no
KSKBL candidate was specified. No candidate, source code, test, dataset, or
experiment was generated. No originality certification is claimed. Details
and direct links are in `MOMENT_FILTER_PRIOR_ART_SCREEN.md`.

## 2026-12-05 — canonical recurrent realization screen

AI-assisted research inspected the primary arXiv HTML for Grigoryeva and
Ortega (2021), including the continuation-equivalence state construction,
input-forgetting condition, canonical quotient theorems, and state-induced
RKHS readout equations, then checked journal metadata on the publisher
record. The result was recorded as prior art for minimal predictive states
and pullback kernels, with no full-model equivalence or originality claim.
No candidate, source code, test, dataset, or experiment was generated. See
`CANONICAL_RECURRENT_REALIZATION_SCREEN.md`.

## 2026-12-05 — stable kernel sequence prediction screen

AI-assisted web research inspected the primary arXiv text for Scandella,
Bin, and Parisini's stable finite-lag kernel predictor and the full arXiv
text for van Waarde and Sepulchre's causal kernel operator-learning
framework. Publication metadata for both was cross-checked against
institutional records. The comparison is recorded as mechanism-family
prior art, not complete-model equivalence to KSKBL. A simple
contraction/readout estimate was independently derived from its stated
assumptions and labeled an elementary design constraint, not an original
result. No candidate, code, test, dataset, experiment, or originality
certification was produced. See STABLE_KERNEL_SEQUENCE_SCREEN.md.

## 2026-12-05 — kernel history and fading-memory follow-up

AI-assisted web research inspected the primary arXiv full texts for Huo,
Chaffey, and Sepulchre; Bainier, Chaillet, Sepulchre, and Franci; and the
Stanford-hosted Boyd–Chua paper. It confirmed direct prior art for
kernel-based learning of a causal past-to-present memory functional,
scoped stability-to-fading-memory implications, and finite-window
fading-memory approximation. These sources were recorded as prior art and
scope constraints, not as equivalence to an unspecified KSKBL core or as
originality evidence. No candidate, implementation, test, or experiment was
generated. See STABLE_KERNEL_SEQUENCE_SCREEN.md.

## 2026-12-05 — recursive temporal kernel screen

AI-assisted web research inspected the primary arXiv source for Ce Wang's
2026 recursive quantum-reservoir kernel. The recurrence, kernel conditions,
large-dimension assumptions, finite-dimension error scope, and readout
method were recorded as prior art. Reported experiments were not
reproduced, and no quantum or third-party code was copied. No KSKBL
candidate was registered and no originality certification was made. See
STABLE_KERNEL_SEQUENCE_SCREEN.md.

## 2026-12-05 — kernel gamma-filter and recursive RKHS screen

AI-assisted research inspected the primary full text for Camps-Valls et
al.'s 2009 kernel gamma-filters, the author-posted full text for Tuia et
al.'s 2011 RKHS gamma-filter, and the primary EURASIP/arXiv 2017 recursive
multikernel paper. I independently derived the corrected 2017 Gram
recurrence by expanding the RKHS state update and partitioning a finite
double sum under zero prehistory. It also reconciled the common upper limit
in Tuia et al.'s 2011 Eq. (9) with the two 2017 sum limits using Gram
symmetry, index ordering, and zero prehistory. The equation-level overlap
findings and a 2017 proceedings page-number discrepancy were recorded.
Checking reference [13] against the 2017 bibliography corrected an earlier
internal misattribution of the equation omission from the 2014 journal paper to the
2011 conference precursor. The 2014 journal
follow-up remains abstract-level only. A targeted follow-up checked the UPM
and REDI institutional records; REDI marks the article access as restricted.
IEEE Xplore returned a JavaScript verification page. No full text was
retrieved. The paper by Mouattamid and Schaback was separately checked to
distinguish recursive interpolation kernels from temporal sequence
recurrences. No candidate, code, test, dataset, experiment, or originality
certification was produced. See
`KERNEL_GAMMA_FILTER_SCREEN.md`.

## 2026-12-05 — prefix-scan terminology audit

AI-assisted web research re-opened Yau et al.'s primary ICLR 2026 paper at
Definition 2.1 and cross-checked the official ICLR proceedings record. It
confirmed that “state kernel” names the transition map `U: M × A → M`, not a
positive-definite kernel. The terminology boundary was added to the PSM
screen, prior-art table, design space, and P137. No candidate, code, test,
experiment, or originality certification was produced. See
`PREFIX_SCAN_SCREEN.md`.

## Online RKHS state-transition prior-art screen — 2026-12-05

AI-assisted research inspected the author-accepted primary manuscript by
Tobar, Djurić, and Mandic (2015) at the equation level. The review covered
the Gaussian RKHS transition expansion, the latent observation model, the
posterior over mixing weights, particle-filter likelihood approximation,
online posterior recursion, and support-dictionary growth. The result is
recorded as direct mechanism-family prior art, not as complete-model
equivalence to a KSKBL neural layer. No third-party code, data, or figures
were used; the source experiments were not reproduced. No candidate,
implementation, test, or originality certification was produced. See
`KERNEL_TRANSITION_STATE_SPACE_PRIOR_ART_SCREEN.md`.

## K2 finite-block log-loss corollary — 2026-12-05

AI-assisted research located and checked John C. Duchi's author-hosted
*Introductory Lectures on Stochastic Optimization*, Appendix A.3,
Proposition A.3.2, for the Pinsker inequality and its constant under the
repository's TV convention. The KL/log-loss identity and triangle-inequality
packing corollary were derived for the explicitly stated finite-block,
per-history setting. No third-party code, data, or figures were used. No
candidate, implementation, test, experiment, or originality certification
was produced. The existing K2 diagnostic test was subsequently rerun: 15
tests passed in 0.04 seconds on Python 3.14.7. No test was authored for the
corollary or general theorem. The result is recorded as a standard implication
and does not change K2's rejected status.

## LRKOL-MCC equation-level prior-art review — 2026-12-05

AI-assisted source discovery located the IEEE Access full text hosted by the
Hong Kong Polytechnic University institutional repository. Equation-level
review covered the kernel Gram construction, multiple- and single-feedback
prediction forms, the LRKOL-MCC update, coefficient-vector growth, and the
reported per-step complexity table. The convergence proof and reported
experiments were not reproduced. No third-party code, data, or figures were
used; no candidate, implementation, test, or experiment was created. The
finding is scoped family-level prior art, not complete-model equivalence or
an originality certification. See `PRIOR_ART.md`.

## Kernel recurrent system and KRTRL screen: 2026-12-05

AI-assisted web research located the University of Florida institutional full
text of Pingping Zhu's 2013 dissertation. Appendix E was inspected for the
product-RKHS recurrent transition, support expansion, sensitivity recursion,
online coefficient updates, and the stated per-step complexity. The
current-to-support product-kernel identity and the distinction between fixed
numeric hidden width and growing support/sensitivity storage were derived from
those equations. No third-party code, data, or figures were used. The source's
experiments and stability claims were not reproduced. No candidate,
implementation, test, benchmark, experiment, or originality certification was
produced. See research/KERNEL_RTRL_PRIOR_ART_SCREEN.md.

## KeRNL temporal eligibility screen: 2026-12-05

AI-assisted web research located Roth et al.'s primary ICLR 2019 manuscript and
the JMLR 2020 unified analysis of online RNN learning. I inspected the learning
equations, algorithm, and reported complexities, and checked the temporal lag
filter against the project's Mercer-kernel and inference-time requirements. The
screen records KeRNL as adjacent RTRL-approximation prior art, not as a KSKBL
sequence kernel. No code, data, figures, tests, benchmarks, or experiments were
added or reproduced. No candidate or originality certification was produced. See
KERNL_PRIOR_ART_SCREEN.md.

## Lattice orthogonal state recurrence screen: 2026-12-05

AI-assisted browsing reopened the arXiv v2 HTML full text of Karami, Pascanu,
and Mirrokni's *Lattice: Learning to Efficiently Compress the Memory*. I
reviewed its normalized reconstruction decoder, projected online gradient
update, fixed-slot state, query read, and appendix relation to the Delta rule.
I independently expanded the per-slot projector inner product against a
different slot to check the scope of the orthogonality claim. The screen is
limited to this mechanism family; it does not establish full-model equivalence
or KSKBL originality. No code, data, figures, tests, benchmarks, or
experiments were used or added. See
`ORTHOGONAL_STATE_RECURRENCE_PRIOR_ART_SCREEN.md` and P142.

## Dynamical Kernel Attention screen: 2026-12-05

AI-assisted browsing opened the official arXiv v2 full text for Racioppo's
DKA. I reviewed the stationary SDE, conditional measurement covariance,
Student-t score, null-slot update, cache-eviction error bound, and the
projection/read path. I checked which assumptions support the memory bound
and whether the attention score is specified as a PSD sequence kernel. No
code, dataset, figures, tests, benchmarks, or experiments were used or
reproduced. No KSKBL candidate or originality certification was produced. See
`DYNAMICAL_KERNEL_ATTENTION_PRIOR_ART_SCREEN.md` and P143.

## Algebraically Periodic RNN screen: 2026-12-05

AI-assisted search found Yotov's publisher article on exact finite-order RNN
operators. I reviewed its finite-order condition on the recurrent matrix,
diagonal similarity and
orthogonal-conjugacy parameterizations, and checked its use of “kernel”
against the project's Mercer-kernel definition. No source code, data, figures,
tests, benchmarks, or experiments were used or reproduced. No KSKBL candidate
or originality certification was produced. See
`ALGEBRAICALLY_PERIODIC_RNN_PRIOR_ART_SCREEN.md` and P144.

## Constant-memory linear attention screen: 2026-12-05

AI-assisted browsing reviewed the publisher full text by Liu, Du, and
Eriksson. I independently expanded its recurrent state read into a
query-to-key sum and checked its LayerNorm-after-softplus positivity claim
with a two-coordinate counterexample. A local NumPy calculation checked the
counterexample's score and Gram eigenvalues. No third-party code, data,
figures, tests, benchmarks, or reported experiments were used or reproduced.
No KSKBL candidate or originality certification was produced. See
`CONSTANT_MEMORY_LINEAR_ATTENTION_SCREEN.md` and P145.

## Hit-and-run random-feature dynamical-map screen: 2026-12-05

AI-assisted browsing reviewed the PubMed Central full text of Mandal and
Gottwald's 2025 article. I compared its fixed-feature ridge equations and
Markov state-to-next-state task with the project's separate-history-state
requirement. No source code, data, figures, benchmarks, or experiments were
used or reproduced. No KSKBL candidate or originality certification was
produced. See `HIT_AND_RUN_RANDOM_FEATURE_MAP_PRIOR_ART_SCREEN.md` and P146.

## RNN NTK ergodic-data screen: 2026-12-05

AI-assisted web research reviewed the official arXiv abstract and version 4
HTML for Lam, Sirignano, and Spiliopoulos. I extracted the displayed RNN
state equation, online-training setup, and limiting NTK bilinear form, then
distinguished its role in the training-limit ODE from the inference-time
sequence transition. I did not reproduce the proof or reported experiments
and did not use source code, data, or figures. No KSKBL candidate or
implementation was created. See
`RNN_NTK_ERGODIC_DATA_PRIOR_ART_SCREEN.md` and P147.

## Tensor-power recurrent-model screen: 2026-12-05

AI-assisted browsing reviewed Qiu et al.'s official AISTATS 2021 proceedings
page and main paper. I inspected the tensor-power recurrence, the memory and
stability theorem statements, and the degree-learnable parameterization. I
independently derived the restricted degree-two recurrence embeddings for
K3 and K13 with a constant coordinate. I did not reproduce supplementary
proofs, reported experiments, or use third-party code or data. No KSKBL
candidate or implementation was created. See
`TENSOR_POWER_RNN_PRIOR_ART_SCREEN.md` and P148.

## Withdrawn long-context capacity-paper audit: 2026-12-05

AI-assisted browsing inspected the official arXiv v1 text and v2 withdrawal
notice for Yan Zhou's *The Impossibility Triangle of Long-Context Modeling*.
The audit recorded the source's withdrawal status and author-identified proof
errors, then independently derived the finite-state recall bound using
conditional Fano with query keys included in the conditioned task randomness.
The proof uses standard information theory and is not claimed as an original
KSKBL result. Experiments, code, and architecture classifications were not
reproduced. No candidate or implementation was created. See
`LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md` and P149.

## K9 forecast-risk prior-art recheck — 2026-12-05

AI-assisted browsing inspected Yuheng Song's official arXiv v2 abstract,
Theorem 1, finite-context linear-state definition, and Appendix B.9. I checked
the lag-index alignment between K9's zero-based power-law response and the
paper's one-based forecast target and updated the K9 research records to
distinguish the theorem's stationary forecast-risk setting from K9's learned
feature map and token cross-entropy objective. I did not reproduce the proof,
constants, code, data, or reported experiments. No candidate was admitted and
no KSKBL originality certification was produced. See
`candidates/K9/DERIVATION.md`, `PRIOR_ART.md`, and P150.

## VORT prior-art and equation audit — 2026-12-05

AI-assisted browsing inspected Nabil Mlaiki's official arXiv v1 abstract and
full HTML. I compared its Grünwald–Letnikov exponential-mode recurrence and
keyed retrieval with K9, then independently checked the beta/Laplace
identity, SOE truncation inequality, log-change quadrature factor, and a
normalization in Proposition 4.2. I recorded the mismatches as version-
scoped source issues and did not rely on the paper's stated approximation
guarantee or reported experiments. No code, data, or experiments were used
or reproduced. No KSKBL candidate was opened. See
`VORT_PRIOR_ART_AUDIT.md` and P151.

## FRACTAL prior-art and equation audit — 2026-12-05

AI-assisted browsing inspected Li et al.'s official arXiv v1 HTML equations
and the PMLR publication record. I compared the fractional-measure Jacobi/
HiPPO projection and diagonal LTI realization with K9, separated a scalar
linear-filter intersection under matched modes from full-model equivalence,
and applied the repository's Keyless and Kernel-Based criteria. I
independently checked the operator definitions, endpoint integrability,
degree-preservation argument, and zero-order-hold coefficient sign in the
displayed v1 derivation.
I wrote and ran `research/diagnostics/verify_fractal_v1_equations.py`, an
isolated standard-library diagnostic of the truncated integral and scalar ZOH
sign. It does not reproduce the paper's experiments or inspect its
implementation. These issues are source-version scoped; no KSKBL candidate,
core implementation, tests, data, or reported experiments were created or
reproduced. No originality certification was made. See
`FRACTAL_PRIOR_ART_AUDIT.md` and P152.

## K16 renewal-age kernel-hazard screen — 2026-12-05

AI-assisted web research inspected the full text of Türkmen et al.'s PLOS ONE
paper and Chen's JMLR paper, plus the publisher abstract and metadata for
Gámiz and Lindqvist. I derived the renewal-age hazard and its Bernoulli
likelihood from the stated iid-interarrival assumption, then compared the
age-kernel estimator with published kernel hazard and risk-set estimation.
The candidate was rejected before implementation because the renewal state,
hazard likelihood, and kernel hazard readout are established components. The
kernel is operative in prediction but does not yield a distinct estimator or
update. I added and ran
`research/diagnostics/renewal_hazard_identity.py`, a standard-library check of
the likelihood factorization and age reset. Its maximum absolute arithmetic
error was 5.55e-17 for the finite example; this is not a model or learning
result. No KSKBL core implementation, test suite, data, or training
experiment was created. No originality certification was made. See
`candidates/K16/DERIVATION.md` and P153.

## K16 recursive and streaming hazard follow-up — 2026-12-05

AI-assisted web research inspected Douma et al.'s publisher abstract and
indexed introduction, Aurouet and Patilea's arXiv full text and journal
record, and Musta and Patilea's arXiv full text. I compared the scope of
recursive and one-pass hazard estimators with K16's causal renewal-age
prediction task. The 2018 paper's full equations were unavailable, so I
recorded method-family overlap only. The 2026 preprint's one-pass estimator
may store a growing number of scalar averages; I did not equate that setting
with a fixed-size autoregressive sequence state. No candidate, source code,
test, dataset, or experiment was added. K16 remains rejected, and no
originality certification was made. See
`K16_STREAMING_HAZARD_PRIOR_ART_SCREEN.md` and P154.

## K16 Gaussian age-kernel rank boundary — 2026-12-05

AI assistance was used to inspect and summarize the cited primary paper and
to help check the written Fourier/Vandermonde derivation and its scope. The
proof and bounded-age count-statistic identity were independently worked
through and recorded in `K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md`. No
candidate-generation claim, source code, test, dataset, or model experiment
was produced from this review. The result is limited to exact feature-map
rank for the specified Gaussian kernel. P155 records its scope; P156 records
the counter bit-width caveat. This does not establish global originality.
Human review remains pending.

## Associative kernel-state composition boundary — 2026-12-05

AI assistance was used to search official proceedings and arXiv records,
locate primary texts, and check the scope of the comparison against RKM, EWS,
Volterra signatures, and RFSF. The summary-monoid conditions and the
quadratic degree-doubling proof were independently checked against the
definitions, and a separate exact-integer diagnostic was run. AI assistance
did not establish novelty. No candidate model, training code, dataset, or
learning experiment was created. The finding is restricted to bounded-degree
polynomial summaries for the specified recurrence; human review remains
pending. See `ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md` and P157.

## Nonlinear parallel-training prior-art screen — 2026-12-05

AI assistance was used to locate and inspect the official ICLR 2024 and
NeurIPS 2024 papers, the ICLR 2026 ParaRNN paper, and the cited arXiv records,
then compare their training semantics with the fixed-summary scan condition.
The scope distinctions among Newton-based whole-sequence solves, GTF-DEER,
and tree-defined recurrence were checked against the primary texts. Only the
Parallel Recursive LSTM abstract was inspected. No code or experiments were
copied or reproduced, and no novelty conclusion was generated. See
`NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md` and P158.

## Recurrent signature-RKHS prior-art screen — 2026-12-05

AI assistance was used to locate and inspect Fermanian et al.'s official
NeurIPS 2021 paper, then transcribe its representation scope, assumptions,
signature-kernel definition, and approximation bound into a prior-art
comparison. The PSD statement was checked directly from the feature-map
identity. No code, data, or experiments were copied or reproduced. No KSKBL
candidate or novelty conclusion was generated. See
`RNN_SIGNATURE_RKHS_PRIOR_ART_SCREEN.md` and P159.

## Kernel operationality gate — 2026-12-05

AI assistance was used to formalize the rank-one PSD construction
`k_f(u, v) = f(u) f(v)` and its implication for candidate screening. The
argument was checked directly by expanding the finite Gram quadratic form.
This is a standard feature-map fact, not an original theorem. The resulting
gate was documented as a project constraint; no candidate, code, or
originality conclusion was produced. See `KERNEL_OPERATIONALITY_GATE.md` and
P160.

## State-feature conjugacy boundary — 2026-12-05

AI assistance was used to formalize the feature-coordinate change for a
recurrent transition and to state the conditions under which a non-injective
feature map defines an exact behavioral quotient. The output-equivalence
claim was checked by induction. This is standard coordinate conjugacy, not
an original theorem. The screening note adds no candidate, implementation,
test, experiment, or originality conclusion. See
`STATE_FEATURE_CONJUGACY_BOUNDARY.md` and P162.

## Sparse online Koopman operator prior-art screen — 2026-12-05

AI assistance was used to locate and inspect the official arXiv v4 full text
for Hou et al.'s sparse online Koopman operator method and the lead author's
publication page. The RKHS objective, CME/Koopman relation, support
expansion, thresholded sparsification, assumptions, and distinction from a
fixed-size token-history state were checked against those sources. No source
code, data, figure, or experimental result was copied or reproduced. No
KSKBL candidate or originality conclusion was generated. See
`KOOPMAN_SPARSE_ONLINE_PRIOR_ART_SCREEN.md` and P163.

## History-space shift-append prior-art screen — 2026-12-05

AI assistance was used to locate and inspect the official arXiv v2 full text
for Shikhman’s HS-FNO paper. Its history-state equations, exact shift-append
rule, predictor, supervised objective, resource claim, and scope were
compared with KSKBL’s fixed-state and operative-kernel requirements. No
source code, data, figures, or experimental results were copied or
reproduced. No candidate or originality conclusion was generated. See
`HISTORY_SPACE_SHIFT_APPEND_PRIOR_ART_SCREEN.md` and P164.

## Recurrent state migration prior-art screen — 2026-12-05

AI assistance was used to locate and inspect the official arXiv v2 full text
for Qureshi’s state-migration paper. The model-replacement task, reachable
coefficient-memory theorem, finite-query accuracy and bit bounds, and stated
input-domain limitations were compared with KSKBL’s fixed-model objective.
No source code, data, or experimental results were copied or reproduced. No
KSKBL candidate or originality conclusion was generated. See
`REPLAY_FREE_STATE_MIGRATION_PRIOR_ART_SCREEN.md` and P165.

## Fixed-matrix associative recall prior-art screen — 2026-12-05

AI assistance was used to locate and inspect the official arXiv v1 full text
for Larson's fixed-matrix associative-recall paper. The episode task, fast-
weight update, query readout, memory exclusions, reported controls, and
limitations were checked against the source. No code, data, or results were
copied or reproduced. No KSKBL candidate or originality conclusion was
generated. See FIXED_MATRIX_ASSOCIATIVE_RECALL_PRIOR_ART_SCREEN.md and P166.

## Weighted-automata source access audit — 2026-12-05

AI assistance was used to locate Bellaouar's 2018 thesis and inspect source
metadata and indexed chapter excerpts. The HAL document endpoint denied
access in the available reader, and the public Academia preview contains
corrupted placeholder extraction. The excerpts were not treated as verified
equations or proofs. No code, data, or experiments were copied or reproduced;
no candidate or originality conclusion was generated. See
WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md and P167.

## KAPS journal indexed-method access follow-up — 2026-12-05

AI assistance was used to inspect the official publisher's indexed PDF
preview for Li and Príncipe's KAPS journal paper. The preview provided
method-level prose about iSPEED rank-one Gram-eigensystem updates, filter
coefficient transfer across basis changes, siSPEED dictionary novelty
selection, an exact update option, and finite-data LMS well-posedness. The
PDF itself was inaccessible; no equations or proofs were treated as
verified. The source was compared with the previously inspected 2025 arXiv
full text, without assuming the journal version is equation-identical. No
code, data, experiments, or candidate mechanism were copied or reproduced.
The ICML 2026 finite-group composition full-text access description was
corrected in PHASE_STATUS.md. See PRIOR_ART.md, SIMILARITY_AUDIT.md, and
KAPS_TRANSFER_AUDIT.md.

## Recurrent process-composition semantics audit — 2026-12-05

AI assistance was used to inspect the official TMLR/OpenReview text of Hu's
Proc-to-Spec paper and formalize the observation-word composition implied by
a deterministic recurrence. The review compared the paper's endpoint-only
process semantics with causal sequence-path semantics and kept the finding
scoped to its argument about recurrent models. No source code, data, or
experiments were copied or reproduced; no KSKBL candidate or originality
claim was generated. See FUNCTORIAL_PROCESS_SEQUENCE_AUDIT.md and P168.

## Mamba-3 prior-art screen — 2026-12-05

AI assistance was used to inspect the primary arXiv HTML for Mamba-3 and
compare its exponential-trapezoidal write, complex-state rotation, MIMO
recurrence, and SSD/chunk formulation with existing KSKBL records. The exact
parallel expression was expanded to its query/key-weighted history sum. The
review classified overlap at the component level and did not infer
complete-model equivalence or KSKBL originality. Mathematical expressions
needed for comparison were attributed to the paper; no prose, code, data, or
experiment results were copied. No candidate, implementation, test, or
benchmark was generated. See
MAMBA3_PRIOR_ART_SCREEN.md and P169.

## LRKOL/SRKOL source-coverage recheck — 2026-12-05

AI assistance was used for a targeted web search and a repository-index
cross-check on the 2014 LRKOL and 2015 SRKOL papers. The repository already
contained the source records and P34/P38; the current indexed sources did
not expose new full equations. The search changed no candidate or originality
status. P170 records the process correction to inspect local coverage before
starting a broad external source search.
## KMED-PrO prior-art screen — 2026-12-05

AI assistance was used to inspect the full arXiv HTML for Wang, Nüsken, and
Oates' “PrO Filtering via Kernel Mean Embedding Dynamics,” then trace its
equations to Wang and Nüsken's 2024 KME-dynamics and Maurais and Marzouk's
2024 KFR flow. The 2024 KME kernelized continuity equation and RKHS velocity
ansatz establish the underlying particle-transport family; the 2026 paper
applies it to a PrO filtering homotopy. The result is recorded as adjacent
mechanism-family prior art, not as an equivalent token-history sequence
learner. No source code, data, or reported results were copied or reproduced.
No KSKBL candidate or originality claim was generated. See
PRO_FILTERING_KMED_PRIOR_ART_SCREEN.md and P171.

## Finite-state prediction boundary — 2026-12-05

AI assistance was used to inspect the full arXiv v1 HTML of Cifuentes et
al.'s prediction-game paper and compare its stated model/loss scope with the
repository's finite-state screens. The class-inclusion proposition in
`FINITE_STATE_KERNEL_PREDICTION_PROBLEM_SCREEN.md` was derived directly from
finite-state encoding; it is labeled elementary and non-original. No code,
data, proofs, or reported results were copied or reproduced. No KSKBL
candidate or originality claim was generated. See P172.

## Primitive-recursive superpredictor screen — 2026-12-05

AI assistance was used to locate and inspect the full arXiv v1 HTML for
Leshem's universal individual-sequence prediction paper. The documented
comparison covers its predictor class, zero-one loss, regret guarantee,
stationary-ergodic scope, and increasing expert set. No algorithm, proof,
code, data, or experiment result was copied or reproduced. No KSKBL
candidate or originality claim was generated. See
PRIMITIVE_RECURSIVE_SUPERPREDICTOR_PRIOR_ART_SCREEN.md and P173.

## K17 and adjacent sequence-model prior art — 2026-12-05

AI assistance was used to inspect primary-source equations for DeltaProduct,
Streaming Recurrent Memory, and Dynamic Compression in Recurrent Networks;
to derive the finite-feature relation between an RKHS rank-one projector and
a generalized Householder transition; and to record resource and Keyless
distinctions. The result was checked against the cited equations and
projector identities. No paper prose beyond titles, mathematical notation,
and brief technical descriptions was copied. No source code, data, figures,
or reported experiments were used. K17 was rejected; no originality
certification or performance claim was made. See the K17 derivation and
three prior-art screens.

## Functional Wiener Filter prior-art screen — 2026-12-05

AI assistance was used to inspect Colburn et al.'s primary 2026 arXiv v3
HTML derivation and the publisher record, and to compare the FWF's feature-
time second-moment operator and finite-lag MMSE readout with the project's
Keyless and Kernel-Based definitions. The 2023 predecessor was reviewed only
through its primary arXiv abstract and metadata. The screen records direct
prior art and scope boundaries; it does not claim equation-level equivalence
to K0–K17 or global originality. No code, data, figures, or experiment
results were copied or reproduced. No K18 candidate was opened. See
`FUNCTIONAL_WIENER_FILTER_PRIOR_ART_SCREEN.md` and P182.

## K18 derivation and nonstationary kernel prior-art screen — 2026-12-05

AI assistance was used to derive the discounted normal equations for a
finite causal history feature map, distinguish fixed-ridge from
discounted-ridge recursions, and compare the estimator with primary-source
reports on KRLS-T, DynaPOLK, and recursive nonstationary RKHS learning. The
candidate was rejected before implementation because its core learner is
standard exponentially weighted least squares and no distinct sequence
operator or guarantee was established. The literature review was targeted,
not exhaustive; human review remains pending. No source code, data, figures,
or reported experimental results were copied or reproduced. No tests or
experiments were run. See `candidates/K18/DERIVATION.md`,
`NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md`, and P183.

## Finite-dimensional LTI lag-filter screen — 2026-12-05

AI assistance was used to independently derive the Hankel factorization
for a finite-dimensional causal LTI realization and inspect primary-source
material on minimal realization and recurrent kernel sequence models. The
screen records the finite-dimensional LTI scope and does not extend the
result to nonlinear or input-dependent recurrence. No K19 was opened. The
standard realization theorem is attributed to the cited systems literature;
it is not claimed as original. No code, data, figures, or experiment results
were copied or reproduced; no tests or experiments were run. Human review
remains pending. See `RATIONAL_LAG_FILTER_PRIOR_ART_SCREEN.md` and P184.

## Nonlinear realization boundary — 2026-12-05

AI assistance was used to derive the exact one-coordinate recurrence and
factor its ordinary word-Hankel submatrices into a Vandermonde matrix, then
to compare the scope with the inspected generalized-Hankel and nonlinear
realization sources. The calculation demonstrates only that ordinary
word-Hankel rank is not a universal nonlinear state-coordinate bound; it
does not contradict class-specific generalized realization theory. The
example uses an exact integer-valued scalar state whose bit length grows
with the input length; it is not a constant-bit memory claim. No
KSKBL candidate, source code, data, figure, test, or experiment was produced
or copied. No originality claim is made. Full-text access limits are
recorded in `NONLINEAR_REALIZATION_HANKEL_BOUNDARY.md`; human review remains
pending.

## 2026-12-05 — supplementary finite-state QRC re-audit

AI-assisted research rechecked the primary arXiv supplement after recognizing
that the first review had focused on the dual kernel solver. It inspected the
exact finite-reservoir state equation, the finite-feature transfer identity,
the recursive feature expansion, and the primal/dual solver comparison. The
derivation gives at most `D^2 - 1` real centered-state coordinates for the
physical reservoir and width `3^L - 1` for the generic `(r_b, r_a) = (2, 3)`
Haar feature recursion. This corrects the earlier claim that the paper has no
support-independent predictor: the finite reservoir has a linear primal
readout after fitting, while its dual kernel solver is support-indexed. No
candidate or originality certification was made, no experiments were
reproduced, and no third-party code or data were copied. The finite-reservoir
model satisfies the broad project descriptors through its state-Gram linear
readout and non-addressing recurrence; this is category-level prior art, not
equivalence to an unspecified classical KSKBL core. See P189 and
`STABLE_KERNEL_SEQUENCE_SCREEN.md`.

## 2026-12-05 — recurrent-state quantization screen

AI-assisted research inspected DAMP's primary arXiv v2 equations for the
GDN/KDA matrix-state update, state quantizer, accumulated-error recurrence,
offline decay-weighted allocation score, and packed implementation. It
independently derived the residual recursion and a conditional norm bound
under normalized keys, \(0<\beta_t<1\), and nonexpansive diagonal decay. The
paper's score is recorded as an empirical heuristic because it does not
include the full matrix transition products or cross-channel transfer. The
model's query-to-key retrieval fails the project-specific Keyless gate. No
candidate, implementation, test, or experiment was produced; source results
were not reproduced, and no third-party code or data were copied. See P190
and `RECURRENT_STATE_QUANTIZATION_PRIOR_ART_SCREEN.md`.
