# Keyless Sequence Kernel-Based Learning

KSKBL is an experimental sequence-modeling research project developed by
Isvik-Team. Phases 0–8 have been exercised at prototype scope, but no candidate
has passed review as a distinct KSKBL core. The runnable models are attributed
signature-feature baselines and experimental variants. Read the
[research whitepaper](docs/WHITEPAPER.md) for the current mathematical scope,
evidence, and limitations.

The first mathematical diagnostic, K0 (constant-decay accumulation), is
recorded as a rejected candidate. Its recurrence is a diagonal linear
time-invariant state-space model. The implementation is retained only for
mathematical and software checks; it is not presented as a KSKBL architecture.

## Usable research prototype

The repository contains small sequence-classification prototypes built from
truncated-signature features and attributed log-signature and TensorSketch
variants. These implementations can run forward and backward passes in
PyTorch. They are research prototypes based on established mathematical
mechanisms; none is an originality-approved KSKBL core, a language model, or
a general sequence-generation system.

The source package has been built as `kskbl-research` version `0.0.1` and
smoke-tested from an installed wheel on Python 3.14.7 and PyTorch 2.15.0+cpu.
This verifies basic package use only. It does not establish broad framework
compatibility or a stable public release. See
[`research/RELEASE_READINESS.md`](research/RELEASE_READINESS.md) before
redistributing the package.

Example:

```python
import torch

from kskbl import KSKBLConfig, KSKBLSequenceClassifier

config = KSKBLConfig(
    vocab_size=16,
    embedding_dim=8,
    signature_depth=2,
    num_classes=3,
    padding_idx=0,
)
model = KSKBLSequenceClassifier(config)
token_ids = torch.tensor([[1, 2, 3, 0], [4, 5, 0, 0]])
lengths = torch.tensor([3, 2])
logits = model(token_ids, lengths)
```

The output has shape `[batch, num_classes]`. The repository does not currently
include a license file. No redistribution license has been selected.

## Research status

- Accepted KSKBL core: none.
- K0 originality status: Rejected.
- K1 predictive-state hypotheses: Rejected as core proposals; see
  research/candidates/K1/DERIVATION.md.
- K2 finite-state packing result: Rejected as a novel theorem or algorithm;
  retained as a capacity diagnostic.
- K3 ordered-pair state: Rejected as a novel core; it is a projected
  degree-two signature feature under the recorded path-increment convention.
- K4 continuation distance: Rejected before implementation; it is a
  behavioral pseudometric, not a learned kernel mechanism.
- K5 Hankel-rank realization: Rejected before implementation; its finite
  state update is established weighted-automaton and spectral-PSR machinery.
- K6 discounted continuation kernel: Rejected before implementation; its
  behavioral distance has established discounted-trace predecessors, and its
  exponential positive-definite transform follows a general theorem.
- K7 Hellinger-quantized predictive filtering: Rejected before
  implementation; recursive quantized filtering and differentiable HMM
  filtering have direct prior art, and the metric substitution has no new
  stability theorem.
- K8 basis-transported kernel mean state: Rejected before core implementation;
  its update is recursive kernel mean estimation followed by projection, and
  adaptive RKHS subspace filtering is prior art.
- K9 positive exponential-mixture history kernel: Rejected before core
  implementation; finite exponential memory modes and fractional long-memory
  approximations are established, and the state-induced kernel is standard.
- K10 query-free stable weighted pooling: Rejected before core implementation;
  its update is established online softmax pooling, its itemwise terminal
  summary is permutation invariant, and no kernel-dependent learning rule
  was specified.
- K11 RKHS prediction and innovation correction: Rejected before core
  implementation; kernel-feature state prediction and observation-innovation
  correction are established by the 2003 kernel Kalman filter and the later
  Kernel Kalman Rule. This is mechanism-family overlap, not full-model
  equivalence to a neural token predictor. See
  `research/KERNEL_KALMAN_FILTER_2003_SCREEN.md`.
- K14 predictive-law quotient kernel: Rejected before core implementation.
  Its weighted shared-prefix kernel has exact component-level prior art in
  Hamzi and Hutter (2026, Eq. 16). Its predictive-law embedding and conditioning
  update overlap kernel causal-state and HSE-PSR mechanisms; its embedding
  distance is standard MMD under the prefix kernel followed by a Gaussian
  radial transform. The exact predictive representation is infinite, and
  finite cylinder truncation is not recursively closed for unrestricted
  processes.
  See `research/candidates/K14/DERIVATION.md`.
- Kernel Dynamical Modeling (Ralaivola and d'Alché-Buc, NIPS 2003) learns
  affine dynamics in an RKHS observation feature space for nonlinear
  time-series prediction. It blocks broad claims for keyless kernel state
  dynamics, while its fixed-delay/vector domain and finite-sample basis do not
  establish full-model equivalence to a general KSKBL architecture. See
  `research/KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md`.
- Kernel Analog Forecasting (Gilani, Giannakis, and Harlim, Physica D 2021)
  already uses kernel regression from delay-embedded histories to predict
  future observables, including non-Markovian systems. It uses a fixed delay
  window and sample/eigenfunction representations rather than a learned
  recurrent prefix state. Streaming KAF (Giannakis et al., 2023) further
  uses random Fourier features and finite sufficient statistics to remove
  training-sample dependence from forecast-time cost when approximation
  dimensions are fixed; its kernel acts on current covariates, not arbitrary
  token prefixes. See
  `research/KERNEL_ANALOG_FORECAST_PRIOR_ART_SCREEN.md` and
  `research/STREAMING_KERNEL_ANALOG_FORECAST_SCREEN.md`.
- SPARE (Wan et al., arXiv:2611.07552v3, 2026) reports offline-calibrated
  low-rank compression of recurrent states, including a Mamba-2 branch. It
  is prior art for compact fixed-subspace state storage, not a sequence-kernel
  learner; no results were reproduced. See
  `research/SPARE_PRIOR_ART_SCREEN.md`.
- Additional 2026 work covers rank-based state reduction, output-aware
  pruning, balanced state subspaces, per-layer rank budgets, and adaptive
  recurrent-state compression. These narrow state-compression claims but do
  not define a KSKBL sequence kernel. Earlier work also applies balanced
  truncation to S4/DSS, and NeurIPS 2025 work regularizes Hankel singular
  values during SSM training. See
  research/RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md.
- Continuation-aware kernel memory: screened against Alvarez (2026), which
  proves task-specific exact state bounds for kernel attention and ridge
  updates. The attention result uses token keys and values and is not a
  Keyless KSKBL core; its assumptions do not establish a universal bound for
  other sequence models.
- Recurrent signature kernels with forgetting: the [Tóth et al. AISTATS 2025
  paper](https://proceedings.mlr.press/v258/toth25b.html) presents RFDSF, a
  close keyless sequence-kernel learner with an ordered decayed-signature
  state recurrence. Reusing that core update would be substantially
  equivalent at the operator level. This does not establish equivalence
  between the full RS³GP method and every possible KSKBL model. See
  `research/SIMILARITY_AUDIT.md`.
- Fixed-state characteristicness boundary: a scoped topological design
  constraint, not a candidate or a general impossibility result for
  fixed-state sequence prediction.
- Phase 0–8 gate status: see research/PHASE_STATUS.md. Phases 4–8 are not
  complete for an accepted KSKBL core because no candidate passed Phase 3.
- Working mathematical definition: research/FOUNDATIONS.md.
- A KSKBL core must use a positive-definite kernel that materially changes
  causal state formation, state update, or prediction readout. A training-
  only kernel does not meet this gate. The core must also avoid retrieval of
  historical token contents through token-indexed query-address lookup.
  Removing a Transformer Key projection alone does not meet the originality
  gate.
- Human originality review: Pending.
- Current full-suite results: CPU 148 passed/31 skipped, CUDA 181 passed/1
  skipped, and Intel XPU 149 passed/30 skipped. The XPU suite verifies only
  the truncated-signature core. See `research/TEST_COVERAGE.md` for scope and
  skipped-path details.
- K10 identity witness: direct, streamed, and chunked weighted pooling agreed
  within 2.3e-16 absolute error on one seeded float64 diagnostic; this does not
  validate a KSKBL core or establish originality.
- K0 synthetic learning probe: one seed on CPU; diagnostic only, not evidence
  for an accepted architecture.
- CUDA execution: verified on one NVIDIA GeForce RTX 5080. Intel XPU execution
  is verified only for the truncated-signature core. Other XPU paths and
  additional platforms remain unverified.
- License: no repository license was present; none was added or selected.

## Run the diagnostic

Install the pinned CPU and development dependencies, then the project:

    python -m venv .venv
    python -m pip install -r requirements-cpu.lock
    python -m pip install -e . --no-deps
    .venv\Scripts\python -m pytest
    .venv\Scripts\python -m experiments.synthetic.lag_one

The experiment writes its measured result and environment metadata to
results/lag_one_cpu.json. It is a small synthetic sanity check, not a benchmark
or evidence of architectural advantage.

See research/ for the independent derivation, prior-art notes, provenance,
similarity audit, research log, and AI-use disclosure.

The current evidence and limitations are summarized in
docs/WHITEPAPER.md.

### Additional theoretical prior art

Sakamoto and Sato (arXiv:2510.14542v3) derive a finite-horizon layer-weighted output-error bound to guide model-order reduction in a specified deep-SSM class. This is relevant to compression and layer allocation, not a minimax prediction-risk result or a sequence kernel. The proof was not fully audited and reported results were not reproduced. See `research/RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md` and `research/PITFALLS.md` (P104).
The related Sakamoto and Sato (2025) IEEE Control Systems Letters paper applies finite-time H2 reduction to deep diagonal SSM blocks. It narrows neural SSM compression claims while remaining distinct from the later full-stack output-error bound. Neither contribution defines the KSKBL sequence kernel.

## Repository and release records

- [Repository and research index](docs/INDEX.md): complete documentation,
  test, experiment, and research-record map.
- [Test and data index](docs/TEST_DATA_INDEX.md): executed test results, raw
  experiment records, and all open validation groups.
- [Pitfalls index](research/PITFALLS_INDEX.md): searchable links to every
  numbered entry in the full research pitfalls log.
- [Changelog](CHANGELOG.md): current unpublished package contents, validation
  snapshot, and known release limits.
- [Contributing guide](CONTRIBUTING.md): code, research, and provenance
  requirements.
- [Citation metadata](CITATION.cff): draft metadata for package version
  `0.0.1`; confirm the author list before a public release.
- [Third-party notices](THIRD_PARTY_NOTICES.md): dependency and research
  attribution notes.
- [Release readiness](research/RELEASE_READINESS.md): validation results,
  unresolved checks, and release blockers.

Projectron (ICML 2008) and Ahpatron (AAAI 2024) are adjacent prior art for
bounded-memory online kernel hypotheses. Their support-example budgets and
projection rules do not define a recurrent keyless sequence state; replacing
examples with prefixes would still retrieve from stored histories. See
`research/BOUNDED_MEMORY_ONLINE_KERNEL_SCREEN.md` and P106 in
`research/PITFALLS.md`.

Sutskever and Hinton's TKRNN (2010) is prior art for exponential temporal
weights over past inputs and hidden activities with fixed recurrent leaky
traces. Its temporal weighting profile is not a Mercer sequence kernel. See
`research/TKRNN_PRIOR_ART_SCREEN.md` and P107 in
`research/PITFALLS.md`.

Guo and Feng's HiPPO Functional Memory (2026) is prior art for
kernel-smoothed, fixed-rank function-space history memory and coordinate
reads. The memory operator itself is compatible with KSKBL's operational
Keyless condition and is direct mechanism-level prior art. The complete
encoder also uses query-key self-attention, and the paper does not specify
an exact append recurrence under support-dependent time normalization. See
`research/HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md` and P108 in
`research/PITFALLS.md`.
