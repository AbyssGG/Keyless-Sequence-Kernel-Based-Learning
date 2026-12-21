# Research log

## Post-fix validation and Python support floor — 2026-12-07

After the explicit FP32 feature-recurrence/readout correction, the current
clean `main` suite passed on the declared Python floor: commit
`66d0c06a25777f574d15af892325becf99a32bd4`, Python 3.10.11, PyTorch 2.2.2
CPU, 150 passed and 31 accelerator-only skips. The [run record](../results/test_gaps/systematic/full-suite-main-66d0c06-cpu-py310-torch222.json)
stores the command, dirty-tree state, source hashes, environment and summary;
the [raw pytest output](../results/test_gaps/systematic/full-suite-main-66d0c06-cpu-py310-torch222.txt)
retains the individual skip reasons. It validates this Windows CPU
combination only, not Python 3.10 on other operating systems or accelerator
backends.

Pyink, Mypy, Pylint, compileall and `pip check` also passed against commit
`66d0c06`; the [record](../results/test_gaps/systematic/static-quality-main-66d0c06.json)
captures source hashes and reports that the result tree was already dirty at
start. Wheel and sdist build plus isolated installed-wheel forward/backward
smoke passed earlier from clean commit `4cb87998061b1db91dd555a6ad1ec5fda9db3d4e`;
see [package evidence](../results/test_gaps/systematic/package-build-main-4cb8799.json).
The environment SBOM and dependency/secret scan are not release-artifact
provenance, and the workflow has not yet been exercised by GitHub Actions.

At this checkpoint the 54 registered test groups are dispositioned as 19
PASS, 1 FAIL, 13 SKIP and 21 BLOCKED, with no NOT_RUN rows. This means each
registered item has an evidence-backed state, not that every acceptance gate
passed. TG-C04 remains a numerical-stress failure (13/20 tolerance misses);
TG-C05 passes its CUDA protocol but is blocked overall by bounded XPU
timeouts. See the [index](../docs/TEST_DATA_INDEX.md),
[coverage report](TEST_COVERAGE.md) and
[system build task ledger](SYSTEMATIC_BUILD_TASKS.md).

## TG-A02 acceptance reassessment — 2026-12-07

The completed width sweep from clean commit
`befde16e349f5bd2ee4657d6496a4fb224931c4c` reached 1.000 mean test accuracy
for widths 2/3/4/6, but its core feature width and trainable readout input
width changed together. That does not satisfy TG-A02's registered fixed-readout
condition. The raw metrics and split files remain in
`../results/test_gaps/ablations/TG-A02.json` and `../results/test_gaps/ablations/raw-splits/`;
the register status is corrected to FAIL for acceptance. Protocol revision 1.2
predeclares a fixed 13-dimensional non-trainable projection, records its hash
and buffer size, and uses fresh seeds 20261281–20261283 for a revised
exploratory run. The correction is explicitly post-result and is not described
as a preregistered confirmation.

## TG-A05 invalid initial attempt and protocol correction — 2026-12-07

The first fixed-token length sweep ran from clean commit
`766c136a95fa4b429e965798079cf5d09c77d791` but did not complete data generation.
At length 8 the initial request was 2,048 train plus 512 test unique reversal
pairs. The exact sample space contains at most
`L*(L-1)*2^(L-3) = 1,792` pairs, so rejection sampling could not terminate.
The CPU-bound process was stopped after a recorded 228.58 CPU seconds. It had
not constructed a model and produced no split or metric outputs; the empty
captured stdout and failure metadata are retained in
`../results/test_gaps/ablations/TG-A05-invalid-attempt-1.*`.

Before retry, protocol revision 1.1 reduces the valid-token budgets to 21,504
train and 6,144 test tokens. At length 8 this requests 1,344 plus 384 pairs,
within the 1,792-pair capacity, and the generator now rejects impossible
requests and has a finite proposal bound. No valid A05 outcome was inspected
when choosing this correction.

## Equal-quality diagnostic TG-P12 — 2026-12-07

Executed the preregistered [protocol](protocols/TG-P12_EQUAL_QUALITY.md)
from clean commit `26737353756ff367b3a953abac6dd9c40e1fa29f` on CPU with
Python 3.14.7/PyTorch 2.15.0+cpu, one thread, and seeds 20261251–20261253.
Each seed used 2,048 train, 1,024 validation, and 1,024 test sequences from
disjoint reversal-pair sets. Under 201 full-batch Adam updates, both the
43-parameter depth-two signature classifier and the 52-parameter GRU reached
1.000 validation and test accuracy on all seeds; the preregistered target and
0.025 mean-difference tolerance passed. Median inference latency averaged
1.979 ± 0.046 ms for signature and 0.452 ± 0.009 ms for GRU. Training time
averaged 6.056 ± 0.063 s and 1.880 ± 0.048 s, respectively. These results are
limited to this task, fixed configurations and CPU; process RSS is process-wide.
The [JSON record](../results/test_gaps/equal_quality.json) includes exact
confidence intervals, per-update memory samples, commands and source hashes;
raw split JSON is under `../results/test_gaps/equal-quality-splits/`.

A first independent post-run split assertion incorrectly required a reversal
pair to appear only once, while the dataset intentionally stores both
orientations. That checker attempt failed; it did not change model outputs or
select results. The corrected audit verified canonical split hashes, unique
sequences, exactly two reversed members with opposite labels per pair, label
rules, and disjoint pair sets across train/validation/test for all three seeds.
All nine split-level audits passed.

## Attributed baseline diagnostics TG-P07–P09 — 2026-12-07

Executed the frozen [protocol](protocols/TG-P07-P09_EXTERNAL_BASELINES.md)
from clean commit `5aa8e5de7543e6a4e71e7cef01e74c056445ed08` on CPU using
Python 3.14.7/PyTorch 2.15.0+cpu, one thread, and seeds 20261211–20261213.
Each condition used the same reversal-pair train/test splits (2,048/1,024
sequences, lengths 8–24), full-batch Adam at 0.03, and 201 updates. The
held-out mean accuracy ± population SD was 0.999 ± 0.002 for depth-two
signature (43 parameters), 0.693 ± 0.076 for the local RWKV-4 reference port
(94), 0.668 ± 0.031 for pinned TorchScale RetNet (66), and 0.521 ± 0.035 for
the local AAN equation port (40). These are diagnostic results on one small
synthetic task, not a matched-parameter comparison or superiority claim.
The host's RTX 5080 was not accessible to the installed CPU PyTorch build.
RetNet completed while emitting a Python 3.14 TorchScript support warning.
Per-seed timing, process-wide working-set samples, configurations, split/source
hashes and attribution are in the three JSON records under
`../results/test_gaps/baselines/`. The failed evidence-capture attempts remain
preserved and are excluded from these metrics.


## Clean-main full-suite replay — 2026-12-07

Reran the full pytest suite after adding the registered learning scripts and
records. Clean commit `f8c123fa47f881eb76b4e65241f38d7bfedbdcc6` passed 149
tests with 31 accelerator-specific skips on Windows 11, Intel Core Ultra 7
270K Plus (24 cores), Python 3.14.7, PyTorch 2.15.0+cpu, NumPy 2.5.5, and
psutil 7.2.2. The recorded command was `python -m pytest -q`; no process-wide
seed was imposed. The [JSON record](../results/test_gaps/reproducibility/clean-main-cpu-py314.json)
contains source hashes and environment details; the [raw output](../results/test_gaps/reproducibility/clean-main-cpu-py314.txt)
retains the exact pytest summary. CUDA and XPU were unavailable in this
environment; their separately recorded runs remain the applicable device
evidence.

## Registered sequence-copy diagnostics — 2026-12-07

Executed TG-L01/L02 under the frozen
[protocol](protocols/TG-L01-L02_SEQUENCE_COPY.md) from clean commit
`e237bb698fadbec9036cf97c07e3c1f5706c12f1` on CPU (Python 3.14.7,
PyTorch 2.15.0+cpu, Intel Core Ultra 7 270K Plus, 24 cores, one PyTorch
intra-op thread). The command was
`python -m experiments.synthetic.registered_sequence_copy --output-prefix results/test_gaps/learning/registered-copy`.
Three seeds produced 12 model/task runs, 18 split hashes, and three raw split
files. The [record](../results/test_gaps/learning/registered-copy.json)
contains per-length train/validation/test loss, active-token and exact-sequence
accuracy, parameter counts, gradient norms, update counts, timing, source
hashes, and token-derived output references.

Mean exact-sequence accuracy ± sample SD was 0.035 ± 0.012, 0, and 0 for the
depth-two signature readout at item counts 4, 8, and 16; the GRU scored
0.076 ± 0.016, 0, and 0. Selective-copy scores were 0.264 ± 0.074,
0.038 ± 0.026, and 0 for the signature readout, and 0.382 ± 0.115,
0.094 ± 0.058, and 0 for the GRU. A deterministic token parser produced the
target exactly in all held-out cases. This is a negative outcome for these
models and budgets at longer lengths. The signature and GRU parameter counts
are 3,296 and 2,822, so they are not matched.

The readout predicts all output slots in parallel from the final sequence
feature. It is an experimental adapter, not the public API or an
autoregressive decoder. The run demonstrates diagnostic completion only; it
does not establish general copy or sequence-learning capability.

## Registered synthetic learning diagnostics — 2026-12-07

Executed TG-L03–L06 under the frozen
[protocol](protocols/TG-L03-L06_LEARNING_TASKS.md) from clean commit
`9c8eb74c40c26924c7689f65e404b4de527b7c5c` on CPU (Python 3.14.7,
PyTorch 2.15.0+cpu, Intel Core Ultra 7 270K Plus, 24 cores, one PyTorch
intra-op thread). The command was
`python -m experiments.synthetic.registered_learning_capabilities --output-prefix results/test_gaps/learning/registered-learning`.
Three seeds produced 24 task/model runs, 36 train/validation/test split hashes,
and three archived raw split files. The [record](../results/test_gaps/learning/registered-learning.json)
contains per-seed loss and accuracy, model parameter counts, gradient norms,
update counts, run times, source hashes, and exact controls. Run status PASS
means the registered diagnostics completed with finite values; it does not
mean the depth-two signature model learned each task or exceeded a baseline.

On selected held-out conditions, depth-two signature versus GRU mean accuracy
(sample SD across three seeds) was 0.549 ± 0.032 versus 0.524 ± 0.022 for
TG-L03 delay 32; 0.698 ± 0.184 versus 0.691 ± 0.535 for TG-L04 distance 128;
0.503 ± 0.016 versus 1.000 ± 0.000 for TG-L05 length 32 with the withheld
(TOGGLE, SET1) order; and 0.528 ± 0.039 versus 0.604 ± 0.110 for TG-L06 load 8
with 64 distractor tokens. The models have 128 and 1,154 trainable parameters,
so this is not a matched-budget comparison. The exact key-value, first-cue,
and finite-state references are deterministic rules over inputs and achieved
1.0 accuracy; they are not learned-model baselines. These results are limited
to the specified synthetic conditions and do not imply a general ranking.

Two earlier attempts are preserved but excluded from the passing status: the
first used target-derived controls, and the next lacked TG-L05's held-out event
order. Their raw data and validity notes are in
[`superseded-control-leak`](../results/test_gaps/learning/superseded-control-leak/VALIDITY.md)
and [`superseded-no-order-holdout`](../results/test_gaps/learning/superseded-no-order-holdout/VALIDITY.md).
TG-L01/L02 sequence-copy tasks and TG-A01–A05 ablations remain outstanding.

## v0.0.1 source release and Zenodo archive — 2026-12-07

## v0.0.1 source release and Zenodo archive — 2026-12-07

The GitHub pre-release `v0.0.1` was published from commit
`7ea3c5dafeeaf6cf90a141b269dec8e5baeabfab` in the project's personal
repository, owned by AbyssGG and used as the Isvik-Team research project's
release destination. The versioned Zenodo software record is
[10.5281/zenodo.24899866](https://doi.org/10.5281/zenodo.24899866); the
concept DOI is [10.5281/zenodo.24899865](https://doi.org/10.5281/zenodo.24899865).

Zenodo's GitHub integration reported `Citation metadata load failed` for the
release. Created the public Zenodo record manually from the GitHub tag's
source ZIP. The uploaded file was `kskbl-v0.0.1.zip` (1,578,105 bytes,
MD5 `d224313a86f4534d7dd964fa349f8218`). The record is Software, version
0.0.1, attributed to Isvik-Team, and licensed under MIT. The source repository
continues to offer Apache-2.0 OR MIT for its first-party material. The release
contains no wheel or model weights.

Updated README files, `CITATION.cff`, `CHANGELOG.md`, the whitepaper metadata,
documentation index, reproducibility guide, release-readiness report, and
provenance records to distinguish the project-level research-framing
contribution from the unapproved status of any distinct core algorithm.
Preserved the earlier pre-release statements as dated historical evidence.
Added P238 and P239 for the archiving and publication-record failures.
No experiment or test suite was run for this documentation update.

## Public research whitepaper — 2026-12-06

Replaced the stale Phase 0-facing document at docs/WHITEPAPER.md with a
public research whitepaper that summarizes the current audited baseline,
candidate dispositions, measured synthetic results, hardware coverage, and
open limitations. Preserved the prior note at
research/PHASE0_RESEARCH_NOTE_ARCHIVE.md; added an attributed data-path
figure and linked the whitepaper from the README, document index, and
changelog.

During bibliography verification, found that the previous TensorSketch
reference's arXiv identifier resolved to an unrelated astrophysics paper.
Replaced it with the correct KDD DOI and recorded the citation-check control
as P236. No algorithm, experiment, or test result was added or reinterpreted.
The document's reported values were checked against the existing phase,
coverage, and result records. No test suite or experiment was rerun for this
documentation change; local Markdown links and SVG XML were checked.

## Release validation rerun — 2026-12-06

Ran the full suite in three separate Windows environments (Python 3.14.7):
the CPU environment with PyTorch 2.15.0+cpu passed 148 tests with 31
accelerator skips; the CUDA environment with PyTorch 2.15.0+cu132 passed 181
tests with one XPU skip; and the Intel XPU environment with PyTorch
2.15.0+xpu passed 149 tests with 30 CUDA skips. The CUDA device was an
NVIDIA GeForce RTX 5080. The XPU device was Intel Graphics. MPS was
unavailable.

The CPU-installed wheel and the wheel rebuilt from the final source
distribution passed finite forward/backward smokes for all three classifiers.
The final wheel also passed the same three checks on CUDA. A truncated-
signature classifier smoke using the installed wheel on XPU did not return
within 60 seconds and was interrupted; an instrumented rerun confirmed that
the stall occurs in the classifier forward call after model/input placement,
with no return during a further 30-second bound. That path remains
unverified. The focused source XPU test passed independently (1 passed in
5.48 seconds), and the full source-tree XPU suite passed.

The first source-distribution attempt exposed omitted experiment and
test-helper modules. Added `MANIFEST.in` entries for experiment,
research-candidate, and test Python sources; the final sdist then passed the
full CPU suite and rebuilt into an installable wheel. Pyink left 56 files
unchanged, Mypy passed for eight `kskbl` source files, and Pylint scored
`kskbl`, `tests`, and `benchmarks` 10.00/10. Whole-repository Pylint scored
9.85/10 and exited 8 with 62 `R0801` duplicate-code findings in synthetic
experiment scripts; these findings were not disabled. `pip check` found no
broken requirements. Artifact hashes and remaining limitations are recorded
in `RELEASE_READINESS.md`.

An earlier check inspected only the CPU project virtual environment and
incorrectly said CUDA was unavailable. The machine had a working RTX 5080 and
separate CUDA and XPU environments. P235 in `PITFALLS.md` records the
environment-discovery correction and the control for future runs.

## Current core prior-art cross-check — 2026-12-06

Inspected the implemented token classifier and compared its equations with
the JMLR sequential-signature-kernel paper, the KSig guide's truncated
signature and recursive TensorSketch sections, and the Logsig-RNN paper.
The truncated path-signature state and induced feature-kernel family are
established prior art. KSig also directly documents recursive TensorSketch
signature features used by E4. Log-signature sequence features likewise have
prior art. The reviewed sources do not prove complete-model equivalence for
the token-embedding/optional-clock/linear-readout wrapper or E2's exact
block allocation, but no distinct KSKBL core is established. K13 remains
rejected as a distinct core; E1–E4 remain attributed variants or experiments.
This scoped check is not an exhaustive global novelty search or human
originality certification. Details and primary-source links are in
`SIMILARITY_AUDIT.md`.

## Release usability review — 2026-12-06

Built `kskbl-research` 0.0.1 as a pure-Python wheel and installed it into a
temporary target directory outside the repository. The installed package
imported from that directory and completed a small CPU classifier
forward/backward pass using PyTorch 2.15.0+cpu. The two-example smoke run
produced logits of shape [2, 3], finite loss and gradients, and 404 trainable
parameters. The wheel was built with `--no-deps`; it does not verify the
declared minimum PyTorch version or a public package-index installation.

This confirms basic usability of the attributed signature-feature research
prototype. It does not change the status that no distinct KSKBL core has
passed originality review, and it establishes no general learning or speed
claim. Updated the README's stale accelerator/test status and added
`RELEASE_READINESS.md`. At this review checkpoint, no public release had yet
been made, and no software license, citation file, changelog, or formal release
action had been selected. The owner-controlled release and license gates in
the internal project specification remained in effect.

### Update — 2026-12-07

The repository subsequently selected Apache-2.0 OR MIT for first-party
software, CC BY 4.0 for first-party documentation, and CC0 1.0 for first-party
research data. GitHub pre-release `v0.0.1` and the Zenodo record are now
available. The separate data dedication was subsequently removed from the
current tree. Previously released data remains subject to its original terms.
See the [README](../README.md) and [`docs/LICENSE.md`](../docs/LICENSE.md)
for current software and documentation terms.

## Test backlog and execution workflow — 2026-12-06

Added `TEST_GAP_REGISTER.csv` with 54 outstanding validation groups mapped
from the test, benchmark, learning, ablation, hardware, generation, and
deployment requirements in the internal project specification. Each row
records the input/config scope, acceptance criteria, status, priority, blocker,
and intended artifact.
The count is by validation group, not by parameterized test case.

Added `TEST_EXECUTION_WORKFLOW.md` to define protocol freezing, bounded
accelerator probes, reproducible data generation, run metadata, raw artifact
storage, review gates, and status updates. Updated `TEST_COVERAGE.md` to link
the register and workflow. These are plans for unrun tests; no new result or
success status is implied.

## Test completion follow-up — 2026-12-06

Ran the complete test suite in the existing CPU environment and the isolated
CUDA and Intel XPU environments. Results were 148 passed/31 skipped on CPU,
181 passed/1 skipped on CUDA, and 149 passed/30 skipped on XPU. A focused XPU
test verifies truncated-signature CPU parity, state, gradients, and chunked
execution. XPU log-signature, classifier, and E2/E4 sketch probes did not
complete within bounded waits and are recorded as unverified, not as failures
or passes.

Added CPU/CUDA classifier checkpoint round trips and CUDA regression cases
for empty, single, zero, and bounded length-512 paths. Added a synchronized
CUDA core benchmark and repeated the existing three-seed Phase 8 comparison
on the same CUDA device. The benchmark uses four feature cores, two batch
sizes, three sequence lengths, three warmups, and 15 samples per mode. The
learning repeat evaluated six small models under the same 201-update budget.
The KSKBL feature classifiers learned this synthetic task but were slower
than the compact GRU; the result supports no speed or generalization claim.

Pyink, Mypy, and Pylint passed for the new and modified test/benchmark code.
Raw records and scope limitations are documented in `TEST_COVERAGE.md`,
`CUDA_VALIDATION.md`, and `XPU_VALIDATION.md`. The new run records capture
revision `e0676155dad0d4c92494f2c68973ccd6e6501235` with a dirty working tree;
they include source hashes for the measured code.

## Phase 6 follow-up — frozen one-hot compositional recall — 2026-12-06

**Question.** Does the larger compositional recall task become learnable by a
linear readout over the signature features when the token lift is fixed to
an orthogonal one-hot basis?

**Protocol.** Recorded E4_FIXED_ONEHOT_COMPOSITIONAL_RECALL.md before the
run. Used three fresh seeds (20261223–20261225), the existing 1,024/256
train/test group protocol, a 21-dimensional one-hot lift, exact depth-three
signature features, and E4 at R=128,256,512,1024. Extracted final-prefix
features in batches of 16 and trained linear readouts with the existing
full-batch Adam protocol: 301 epochs at learning rate 0.01.

**Implementation and checks.** Added the experiment, raw JSON output, and
tests for the one-hot basis, equal count vectors within each four-example
group, expected feature width, finite values, and downstream readout
backpropagation. The focused tests passed 3/3. The experiment recorded
environment, source hashes, and all per-seed outcomes.

**Results.** Exact depth-three features reached 1.000 mean training accuracy
and 0.4733 mean test accuracy (population SD 0.0362). E4 test means were
0.2894, 0.3177, 0.3717, and 0.4225 for R=128,256,512,1024. At R=1024,
feature/readout width fell from 9,724/38,900 to 1,487/5,952 (84.7% fewer
coordinates and trainable readout parameters), while mean test accuracy
fell 5.08 percentage points. All E4 means exceeded the 25% count-only
reference and increased with width in this tested grid. Dense depth three
fit the training split exactly but retained a substantial test gap.

This is narrow frozen-feature evidence, not a broad performance result. It
does not causally compare fixed versus learned embeddings because it uses
different seeds from the trainable-embedding experiment. It does not change
the prior-art classification: KSig already gives recursive TensorSketch
signature features. Results and hashes are in
results/e4_fixed_onehot_compositional_recall.json.

## Phase 6 follow-up — E4 with trainable embeddings — 2026-12-06

**Question.** Does the recursively sketched third-level signature support
end-to-end training of token embeddings on the existing compositional
associative-recall task?

**Protocol.** Before running the experiment, recorded
E4_TRAINABLE_ASSOCIATIVE_RECALL.md. Used three fresh seeds
(20261220–20261222), 1,024 training key-set groups and 256 disjoint test
groups per seed, 4-dimensional trainable embeddings, no clock channel,
301 full-batch Adam epochs at learning rate 0.01, and fixed E4 maps at
R=8,16,32. Each E4 model started from the same embedding matrix as its exact
depth-three comparator. No hyperparameter tuning followed the experiment.

**Implementation and checks.** Added an experimental classifier wrapper,
the training script, and tests for output/gradient flow, fixed-map
state-dictionary restoration, and paired embedding initialization. The
focused tests passed 3/3. Pyink, Pylint, and Mypy passed for the new Python
files. The script recorded per-seed train/test metrics and source hashes.

**Result.** Mean test accuracy was 0.336 for dense depth three and 0.275,
0.295, and 0.318 for E4 R=8,16,32. Dense depth three scored higher in every
paired seed. At R=32, E4 used 304 trainable parameters versus 432 for the
dense model, a 29.6% reduction, with a 1.79-percentage-point lower mean
test accuracy. Train accuracy remained low (0.290–0.357 across these
conditions), so finite gradients did not translate into strong task fit.
All mean accuracies were above the task's 25% count-only reference, but
three seeds are insufficient for a broad claim.

The fixed-one-hot E4 experiment used a different, much smaller task
construction. Its 0.788 result is not directly comparable with this
trainable-embedding result. This follow-up provides weak capability evidence
and a negative result relative to the exact depth-three baseline; it does
not change E4's attributed prior-art status. Full results are in
results/e4_trainable_associative_recall.json.

## Phase 4–6 follow-up — recurrent third-level TensorSketch — 2026-12-06

**Question.** Can the exact dense third-level signature state be replaced by
a fixed TensorSketch that is updated online and still equals the projection
of every dense prefix?

**Prior art.** Inspected the official full text of Tóth, Dela Cruz, and
Oberhauser, A User's Guide to KSig, arXiv:2501.07145 (2025), Section 3.5,
equations 31–36. It defines the TensorSketch circular-convolution identity
and gives a recursive TensorSketch signature-feature update. This confirms
direct prior art for the recurrence. E4 is an attributed specialization;
the exact allocation of exact levels zero through two and a sketched level
three was not found in that inspected section, which does not establish
global novelty.

**Derivation.** Applying the fixed linear third-order sketch P to the
standard depth-three Chen update and using TensorSketch's rank-one
convolution identity gives the update recorded in the E4 candidate note.
By induction from z_0=0, the state satisfies z_t=P S_t^(3) for every
prefix. This is a standard consequence of signature and TensorSketch
identities, not a new theorem. For fixed P, the explicit combined feature
remains PSD; its inner product is an approximation to the dense kernel.

**Implementation and correctness.** Added an experimental PyTorch module,
fixed-map dense-reference tests, and an experiment/benchmark entry point.
The focused suite reported 9 passed and 1 CUDA-dependent test skipped.
Comparisons covered multiple d,R settings, prefix outputs, input gradients,
chunk continuation, masks and empty chunks, a fixed-map Gram matrix, and
state widths. Pyink, Pylint, and Mypy passed on the three changed Python
files. The full repository suite reported 134 passed and 1 skipped because
CUDA was unavailable. Git's whitespace check passed; it emitted only the
repository's existing line-ending conversion warnings.

**Task result.** On the existing four-key/four-value fixed-one-hot task, with
three mapping splits and the same linear-readout training protocol, dense
depth-three features reached mean held-out accuracy 0.872. Recursive
TensorSketch means were 0.269, 0.345, 0.515, 0.583, and 0.788 for
R=32,64,128,256,512. At d=10,R=512, the recurrent state coordinate count
fell from 1,111 to 623 (43.9%), and trainable readout parameters fell
from 4,448 to 2,496. The small sketch widths reduced state further but
showed materially lower task accuracy. This is narrow synthetic evidence.

**CPU pilot.** On an Intel Core Ultra 7 270K Plus, Windows 11, Python
3.14.7, PyTorch 2.15.0+cpu, with one CPU thread, the script measured
isolated full-sequence feature-core forwards at batch sizes 1 and 8, lengths
16 and 64, with five warmups and 25 timed calls. A scaling slice additionally
tested d=16,24,32 at batch size 1 and length 64. Across all tested shapes and
path dimensions, compressed-state medians were 1.3%–48.5% below those of the
repository's direct dense reference. At d=32,R=128 the coordinate count was
1,185 versus 33,825 and median time was 6.72 versus 13.04 ms. This comparison
is machine- and shape-specific, uses no optimized external baseline, and
includes prefix-output materialization. It excludes training memory,
accelerators, energy, and end-to-end inference and does not establish a
general speed advantage.

**Decision.** Keep E4 experimental and outside the formal core. Record the
recursive sketch as inherited from KSig. Treat selective level allocation
as a project-specific engineering hypothesis with Potential Overlap and
pending human review. Raw data and source hashes are in
results/recursive_signature3_tensorsketch.json; the derivation, source
comparison, and limitations are in the E4 candidate note and prior-art
screen.

## Phase 1 follow-up — randomized signature layers — 2026-12-06

The E2 prior-art search found the official OpenReview PDF for the anonymized
ICLR 2022 submission *Randomized Signature Layers for Signal Extraction in
Time Series Data*. Its full text defines the continuous random-reservoir
state \(dZ_t=\sum_i\sigma(A_iZ_t+b_i)\,dX_t^i\) and describes it as a
low-dimensional random projection of the truncated signature, with linear
readout and time-series classification experiments. This is direct prior art
for compressing signature-derived sequence features. It is broader than
TensorSketch but does not specify E2's exact block map that preserves the
first-level and area blocks while sketching only the symmetric depth-two
block. This reinforces the classification of E2 as a projected-signature
adaptation, not a new compression principle or an equation-level equivalent
of that reservoir.

The OpenReview PDF is anonymized, and its forum page required verification;
the official hosted PDF was accessible. The relationship between this
manuscript and Compagnoni et al.'s arXiv:2201.00384 version was not verified,
so the records are treated as related prior art rather than independent
confirmations. The reported theoretical and empirical results were not
reproduced. The screen is updated in
`research/SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md`, `PRIOR_ART.md`,
`ORIGINALITY.md`, and `SIMILARITY_AUDIT.md`. Human review remains pending.

## Phase 6 follow-up — variable-length order learning — 2026-12-06

Following the research lead's clarification that KSKBL may build on attributed
prior methods, I extended the learning check for E2 without changing its
originality status. The protocol was written before implementation and
execution. It defines a variable-length A-before-B task with random
distractors and reversal-paired samples. Training and test use disjoint
reversal pairs; the test has 1,024 sequences per seed rather than four
examples drawn from the earlier fixed 20-sequence universe.

The depth-two signature, log-signature, and E2 at R=4 and R=8 were trained
under the same three seeds, 201 full-batch Adam epochs, and learning rate
0.03. Log-signature and both E2 settings achieved 1.0 test accuracy for all
three seeds. Exact signature averaged 0.9987, with one seed at 0.9961. E2
R=4 used 11 features and 39 parameters versus 13 and 43 for exact signature;
the established log-signature used 7 features and 31 parameters and also
reached 1.0. Thus E2 matched the exact signature baseline with a slightly
smaller feature width on this task, but did not improve on log-signature.
This does not establish generalization, speed, or originality.

The result is in `results/variable_length_order.json`; the fixed protocol and
interpretation are in `research/VARIABLE_LENGTH_ORDER_EXPERIMENT.md`. The
successful run used Python 3.14.7, PyTorch 2.15.0+cpu, Windows 11, Intel Core
Ultra 7 270K Plus, and one CPU thread. The source hash is embedded in the
result. A first direct-file invocation failed before execution because the
repository package was not on `sys.path`; it generated no data. P223 records
the correct `python -m` invocation. Human review remains pending.

## Phase 2–5 and scoped Phase 6 probe — E2 selective TensorSketch allocation — 2026-12-06

E2 asked whether a fixed feature budget could preserve the exact
antisymmetric path-area coordinates while approximating only the symmetric
rank-one degree-two signature term. The decomposition follows the standard
step-two signature/log-signature identity. Each fixed sketch map is an
explicit feature map, so its Gram matrix is PSD. Under the standard
TensorSketch hash and sign assumptions, its expected fixed-input inner
product recovers the
exact squared endpoint dot product. This expectation is conditional on fixed
inputs; it is not an unbiasedness claim for embeddings optimized against a
sampled map.

For the whole-level CountSketch comparator, the fixed-vector estimator has
the exact variance
\[
\operatorname{Var}(\langle CS_m(x),CS_m(y)\rangle)
=\frac{1}{m}\sum_{i<j}(x_i y_j+x_j y_i)^2.
\]
The derivation expands the sketch inner product into diagonal exact terms and
signed collision terms; independence of the Rademacher signs removes
cross-covariances between distinct unordered coordinate pairs. A test
enumerating every hash/sign assignment at a tiny width matches the identity.
Pham and Pagh's established TensorSketch variance bound also applies to the
quadratic endpoint component in E2 after the one-half feature scaling. The
code reports its RMS upper bound for each fixed-input Gram sweep. The exact
generic CountSketch formula is not an exact TensorSketch variance formula:
exhaustive enumeration at dimension 2 and width 2 gives raw pair variance
804, while naive flattening predicts 648. A regression test preserves this
counterexample and another checks the sampled TensorSketch error against the
published upper bound. These are attributed derivations and verification,
not a new TensorSketch theorem. See P219 and the E2 candidate record.

Across the three 40-map sweeps, sampled E2 RMS divided by the inherited RMS
upper bound ranged from 0.756–1.223, 0.859–1.260, and 0.960–1.203 at path
dimensions 2, 4, and 8. The sampled value exceeded the bound in 4, 10, and
12 of 18 seed/budget conditions per dimension. This finite-sample result is
compatible with an upper bound on expected squared error: the empirical
average over 40 maps can exceed the expectation.

For the whole-level CountSketch comparator, sampled RMS error over 40 maps
divided by the theoretical RMS ranged from 0.887–1.242, 0.926–1.046, and
0.971–1.024 across the three path seeds at dimensions 2, 4, and 8,
respectively. This finite-map check is a code consistency diagnostic only.

Prior-art review found direct TensorSketch-on-signature-feature precedent in
KSig, as well as random signature projections and other signature
compression methods. E2 is therefore an attributed specialization, not a
new core or a Distinct Candidate. The narrower engineering hypothesis was
tested rather than assumed. The budget sweep used path dimensions 2, 4, and
8, sequence length 6, 32 paths per sample, and 40 random maps for each of
three fixed Gaussian path seeds. The crossover was not uniform. At dimension
4, E2 had lower mean relative Gram RMSE on all three path samples at equal
feature widths 27, 43, and 75. At dimension 8, it was lower on all samples at
widths 69 and 101. At dimension 2, E2 was lower on all samples at widths 8
and 20, while the whole-level sketch was lower on all samples at width 68.
This finite sweep shows a dimension- and budget-dependent allocation
tradeoff, not a universal threshold. The feature Gram matrices remained PSD
by construction.

A frozen-feature linear probe on 16 unique one-token paths labeled by the
sign of a two-coordinate product gave E2 and the equal-width full-level
sketch 0.9875 mean test accuracy across 20 repeated 12/4 stratified splits;
K13 gave 0.9750 and E1 0.3750. This checks a tiny symmetric quadratic
interaction only. It does not test order sensitivity, sequence learning,
population generalization, or robustness; the repeated splits reuse the same
finite example set. Runtime was not measured.
An end-to-end event-order classifier then compared K13, E1, and E2 at two
sketch widths on five paired splits of the same 20-sequence universe. Each
condition reached 1.0 accuracy on four held-out examples per seed. E2 with
15 features and 41 trainable parameters matched the K13 21-feature, 53-
parameter baseline and E1's 11-feature, 33-parameter variant. This is a
finite-task capability check, not a broad generalization or accuracy gain.
Focused E2 verification passed 13 tests. The full suite and static checks
reported 107 passed; Pyink left 25 files unchanged, Pylint rated the scoped
targets 10.00/10, and Mypy found no issues in 8 source files. The three
kernel-sweep JSON files include environment metadata, random seeds, aggregate
and per-map errors, and SHA-256 hashes. Runs used Python 3.14.7, PyTorch
2.15.0+cpu, and one CPU thread on an Intel Core Ultra 7 270K Plus. No
latency was measured. The sequence-order run is recorded separately. See
candidates/E2_SELECTIVE_TENSORSKETCH.md,
SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md, and
the four `results/selective_tensorsketch*.json` records.

### Phase 1 prior-art follow-up — depth-two path-signature decomposition — 2026-12-06

Inspected Ghanem and Finkbeiner, *The Shape of a Program: Path Signatures
for Trace-to-Program Induction*, arXiv:2611.13005v1. The official arXiv HTML
text confirms that at truncation depth two the symmetric second-level term
is determined by the first-level increment through the shuffle identity,
while the antisymmetric component is Lévy area. Appendix A.2 compares the
signature and log-signature encoders and reports little accuracy difference
on Karel, List, and RASP, with the log-signature using fewer features.

This source strengthens prior art for E2's mathematical partition and
weakens any general assumption that exact retention of area coordinates
creates a useful feature-budget tradeoff. The paper does not describe
TensorSketch, an explicit sequence kernel, or the exact-area / sketched-
endpoint hybrid. Therefore, it is not evidence of complete E2 equivalence;
it does mean the partition itself cannot be presented as an E2 innovation.
E2 remains an attributed adaptation with Potential Overlap, and its
task-specific engineering value is unresolved. The source's task results
were not reproduced. See
SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md and P220.

### Scoped Phase 6 probe — endpoint and path-area teacher — 2026-12-06

Defined and ran a controlled feature-map experiment after the new prior-art
screen. Its teacher score is the sum of a unit-variance rank-one quadratic
of the path endpoint and a unit-variance projection of the depth-two
log-signature area. Variance normalization follows directly from independent
standard Gaussian increments: the endpoint projection is normal with
variance \(n\), and each area coordinate has variance \(n(n-1)/4\). The
teacher and sketch map were fixed per seed; training and test paths were
independently generated. Each path dimension used 30 paired seeds, 512
training paths, and 2,048 test paths at length 6. Feature widths matched
between E2's exact-area / TensorSketch allocation and a whole-level
CountSketch. The readout used the same training-set standardization and
ridge coefficient for all conditions.

E2 had higher mean test accuracy than the matched whole-level CountSketch at
all four budgets for dimensions 4 and 8. Nominal 95% paired t intervals
excluded zero at those eight settings, but they are unadjusted across 12
comparisons. At dimension 2 the intervals included zero at widths 16 and 32.
The exact full signature had the highest mean accuracy across all tested
dimensions; exact log-signature and symmetric endpoint-only ablations scored
lower. Since the target was deliberately aligned with the feature partition,
these results test a narrow allocation hypothesis only. They do not establish
general sequence-learning utility, computational advantage, or originality.
No third-party result was reproduced. The raw artifact and full protocol are
`results/area_endpoint_allocation.json` and
`research/E2_AREA_ENDPOINT_ALLOCATION.md`; the initial 10-seed pilot is
preserved separately.

The experiment initially exposed a result-summarization bug: condition names
for matched whole-level widths vary by path dimension, so aggregation across
dimensions raised a `KeyError`. The run failed before writing its JSON. The
summary was then grouped by dimension and a regression test added. No failed
or partial result was represented as a successful experiment.

### Phase 1 equation-level follow-up — randomized signature projections — 2026-12-06

Inspected the primary arXiv text for Cuchiero et al., *Discrete-time
Signatures and Randomness in Reservoir Computing* (arXiv:2010.14615v1;
IEEE TNNLS DOI 10.1109/TNNLS.2021.3076777), the OpenReview text for
*Expressive Power of Randomized Signature* (NeurIPS 2021 DLDE workshop), and
Compagnoni et al., *On the Effectiveness of Randomized Signatures as
Reservoir for Learning Rough Dynamics* (arXiv:2201.00384v3; IJCNN 2023).
These works establish random low-dimensional projections of signature-
derived features or state-affine systems and give approximation theory or
reservoir-learning evidence. Their full models are not equation-level
equivalents to E2's TensorSketch kernel.

Writing E2 in the same basis makes the relationship precise. If
\(\phi_{sig}(X)=(1,a,\sqrt2 b,\tfrac12\operatorname{vec}(aa^\top))\), then
\(\phi_{E2,\omega}(X)=\operatorname{diag}(1,I_d,I_q,TS_\omega)\phi_{sig}(X)\),
where \(q=d(d-1)/2\). The degree-two TensorSketch is a linear map on the
symmetric tensor block; E2 applies identity maps to the other blocks. Thus
E2 is a structured block-linear projection of the ordinary depth-two
signature feature map. Its specific block choice is the adaptation under
test, while signature projection, TensorSketch, and the signature/log-
signature decomposition are inherited. The source screen is non-exhaustive
and finds projected-signature family overlap; it does not establish exact
formula-level equivalence to the cited randomized reservoirs or originality
for E2. No existing results were reproduced. See P222 and
`SELECTIVE_TENSORSKETCH_PRIOR_ART_SCREEN.md`.

## Phase 2–6 — E1 log-signature feature-kernel adaptation — 2026-12-06

Starting from the K13 truncated-signature reference, investigated whether
the step-two geometric signature's dependent symmetric coordinates could be
removed while retaining a causal fixed-width state and an explicit PSD
prefix kernel. The degree-two BCH formula gives the compact log-signature
update in first-level and antisymmetric Lie coordinates. The state width is
10 rather than 21 at path dimension four; the induced Euclidean feature
kernel differs from K13's signature kernel, despite exact reconstruction
of the truncated signature state. This changes the linear readout class and
can remove useful symmetric interactions.

Primary-source screening covered signature kernels for ordered data,
Logsig-RNN, the pathsig implementation paper, and LogSig-SSM. These works
establish direct mathematical and model-family prior art for log-signatures
and compact sequence features. E1 is therefore recorded as an attributed
adaptation, not as a Distinct Candidate or original algorithm. No third-party
code, data, figures, weights, or reported results were copied.

Implemented the depth-two recurrence in native PyTorch and tested it against
the K13 tensor-log identity, state reconstruction, causal processing, chunk
composition, masks, gradients, and PSD feature Gram matrices. The full suite
reported 94 passed in 1.25 seconds; Pyink left 21 checked files unchanged,
Pylint rated the scoped targets 10.00/10, and Mypy reported no issues in 8
source files. A paired five-seed toy task gave both K13 and E1 1.0 accuracy
on four held-out examples per seed. E1 used 11 features and 33 classifier
parameters, compared with K13's 21 features and 53 parameters. No latency
claim follows from these counts, and the small repeated splits do not support
a broad generalization claim. See candidates/E1_LOGSIGNATURE_FEATURE_KERNEL.md,
LOGSIGNATURE_FEATURE_KERNEL_PRIOR_ART_SCREEN.md, and
results/logsignature_ablation.json. Phase 1 remains non-exhaustive and Phase
3 has no admitted original core; Phases 4–6 are complete only for these
attributed reference variants and scoped tests.

## 2026-12-06 — attributed signature baseline implementation and checks

Following the research lead's scope update, implemented a native PyTorch
reference baseline for the already-rejected-as-distinct K13 truncated
signature mechanism. The recurrent state uses the standard tensor exponential
of each path increment and Chen concatenation. The model learns token-to-path
increments, optionally appends a unit clock coordinate, masks padded tokens,
and applies a linear classifier to the final explicit feature. This is an
attributed baseline and engineering adaptation; no new signature algorithm
or originality claim is made.

Added tests for the segment tensor exponential, causal prefix outputs,
streaming and chunk equivalence, associative composition, positive-semidefinite
feature Gram matrices, masks, gradients, configuration validation, and the
classifier. The full repository test suite reported 83 passed in 1.26 seconds
on Python 3.14.7 and PyTorch 2.15.0+cpu. The experiment ran on an Intel Core
Ultra 7 270K Plus CPU with 24 logical processors and 50,873,466,880 bytes of
physical memory. Pyink left 15 checked files
unchanged, Pylint rated the implementation, tests, and experiment 10.00/10,
and Mypy reported no issues in 7 source files. Initial check findings
(duplicate module docstring, an uncast PyTorch module return, and excessive
locals in the experiment runner) were corrected before the clean rerun. A
fixed-seed CPU learning check used
16 training and 4 held-out examples from all 20 length-five placements of two
ordered event tokens among three repeated filler tokens. The 53-parameter
model reached 1.0 accuracy on both partitions for seed 20261206. This tiny
single-task result is not evidence of broad generalization or an advantage
over baselines. The JSON records the base Git reference, dirty-worktree flag,
and SHA-256 hashes for the source files used.

Implementation and scope are documented in docs/SIGNATURE_BASELINE.md.
Phases 4–6 are complete only for this attributed reference baseline. Phase 3
remains open; K13 remains rejected as a distinct core, and no independent
extension has yet been established. See the implementation, focused tests,
and results/signature_order.json.

## Phase 1 prior-art follow-up — MaRK operator-conditioning boundary — 2026-12-06

Inspected the official arXiv v3 full HTML and metadata for Omer, Wong, and
Zhao's “MaRK: Markov-adapted Recurrent Kernels for Dynamic Operator
Conditioning in State Space Models” (arXiv:2610.09092v3). Transcribed the
LPV recurrence and Markov parameters, then separated three meanings of
“kernel” in the paper: context-to-operator adapter geometries, the SSM
input-output Markov response, and CART's training-only geometric
token-distance weighting. None was identified as a Mercer kernel on ordered
prefixes that participates in causal inference-time state formation or
prediction. The evaluated Hydra BERT backbone is bidirectional, and the
paper does not claim autoregressive next-token transfer for its smooth
diffusion-time prior. This is adjacent operator-conditioning prior art and a
terminology boundary, not a complete-model equivalence claim. Source-reported
stability and experiments were not independently re-proved or reproduced.
No KSKBL candidate, code, test, or experiment was added.

The research lead clarified that future work need not require a wholly
original algorithm and may pursue attributed adaptations or extensions.
Accordingly, future candidate reviews will separate inherited mechanisms
from a specific, independently testable contribution; this does not
reclassify K0–K18 or permit a renamed reproduction. Added P215 and
cross-indexed the screen. Phase 1 remains non-exhaustive, Phase 3 has no
admitted candidate, and Phases 4–6 remain incomplete. Human review is
pending.

## Phase 1 prior-art follow-up — kernel attention and MinMax recurrence — 2026-12-06

Targeted searches for recent kernelized sequence computation surfaced two
sources not present in the repository indexes: Opazo's arXiv v2 lower bound
for normalized nonnegative kernel attention and Ghriss and Chakraborty's
KATA symmetric-cone attention. The inspected Opazo proof ties its exponential
rank result to Boolean minimum-inner-product retrieval, a three-token
worst-case task, nonnegative normalized scores, a finite feature factor, and
error below one half. It separately distinguishes finite-alphabet
cross-token communication from unrestricted exact-real decoding. KATA's
equations use cone-constrained token features, a key-feature/value state,
and a current-query read; therefore they remain query-addressed and do not
provide the required complete-prefix kernel. Their reported results were
not reproduced.

The same search found Ronca's MinMax Recurrent Neural Cascades (arXiv
v4, accepted at NeurIPS 2026 per the arXiv record). Its max/min affine
recurrence and associative scan are direct adjacent prior art for
address-free recurrent sequence learning and long-range computation, but
the inspected core does not specify an operative positive-definite prefix
kernel. This is a required eventual baseline family, not a KSKBL candidate.
No source code, experiment, or result was copied or reproduced. No candidate
or implementation was opened. K0–K18 remain rejected; Phase 3 has no
admitted candidate; Phases 4–6 remain gated. Human review is pending. See
P213–P214 and the two new prior-art screens.

## Phase 1–2 adjacent theory audit — Generalized Residual Closure — 2026-12-06

Inspected the official arXiv HTML for DongXu Li's *Generalized Residual
Closure: A Unified Theory of Continual Learning and Recursive Self-Improvement*
(arXiv:2612.04596v1, submitted 2026-12-02), including its callable-relation
definition, residual update, finite Hankel–Schur section, stable–plastic
update theorem, algorithm outline, and related-work discussion. The source
uses “kernel” for a persistent callable relation object and derives a
positive-semidefinite response-space matrix \(BP_HB^\top\); neither is
specified as a scalar Mercer kernel on complete sequence prefixes. Its
finite rank-increase identity follows from block elimination under an
invertible Hankel block and is explicitly connected to predictive-state,
spectral system-identification, and weighted-automata methods. Classified
the source as adjacent theory with component-level overlap, not as a
KSKBL-equivalent sequence operator. This review does not assess the paper's
overall originality or all of its cited literature. No candidate, code,
tests, training run, or experiment was added. K0–K18 remain rejected; Phase
3 has no admitted candidate; Phases 4–6 remain gated. Human review remains
pending. See P212 and
`GENERALIZED_RESIDUAL_CLOSURE_PRIOR_ART_SCREEN.md`.

Targeted searches for causal sequence kernels, recursive kernel machines,
and kernel predictive-state filters returned the recurrent kernel machine
and RPSP/PSR families already covered by `KERNEL_CAUSAL_STATE_SCREEN.md`,
along with non-primary summaries. They did not identify another primary
source suitable for a new screen in this pass. This is a bounded search
result, not evidence that no additional prior art exists.

## Phase 1–2 prior-art audit — Streaming Recurrent Memory — 2026-12-06

Resolved the source behind a third-party result that incorrectly associated
a streaming-memory abstract with arXiv:2605.00662. The official ID record is
Joy Bose's *Spiking Sequence Machines and Transformers*; the description
matches Elsayed, Pham, and Mahmood's *Streaming Recurrent Memory*,
arXiv:2610.34833v1. Inspected SRM's official full HTML through its state
construction, update/read equations, streaming-learning motivation, and
limitations.

SRM combines \(H_t=\Lambda(x_t)H_{t-1}+k_tv_t^\top\), readout
\(q_t^\top H_t\), and a separate Householder tracking state. Unrolling shows
that the content read weights historical values through query-to-decayed-key
similarities; therefore it fails the strict Keyless criterion. The separate
tracking state supports noncommuting order-sensitive transitions but does
not replace that read. SRM does not specify a Mercer kernel over complete
ordered prefixes. Its one-step-BPTT motivation is a streaming credit-
assignment constraint not required by KSKBL. Recorded the equation-level
boundary as P211 and corrected P209's source-resolution record. No candidate,
code, test, training run, or experiment was added. K0–K18 remain rejected;
Phase 3 has no admitted candidate; Phases 4–6 remain gated. Human review is
pending.

## Phase 1–2 prior-art audit — Q-Delta and source identity — 2026-12-06

Inspected Park, Kim, and Park's Q-Delta full arXiv HTML (2606.08804v1,
2026-06-07) and the ICML 2026 PMLR record. The gated recurrence can be
written with \(x_t=k_t+\lambda_tq_t\) as
\(S_t=\alpha_tS_{t-1}+\beta_t(v_t-\alpha_tS_{t-1}x_t)k_t^\top\).
This records direct prior art for query feedback in a key-directed delta
write. The prior-state read unrolls to current-query inner products with
time-evolved historical keys, so the model fails the strict Keyless test
even though its persistent state has fixed matrix size. It specifies no
Mercer kernel over complete ordered prefixes and opens no KSKBL candidate.

Independently expanded the non-decayed recurrence in Lemma 3.1. For
\(\tilde e_t=v_t-S_{t-1}x_t\) and \(a_t=k_t^\top x_t\), substitution gives
\(v_t-S_tx_t=(1-\beta_ta_t)\tilde e_t\); the sufficient contraction
condition \(\beta_ta_t\in(0,2)\) follows. The global tracking bound further
depends on uniform contraction and bounded residual drift. This is a check
of the displayed algebra and assumptions, not reproduction of training or
stability experiments.

The literature search also returned an aggregator snippet associating a
streaming-memory description with arXiv:2605.00662. The official record
identifies that ID as Joy Bose's *Spiking Sequence Machines and Transformers*
(submitted 2026-05-01). Searching the distinctive description located
Elsayed et al.'s *Streaming Recurrent Memory* (arXiv:2610.34833v1), which was
then screened separately from its official full text under P211. No mechanism
claim is attributed to Bose's paper. P209–P210 record the identifier check
and Q-Delta audit. No candidate, code, test, training run, or experiment was
added.
K0–K18 remain rejected; Phase 3 has no admitted candidate; Phases 4–6 remain
gated. Human review is pending. See `Q_DELTA_PRIOR_ART_SCREEN.md` and
`PITFALLS.md`.

## Phase 1–2 version follow-up — HLA v1 — 2026-12-06

Inspected the official full HTML for arXiv:2602.12128v1, titled *HLA:
Hadamard Linear Attention*. The v1 source defines an F-factor Hadamard
product of separable query–key scores with a shared query feature map,
different key feature maps allowed across factors, and an additive lifted
context tensor updated by outer products with values. For F=2, expanding the
contraction gives the same unnormalized numerator as the tied-query
subfamily of TLA's two-query tensor operator, under aligned feature maps.
Normalized equivalence additionally depends on matching the feature domain,
causal mask, and denominator rule. HLA v1 was posted 2026-02-12, before TLA
v1 on 2026-09-29; HOLA v2's factor-untied query formulation was posted
2026-11-25. This is version-scoped equation-level prior art, not evidence of
copying or complete-model equivalence. Both mechanisms retrieve historical
values through query–key scores and do not establish KSKBL's required
complete-prefix Mercer kernel. Updated P208 and the existing Hadamard screen
and indexes; added no candidate, code, tests, or experiment. K0–K18 remain
rejected, Phase 3 has no admitted candidate, and Phases 4–6 remain gated.
Human review remains pending. See
`HADAMARD_HIGHER_ORDER_ATTENTION_PRIOR_ART_SCREEN.md`.

## Phase 1–2 prior-art follow-up — factorized higher-order attention — 2026-12-06

Reviewed the current HOLA v2 source and the official arXiv equations for
Based, TaylorShift, and PolySketchFormer. For two score factors,
\((q^{(1)\top}k^{(1)})(q^{(2)\top}k^{(2)})\) equals the inner product of
Kronecker-lifted features. Its causal value-read numerator uses the lifted
linear-attention state \(S_t=\sum_{j\le t}\tilde k_jv_j^\top\); reshaping
the state gives the same rank-one third-order memory operator as TLA under
aligned maps. HOLA v2's general factor-untied form has an exact F=2
score/read intersection under the stated map, dimension, and normalization
conditions, not full-model equivalence. HOLA's tied-query rank bound is a
score-matrix result, not a Keyless sequence-kernel result.

Based and TaylorShift contain the tied quadratic term
\((q^\top k)^2\), but their full second-order Taylor score is
\(1+q^\top k+(q^\top k)^2/2\); the full operator must not be conflated
with its quadratic component. PolySketchFormer supplies prior art for
sketched high-degree polynomial-kernel attention. All reviewed attention
operators address keys to retrieve historical values and do not establish
the project's required positive-definite kernel on complete ordered
prefixes. HOLA v2 was revised 2026-11-25, after TLA v1 (2026-09-29); its v1
full text and mechanism were not inspected, and the current arXiv metadata
has a stale title/abstract relative to its v2 HTML. Recorded P206–P208. No
KSKBL candidate, core implementation, or learning experiment was added.
An isolated NumPy unittest compares direct causal scores with lifted-state
and tensor-state outputs at seed 11 and shape (N=7,d1=3,d2=4,dv=5); it
passed one test at 1e-12 tolerance, with maximum absolute errors
3.552713678800501e-15. Command: `py -m unittest
research.diagnostics.test_factorized_attention_identity`. Environment:
Windows, Python 3.14.7, NumPy 2.5.2. This only checks algebra. Phase 3
remains open and Phases 4–6 remain gated. Pyink was unavailable, so the
diagnostic's source line limit was checked manually.

## Phase 1–2 prior-art follow-up — Triadic Linear Attention — 2026-12-06

A second-pass search after the RunningTensor screen found Triadic Linear
Attention (arXiv:2609.36529v1). Its basic state stores
\(k_t\otimes k'_t\otimes v_t\) and reads with two queries. The explicit
index map \(T[a,e,b]=S[b,a,e]\) converts this recurrence and read exactly
to RunningTensor's \(v_t\otimes k_t\otimes r_t\) formulation when
\(k'_t=r_t\) and \(q'_t=u_t\). Under scalar state decay and matched delta
features/gates, the delta updates also coincide. TLA's per-slice decay is a
broader variant, while the full model designs differ. TLA also identifies
Smolensky's tensor-product representation work and Schlag and Schmidhuber's
2018 recurrent third-order tensor-product model for graph reasoning as
antecedents. The latter is component/family prior art with different
operations and objective; the Smolensky source was not inspected directly.
Both TLA and RunningTensor use query-key scoring to retrieve stored values,
and neither provides the required KSKBL keyless sequence-kernel core.
Recorded P205 and the missed-search-control pitfall. No candidate,
implementation, test, or experiment was added; Phase 3 remains open, and
Phases 4–6 remain gated.

## Phase 1–2 prior-art screen — RunningTensor — 2026-12-06

Reviewed the official arXiv PDF and HTML for RunningTensor
(arXiv:2609.12814v1). The model updates a third-order state with
value–key–address outer products, reads it by contracting two query vectors,
and adds selective forgetting, query-skip gates, and a tensor Delta write.
Order two recovers causal linear attention. The expanded order-three read is
\(\sum_{i\le t}v_i(k_i^\top q_t)(r_i^\top u_t)\), which confirms
query-addressed retrieval of historical values. Under tied feature maps the
score is a tensor-product feature inner product; separate query/address
roles do not establish a symmetric PSD kernel over raw ordered sequences.
State and dense per-token work are cubic in width when all three modes have
width \(W\), even though the recurrence is linear in sequence length for
fixed widths. Recorded P203 and the source metadata mismatch as P204. No
candidate, core code, test, or experiment was added; Phase 3 remains open and
Phases 4–6 remain gated.

## Phase 1–2 screen — innovation-driven Kalman-gain selectivity — 2026-12-05

Reviewed the arXiv v1 full HTML and publisher metadata for KOSS (Wang et al.,
2025; *Information Sciences*, 2026), and the publisher full text for KOSLM
(Tan et al., *Applied Sciences*, 2025). Both use an innovation-derived
Kalman-gain parameterization to modulate a recurrent/state-space update.
KOSS additionally differentiates the measurement update into a continuous
state-space equation, estimates input derivatives with a whole-window DFT,
and describes a segment-wise scan. This is direct prior art for
innovation-driven selective state transitions, but neither source specifies
an operative Mercer sequence kernel. The global DFT derivative also does not
by itself establish strict tokenwise streaming.

Independently checked the claim that the current innovation alone can
determine an exact Kalman gain. In the scalar linear-Gaussian model with
observation variance 1, prior variances 1 and 4 give optimal gains 1/2 and
4/5, while both innovation distributions have full real support. Thus no
deterministic map of one innovation value alone can return the exact gain
across both regimes. This scopes, rather than rejects, learned gain
approximation under a restricted distribution. Added P202, a derivation
screen, and cross-references. No K19 was opened; no implementation, test, or
experiment was added. K0–K18 remain rejected, Phase 3 has no admitted
candidate, and Phases 4–6 remain gated. Human review is pending. See
`KALMAN_GAIN_SELECTIVITY_PRIOR_ART_SCREEN.md`.

## Phase 1 follow-up — causal history embedding prior art — 2026-12-05

Inspected Manjunath, de Clercq, and Steynberg's accepted TNNLS article and
arXiv v4 HTML. For a continuous driven system on compact metric spaces, the
paper defines the unique solution property (USP), which gives a well-defined
complete solution map. Under the theorem's USP and state-input invertibility
assumptions, the history functional \(h\) obeys the input-append relation;
state-input invertibility also makes the previous input recoverable from
successive states. Its Causal Embedding Theorem shows that the pair
\((h(r\overleftarrow{u}),h(\overleftarrow{u}))\) embeds inverse-limit
histories when the input dynamics is a homeomorphism; the RNN construction
learns a deterministic forecasting map on such pairs.

This is direct prior art for broad causal recurrent history representation
and state-pair observables. The article specifies no operative positive-
definite sequence kernel or generic stochastic autoregressive learner, so
it does not establish full-model equivalence to a KSKBL candidate. The exact
real/topological theorem provides no finite-bit memory guarantee; this is
recorded separately from K2's finite-state assumptions. Added P199, P200,
and a focused screen with cross-index updates. During source verification,
corrected an initial acronym expansion: USP is the unique solution property;
UAP is the separately defined uniform attraction property. Recorded this
source-checking pitfall as P201. K0–K18 remain rejected; no
K19 was opened, and Phases 3–6 remain gated. No code, tests, or experiments
were added or run. Human review remains pending. See
`CAUSAL_EMBEDDING_PRIOR_ART_SCREEN.md`.

## Phase 1 prior-art audit — kernel Bayes filtering — 2026-12-05

Inspected Fukumizu, Song, and Gretton's JMLR 2013 paper and Xu et al.'s
ICML 2022 importance-weighted KBR paper at equation level. The former derives
kernel Bayes' Rule for posterior mean embeddings and applies it to
nonparametric state-space filtering; the latter supplies a causal Kernel
Bayes Filter with latent-state feature coefficients updated through
observation and transition conditional operators. The state is a weighted
sum over training latent-state supports. A pullback inner product on
filtered embeddings is positive definite, while the operative filter uses
the conditional kernel update itself. The fixed training support set is
separate from active-stream token history, but coefficient and Gram storage
scale with support count. This is direct family-level prior art for
recursive kernel belief states, not a generic autoregressive predictor or
a complete-model equivalent to K0–K18. It also clarifies that K1's
one-step marginal counterexample is overcome only with additional
conditional/joint information and latent-Markov assumptions. Added P198 and
cross-references. No candidate, implementation, test, or experiment was
produced; source code, data, and figures were not copied. See
`KERNEL_BAYES_FILTER_PRIOR_ART_SCREEN.md`.

## Phase 2 equation-level audit — K2 resource bound — 2026-12-05

Rechecked `candidates/K2/RESOURCE_BOUND.md` against its exact rational
witness and targeted test source. Under the stated fixed-horizon,
worst-case, deterministic-encoder assumptions, the strict `2 epsilon`
packing lower bound follows directly from the decoder's shared output law
and the metric triangle inequality. The point-mass minimax radius
`1 - 1 / ceil(J / M)` is correct for `1 <= M < J`: each encoder
cluster of size `s` has optimal TV radius `1 - 1 / s`, and balanced
partitioning minimizes the largest cluster. The source code's ceiling and
`Fraction` arithmetic implement that expression for positive integer
inputs. The existing test checks the arithmetic and finite assignment
enumeration, not the analytic minimax or general packing proofs; no test was
rerun in this audit.

The log-loss corollary uses the natural-log Pinsker constant correctly, and
its bit-loss conversion multiplies the excess by \(\ln 2\). The recursive
continuation conclusion is valid only after assuming a deterministic
state-only update and equal context; comparing conditional future laws also
requires both extended histories to be valid and the uniform guarantee to
cover them. It proves a necessary non-merging condition, not update
existence. The \(b\)-bit claim requires fixed-length codes and counting all
history-dependent side information; a finite number of real-valued
coordinates alone is not a bit bound. These qualifications are present in
the K2 record. No substantive proof or implementation mismatch was found.
K2 remains rejected as a standard metric-packing constraint, not a new
KSKBL theorem or candidate. See `candidates/K2/RESOURCE_BOUND.md` and
P19.

## Phase 1 follow-up — online KKL-KPCA prior art — 2026-12-05

Inspected Wentao Tang's 2023 AIChE Journal publisher record and accessible
preprint at equation level, including the causal KKL observer, Gaussian
kernel-PCA coordinate map, novelty residual, dictionary insertion and
inverse-Gram update, gradient-flow coefficient rule, and the conditional
finite-dictionary argument. Checked Honeine's online KPCA publication and
adjacent KKL-PCA and KKL-KCCA observer papers. Independently derived the PSD
prefix-kernel pullback, support separation for the Gaussian novelty test,
and a Euclidean packing bound conditional on a compact post-transient
observer-state set. The online kernel read compares the current state with
supports collected from the active stream, but outputs KPCA coordinates
rather than the past observations as values. Therefore the exact project
Keyless classification is Potential Overlap pending human review. This is
specific direct precedent within the broader kernel state-space sequence
family already screened in the repository; it is not a generic sequence
predictor and not a complete-model equivalence to K0–K18.
Added P196 and cross-references. No candidate, core code, tests, or
experiments were produced; no source code, data, or figures were copied.
See `KERNEL_KKL_KPCA_ONLINE_PRIOR_ART_SCREEN.md`.

## Phase 1 follow-up — kernel KKL observer prior art — 2026-12-05

Inspected Tang's arXiv:2509.20596v2 full HTML, including the discrete KKL
observer definition, fixed-dimensional bidiagonal recurrence, injectivity
theorem, Koopman/RKHS representation, KRR objective, inference-time
readout, data regimes, error analyses, and Lorenz study description. For a
finite observed prefix \(u=(y_1,\ldots,y_\ell)\), independently wrote the
causal feature lift
\(\Psi(u)=\sum_{j=1}^{\ell}A_\beta^{\ell-j}b_\beta y_j\). Composing the
paper's Mercer kernel with this map gives a PSD prefix kernel because every
finite Gram matrix is a state-space kernel Gram matrix. The kernel is
operational in the physical-state readout. The KRR support set is
dataset-level memory, distinct from per-stream history, and its read is not
support-free. At order one, the KKL recurrence reduces exactly to K0's scalar
exponential accumulation after the invertible scaling \(s=z/(1-\beta)\),
with \(\lambda=\beta\). This is update-level overlap only; the KRR observer
readout is not K0's identity readout.

This is broad mechanism-family prior art under the repository's operational
criteria, not a generic next-token model. This screen does not decide
equivalence to any individual K0–K18 candidate. It rules out claiming causal fixed-size observer state
plus kernel ridge readout as a new broad combination. Added P195 and
`KERNEL_KKL_OBSERVER_PRIOR_ART_SCREEN.md`; no candidate was opened, no core
code or test was added, and no source experiment was reproduced. K0–K18
remain rejected; Phase 3 has no admitted candidate; Phases 4–6 remain
incomplete. Human review is pending.

## Phase 1 follow-up — contracting recurrent observers — 2026-12-05

Reviewed Andrieu et al.'s full arXiv v1 PDF for a recent recurrent-state
observer result. The paper proves that, under differential observability,
sufficient latent dimension, input-to-dynamics injectivity, and a local
filter-rank condition, a contracting observation-driven latent flow induces
an injective state-to-latent map. It also analyzes an Euler residual-RNN
implementation and identifies a gain/sampling tradeoff. The theorem proves
existence of suitable parameters; the paper notes that enforcing the rank
condition during training is nontrivial.

Independently checked the apparent relation to P125. The observer contracts
latent trajectories that receive the same observation path. The P125 bound
compares states after the same arbitrary future input suffix. Distinct
physical states generally generate distinct observation paths, so the
observer result does not contradict the recall bound. It also does not prove
arbitrary payload recall after an uninformative shared suffix. The source
contains no operative positive-definite sequence kernel and is not a KSKBL
candidate. Added P194, the focused prior-art screen, and cross-references. No
K19, code, test, or experiment was added; reported results were not
reproduced. K0–K18 remain rejected, Phase 3 has no admitted candidate, and
Phases 4–6 remain incomplete. Human review remains pending.

## Phase 1 equation audit — NvoFDE variable-order operators — 2026-12-05

Inspected the official AAAI-25 NvoFDE equations for its variable-order
Caputo derivative (Eq. 6) and variable-order fractional integral equation
(Eq. 7). The paper explicitly notes that the general time-dependent-order
branches differ. Independently set \(x(t)=t\) and
\(\alpha_\varepsilon(t)=a+\varepsilon t\), evaluated the Caputo derivative,
and differentiated the candidate inverse composition at \(\varepsilon=0\).
The beta/digamma calculation gives
\(G'(0)=-\frac{a}{2}(\psi(2)+\frac12)\ne0\), so the constant-order
inverse identity does not hold generically. A high-precision quadrature and
centered-difference calculation was used as a sanity check with a
reproducible diagnostic script; the analytic derivation is the proof.

This does not invalidate Eq. 7 as a separately defined model and does not
contradict the paper's caveat. It means the Eq. 6 L1 discretization and Eq. 7
ABM discretization are not interchangeable without additional assumptions.
Added P193, `NVOFDE_VARIABLE_ORDER_OPERATOR_AUDIT.md`, and isolated
diagnostic `diagnostics/nvofde_variable_order_inverse_witness.py`. No
KSKBL candidate, core code, test, or learning experiment was added; no
reported result was reproduced. K0–K18 remain rejected, Phase 3 has no
admitted candidate, and Phases 4–6 remain incomplete. Human review remains
pending.

## Phase 1 prior-art timing and mechanism audit — LOFT-RNN — 2026-12-05

Screened LOFT-RNN's publisher record, Crossref metadata, KFUPM record, and a
dated secondary abstract page. The article is assigned to a January 2027
volume, but Crossref records an August 2026 DOI deposit and the secondary
page is dated August 22, 2026; no publisher online-first date was verified.
I therefore record the chronology as unresolved and do not use the future
volume date as proof of first availability.

At mechanism level, the abstract describes a bounded fractional order
conditioned on the current hidden state and input, a Caputo L1 history
discretization, and direct untruncated-history cost \(O(N^2d)\). The earlier
NvoFDE paper (AAAI-25, 2025) already makes fractional order depend on time
and hidden features and integrates past hidden features; Huang et al. (2020)
already study variable-order fractional discrete-time recurrent neural
networks. This is adjacent component-family overlap, not complete-system
equivalence. A fractional lag operator is not automatically a PSD sequence
kernel, and the accessible material does not establish a Mercer sequence
kernel or KSKBL's operational kernel role.

Direct LOFT-RNN full-text access failed. Its full Keyless status, all
equations, code, and results remain unaudited. No K19 or other candidate was
opened, and no code, test, or experiment was added or run. K0–K18 remain
rejected; Phase 1 remains targeted and non-exhaustive, Phase 3 has no
admitted candidate, and Phases 4–6 remain incomplete. Added P192 and
`LOFT_RNN_PRIOR_ART_AUDIT.md`; human review remains pending.

## Phase 1 prior-art and causality audit — Echo — 2026-12-05

Inspected Sridhar and Johansen's primary arXiv v1 HTML for Echo, including
its key/query projections, linear-kernel ridge sufficient statistics,
cross-temporal covariance, whitened operator, causal chunk training,
inference state, and sequence-maximum normalization. Checked the CAIS 2026
publication metadata and DOI. Echo is strong adjacent prior art for
constant-state kernel-ridge key-value retrieval, but its explicit
query-to-key read fails KSKBL's strict Keyless condition. No full-model
equivalence to K0–K18 is asserted.

Independently derived the dependence of the ridge readout on the shared
maximum norm and built an exact-rational scalar witness for both the stated
K=0 readout and default K=2 filter. A later key changes an earlier query's
head output while leaving its exclusive-prefix statistics fixed. Also
checked the rescaling degrees: the Gram and cross-temporal data terms are
quadratic in inverse scale, while value-key covariance is linear and the
ridge identity term remains fixed. Added P191,
`ECHO_PRIOR_ART_CAUSALITY_AUDIT.md`, and a standalone diagnostic witness.
The result is limited to the published equations; the official code,
reported experiments, and full trained architecture were not reproduced.
No K19, core code, KSKBL test, benchmark, or learning experiment was added.
K0–K18 remain rejected; no candidate passed the originality gate, and
Phases 4–6 remain incomplete. Human review remains pending.

## Phase 1–2 screen — decay-aware recurrent-state quantization — 2026-12-05

Audited DAMP's arXiv v2 equations for the GDN/KDA recurrent state, local
quantization residual, exact accumulated-error recursion, and per-channel
decay score. Independently derived \(\Delta_t=A_t\Delta_{t-1}+R_t\) and its
unrolled matrix-product form. Under normalized keys, \(0<\beta_t<1\), and
diagonal decays with operator norm at most one, derived the standard
nonexpansive bound \(\|\Delta_t\|_F\leq\sum_i\|R_i\|_F\). The paper's
finite-horizon score is an empirical allocation heuristic because its
scalar decay product does not represent the full key-dependent, channel-
coupled transition product. The underlying GDN/KDA readout uses a current
query to retrieve key–value associations and is not Keyless under the
repository definition. Added a prior-art screen and P190. No candidate,
implementation, test, or experiment was added, and no reported result was
reproduced. See `RECURRENT_STATE_QUANTIZATION_PRIOR_ART_SCREEN.md`.

## Phase 1 follow-up — finite-state and primal QRC feature realizations — 2026-12-05

Reopened the supplementary equations of Wang's arXiv:2610.34430v1 after
noticing that the initial screen covered the dual scalar-kernel readout but
had generalized its support dependence too far. Eq. S2.1 supplies the exact
finite-device state update \(M_t=V[J_{u_t}+\Psi_{u_t}(M_{t-1})]V^\dagger\).
The centered Hermitian state has at most \(D^2-1\) real coordinates; the
paper's Sec. S5 reports a \(p=D^2\) finite feature solver, and Sec. S4 gives
the associated linear readout. This is a fixed-size, support-independent
finite-reservoir predictor after fitting. The separate recursive feature
map in Eq. S4.2 has width \(p_t=r_b+r_ap_{t-1}\); for the paper's generic
local ranks \((2,3)\), \(p_t=3^t-1\), which is 6,560 at length eight and is
not bounded for unbounded sequences. The state Gram is the inference-time
kernel and the state update has no token-addressed query-key read, so this
finite-reservoir learner satisfies the project's broad Keyless, Sequence,
Kernel-Based, and Learning descriptors. This makes the broad category
established prior art, without proving equivalence to an unspecified
classical KSKBL core. The dual kernel solver remains support-indexed, but
that fact does not characterize the primal alternatives.
Corrected the source screen and summary records, and added P189. This is a
prior-art correction only: no candidate was opened, no experiment was
reproduced, and no code or data was copied. K0–K18 remain rejected; Phases
3–6 remain incomplete. Human review is pending.

## Phase 1/2 direction screen — initial-state sensitivity kernel — 2026-12-05

Defined the terminal-state sensitivity feature \(J_u=DF_u(s_\star)\) and
proved that its Frobenius Gram is PSD by the feature-map identity. Derived
the exact additive LTI result \(J_u=A^N\), with content blindness for
same-length sequences, and derived the value-independent input Jacobian for
that class. Compared the feature's derivative variable with Tino's
state-induced temporal kernel, the parameter-gradient RNTK, and Graves's
sequential-Jacobian diagnostic; no exact equivalence was asserted. Rejected
the bare direction before K19 because
the feature alone specifies neither a causal learning rule nor an
inference-time kernel operator. This does not classify all nonlinear
sensitivity constructions. Added P188. No code, tests, or experiments were
run.

## Phase 1–3 follow-up — online RKHS learning over causal prefixes — 2026-12-05

Revisited the existing bounded-support kernel-classifier boundary P106 at
the equation level. For a PSD kernel over complete prefixes \(u_t\), derived
the standard regularized RKHS gradient update and its growing representer
expansion. Compared truncation and sparse bounded-memory updates against
Kivinen et al. (NIPS 2001), Cheng et al. (NeurIPS 2006), and He–Kwok
(2014). An explicit finite-dimensional feature map yields ordinary online
linear optimization. The generic learner does not itself define a distinct
causal state operator. A support set's Keyless status depends on what it
stores and reads, so no blanket classification is made. Added P187 as a
refinement of P106, not a new KSKBL candidate. No code, tests, experiments,
or benchmarks were added or run. K0–K18 remain rejected; Phase 1 and Phase 3
remain open; Phases 4–6 remain incomplete. Human review is pending. See
ONLINE_RKHS_PREFIX_LEARNING_BOUNDARY.md.

## Phase 1–3 direction screen — rolling fingerprint sequence kernel — 2026-12-05

Started from the resource question of whether a fixed-bit causal prefix
summary can define a useful PSD similarity over ordered token histories.
Derived the finite-field Horner fingerprint and proved the collision kernel
PSD by representing each fixed-seed collision indicator as a one-hot inner
product. For distinct fixed words over a finite alphabet encoded by nonzero
field elements, collision is a root of a nonzero difference polynomial,
giving the degree-over-field-size bound. This bound is not robust to
seed-adaptive inputs and weakens for long words relative to the field size.

Compared polynomial fingerprints with Karp–Rabin, hashed kernel computation
with Shi et al.'s Hash Kernels, sequence-kernel construction with
Király–Oberhauser, and random string features plus linear learning with
Wu et al.'s RSE. The screen finds component overlap and an underspecified
learning rule, but no evidence of exact complete-model equivalence to a
single cited work. It rejects the direction before K19 registration because
it contributes no distinct learner or capability theorem. Added P186 and
cross-indexed the screen. No code, tests, experiments, or benchmarks were
added or run. K0–K18 remain rejected; Phase 1 and Phase 3 remain open;
Phases 4–6 remain incomplete. Human review is pending. See
ROLLING_FINGERPRINT_SEQUENCE_KERNEL_SCREEN.md.


## 2026-12-04 — Phase 0 inspection and K0 audit

### Question

Can a minimal causal recurrence meet fixed-state and linear sequence-work
constraints without importing a distinctive mechanism from another model?

### Environment

- Operating system: Windows 11, build 26200.
- Python: 3.14.7.
- PyTorch: 2.15.0+cpu, installed in the repository's ignored .venv.
- CPU: Intel Core Ultra 7 270K Plus.
- CPU capability: AVX2; 24 logical processors.
- Physical memory: 47.4 GiB.
- Devices reported by Windows: Intel Graphics and NVIDIA GeForce RTX 5080.
- Device verification: CPU reference run completed; CUDA and XPU unavailable
  in the installed CPU-only PyTorch build; accelerators not tested.
- Git: repository not initialized; commit ID unavailable.
- Repository inputs: internal project specification only.
- License: none found.

### Derivation and prior art

K0 uses the elementary per-channel recurrence

    s_t = λ ⊙ s_(t-1) + x_t,  y_t = s_t.

It requires D multiply-add pairs per token and stores BD state values per
layer for a batch of size B. It is a diagonal LTI state-space system and is
therefore not an independent architecture. Its normalized cumulative-sum
boundary is also related exactly to causal average attention. The candidate
was rejected as a KSKBL core before implementation; its reference code is
diagnostic only.

The surrounding minimal design space was screened independently. An
equal-weight sum is order-insensitive, and its normalized causal form is the
average-attention operation. A content-dependent decay changes the fixed LTI
system into an input-dependent recurrent system, overlapping established
gated RNN and selective-SSM families. An additive key-value outer-product
state overlaps linear-attention and fast-weight memory families. These
transformations are not being advanced as new candidates; any future proposal
must identify a research contribution beyond these established mechanisms.
The primary-paper comparisons and their access limits are in PRIOR_ART.md.

### Implementation and experiment

The diagnostic reference implementation is in
kskbl/candidates/constant_decay.py. The expanded suite has 41 passing cases,
covering explicit recurrence checks across dimensions and dtypes, causality,
step/chunk/full-sequence equivalence from zero and nonzero states, chunk-boundary
and gradient equivalence, the exponential-smoothing rescaling identity,
channel independence, empty chunks, state reset, batch independence,
non-contiguous inputs, finite long-sequence accumulation, single-token and zero
inputs, state-dictionary round trips, input and parameter gradients, and
invalid shapes, devices, dtypes, sizes, and decay values. CPU float16,
bfloat16, float32, and float64 execution was exercised for recurrence
behavior; this is not a mixed-precision performance or training experiment.

The final test run reported 41 passed. Pyink reported seven files unchanged,
Pylint scored the checked source at 10.00/10, Mypy reported no issues in seven
source files, and pip check found no broken requirements. The test run emitted
a PyTorch warning because NumPy is absent; this code does not use NumPy.

The synthetic lag-one probe used seed 20261204, 128 training sequences and 32
held-out sequences, each of length 64 and width one. Adam trained three
parameters for 160 steps. The learned decay was 0.17546. Held-out MSE was
0.030084, compared with 0.997337 for a zero predictor. One run on one seed is
only a sanity check; no architecture comparison or performance claim follows.
The measured training time was approximately 0.22 seconds on CPU and is not a
latency benchmark.

Raw measurements and environment metadata are in results/lag_one_cpu.json.
The experiment uses no external dataset. The repository still has no Git
metadata, so the commit ID is unavailable.

The interim technical report in docs/WHITEPAPER.md was drafted from these
records. It is a Phase 0 research note, not a publication-ready architecture
paper, and makes no claim beyond the recorded evidence.

### 2026-12-04 — Additional originality review

The recurrence was checked against primary sources for classical exponential
smoothing, diagonal linear recurrent networks, diagonal state-space models,
and Mega's moving-average sequence mechanism. Brown and Meyer (1961) define
the recursive exponential smoothing family; Gupta, Mehta, and Berant (2022)
give a diagonal linear RNN sequence model; Gu et al. (2022) analyze diagonal
SSMs; Ma et al. (2023; preprint 2022) use an exponential moving average in a
sequence architecture. Lei et al. (2017) derive recurrent neural modules from
sequence kernels.

For K0, set α = 1 − λ and transform the state to mₜ = α ⊙ sₜ. Then

    mₜ = α ⊙ xₜ + (1 − α) ⊙ mₜ₋₁.

Since α is nonzero, this is an invertible per-channel state and output scaling
of simple exponential smoothing. Together with A = diag(λ), B = I, C = I,
D = 0, this establishes substantive mathematical equivalence for the core
filter, not plagiarism or code copying. More specifically, the n = 1,
identity-map specialization of Lei et al.'s String Kernel NN recurrence
matches K0 exactly, including its learned constant-decay vector. K0 remains
rejected as a KSKBL core. The complete String
Kernel NN, Mega, S4D, DLR, and Average Attention architectures are not claimed
to be identical to K0. Human review remains pending, and this targeted search
does not establish global novelty for any future candidate.

### 2026-12-04 — Candidate-family screening

The search also maps several tempting low-cost constructions to established
families. A fixed affine state transition is an LTI state-space or linear RNN
system. A shared kernel feature map with recurrent sufficient statistics is
linear attention. An additive outer-product memory is covered by fast-weight
formulations. Making transition or write parameters input-dependent is already
a central selective-SSM design direction. An associative scan over affine
token maps supplies a parallel algorithm, not a distinct sequence mechanism.

These mappings are exclusion tests, not a proof that all possible mechanisms
have been searched. No new candidate has yet passed them. The next candidate
must start from an explicit learning problem and derive a mechanism that is not
just a parameter restriction, kernel feature-map rewrite, gate substitution,
or module deletion of these families. Candidate status remains Pending until
its equations and primary-source search are reviewed. The derivations and
structural tests are in research/DESIGN_SPACE.md.

### Open questions

- Search broader prior art, including other fixed-state kernels and recurrence
  parameterizations.
- Read primary-paper full text for all closest candidates before any publication
  decision.
- Derive a different candidate from an independently justified problem if it
  offers research value beyond reparameterizing a known recurrence.
- Obtain human review from the project owner.

### 2026-12-04 — Kernel-recurrence prior-art expansion

The search was expanded after reviewing the primary NeurIPS 2019 paper
*Recurrent Kernel Networks*. Chen, Jacob, and Mairal derive a recurrent
feature computation from a relaxed substring-kernel dynamic program that
allows gaps and learns a finite-dimensional kernel approximation. This is
not K0's update, but it is a direct prior-art constraint on new sequence
kernels implemented as recurrences.

The primary arXiv HTML for *Kernel Ridge Attention: Nonlinear Memory with
Selective Forgetting* (arXiv:2611.23896v1, submitted 2026-11-18) was also
inspected. It derives covariance-guided recurrent writes from recursive ridge
regression and reports a temporal-kernel interpretation and associative block
maps. This is a recent preprint and its experimental claims were not
independently reproduced. It is not mathematically equivalent to K0, but it
precludes treating covariance-aware recursive kernel memory or kernel/recurrence
duality as an unoccupied design direction.

The candidate-admission gate in research/DESIGN_SPACE.md now requires an
explicit problem, an independent derivation, a mechanism-separating invariant
or capability, equivalence checks, and a falsifiable minimal experiment.
Passing the gate would remain provisional, not a proof of global originality.

### 2026-12-04 — Second-stage kernel and recurrence review

The review read the mechanism sections of Liang et al.'s NeurIPS 2019
recurrent-kernel-machine paper. Its linear-kernel memory update is

    c_t = σ_i² \tilde{c}_t + σ_f² c_(t-1)
    \tilde{c}_t = \tilde{X} x_t + \tilde{H} h'_(t-1).

Setting \tilde{H} = 0, matching σ_i²\tilde{X} = I, and tying K0's decay to
the scalar σ_f² recovers K0's shared-decay case. This is an exact subfamily
relation, not an identity between K0 and the full RKM model. The same paper
derives an LSTM-like model by making input, forget, and output gates dynamic;
therefore, a simple input-dependent decay substitution is not a sufficient
novelty argument.

The extended screening also recorded recursive kernels from reservoir
computing (Hermans and Schrauwen, 2012), GP-LSTM kernels (Al-Shedivat et al.,
2017), recurrent-kernel sequence feature maps (Chen et al., 2019), kernel-based
associative memory (Iatropoulos et al., 2022), temporal restricted kernel
machines (Pandey et al., 2022), biological sequence-kernel guarantees (Amin
et al., 2025), and fixed-point parallelization of dense RNNs (Movahedi et al.,
2025). The sources and scope labels are in research/PRIOR_ART.md. These works
do not all implement K0 or one another; they establish more exclusions for
future candidate designs.

No new KSKBL mechanism was accepted in this pass. No algorithm code changed;
this pass changes the prior-art map and the evidence required before a new
candidate can be implemented as a core.

### 2026-12-04 — Continued prior-art screening and overlap tests

The literature search and repository work proceeded in the same pass. Primary
records were checked for Lattice (arXiv:2504.05646, v2), Online HiPPO Sparse
Variational Gaussian Processes (NeurIPS 2025), and MaRK (arXiv:2610.09092,
v3). The SelectLTI primary OpenReview PDF had been inspected in the preceding
pass, but its endpoint required browser verification when rechecked. Access
limits and candidate implications are recorded in research/PRIOR_ART.md.

The comparison produced four scope constraints. Orthogonal state writes and
chunkwise memory compression have direct precedent in Lattice. Online
projection-based recurrent kernel memory has GP precedent in OHSVGP. Lightweight
input-dependent gates around a fixed LTI core have direct precedent in
SelectLTI. Context-conditioned changes to SSM operators and their temporal
kernels have precedent in MaRK. None of these models is asserted to be
mathematically equivalent to K0. They do make several tempting variants
insufficient as originality arguments on their own.

To make the known K0 overlaps executable, tests/test_prior_art_equivalence.py
now compares K0 against two explicit equation-level special cases: the n = 1,
identity-input-map String Kernel NN recurrence and the tied-scalar-decay linear
recurrent-kernel-memory update. The tests verify those mathematical subcases;
they do not show that K0 is original or validate a new candidate.

Validation on the local CPU environment:

- Pyink reformatted tests/test_prior_art_equivalence.py successfully.
- Pyink check: eight Python files would be left unchanged.
- Pytest: 43 passed in 2.34 seconds.
- Pylint on kskbl, tests, and experiments: 10.00/10.
- Mypy: no issues found in eight source files.
- PyTorch emitted one environment warning because NumPy is not installed.
- No accelerator, performance, or learning-capability experiment was run in
  this pass.
- The repository has no Git metadata, so a commit identifier is unavailable.

No new algorithm candidate was accepted. K0 remains rejected. This is a
process finding, not a claim that the search has proved global novelty or
exhausted the prior art. The next core design must start from a concrete
learning problem and a derivation that distinguishes it mathematically from
the reviewed mechanisms before a candidate implementation is admitted.

### 2026-12-04 — Iterative search and pitfall controls

The owner requested iterative literature search, mathematical exploration,
argument, and drafting. This supersedes the sequential-only workflow note
recorded earlier in this log. New derivations and prototypes must remain
isolated and Pending Review while comparison continues; any overlap found
requires rejection or redesign. No candidate is accepted by this workflow
alone.

The expanded search discovered four directly relevant records. Keyless
Attention (Gao and Xu, arXiv:2606.21848v3) replaces a separate key projection
with a value-space routing map, but still uses queries, pairwise softmax
attention, and a value-only cache. This is direct prior art against claims
based solely on removing the key projection or using “keyless” as the novelty
argument; it is not the K0 recurrence. Interdomain Attention (Kiyohara et al.,
arXiv:2605.24330v2) combines kernel query/key features with SSM-compressed
recurrent state and query-conditioned readout. Contextual Priority Attention
(Ben Khaled and Monticolo, Scientific Reports 2026) uses a global context,
token priority scores, and sparse aggregation. MemSizer (Zhang and Cai, EMNLP
2022) uses compact source representations and parametric memory keys. The
primary texts and records are summarized in research/PRIOR_ART.md.

These findings were recorded as individual failure modes P05, P06, P09, and
P10 in research/PITFALLS.md, alongside the earlier K0, gating, scan,
compression, provenance, and evidence traps. The checklist requires each
candidate cycle to address every relevant pitfall explicitly. This improves
traceability and reduces repeated errors; it cannot guarantee that every
unknown prior work has been found.

No new algorithm implementation was written in this documentation update.
K0 and its equation-level regression tests remain rejected-candidate audit
artifacts. No KSKBL core candidate has passed review, and no absolute global
originality guarantee is claimed. Only documentation changed in this update;
the code tests were not rerun.

### 2026-12-04 — K1 predictive-sufficiency hypotheses

#### Research question

Can causal predictive sufficiency and bounded information storage determine a
new kernel-based sequence computation operator that satisfies KSKBL's
keyless and streaming goals?

#### Independent derivation

The K1 record started from three properties rather than a proposed recurrence:

1. Preserve the conditional law of the next \(m\) observations.
2. Compress history under a bound on retained information while controlling
   predictive log loss.
3. Preserve all finite-horizon future laws using the coarsest exact history
   equivalence relation.

The operational KSKBL terms and candidate admission requirements are now in
research/FOUNDATIONS.md. The project-specific Keyless definition excludes
token-address lookup by query-to-key matching; it is a scope definition, not
an originality claim. A kernel-based candidate must specify a positive
definite kernel or an equivalent feature map used in its core.

#### Mathematics and adversarial findings

For hypothesis 1, a characteristic kernel mean embedding is injective over
the selected family of finite-horizon conditional laws, assuming its
conditional Bochner expectation exists. This proves only finite-horizon
sufficiency. An exact counterexample shows that the marginal one-step
embedding is not recursively closed for arbitrary processes: two observable
histories have the same next-symbol law \((1/2,1/2)\), but after the same
observed zero their continuation laws are \((1,0)\) and \((0,1)\).

The counterexample has two contexts with joint future laws

    Q_0 = [[1/2, 0], [0, 1/2]]
    Q_1 = [[0, 1/2], [1/2, 0]].

Its exact PyTorch implementation is isolated in
research/candidates/K1/finite_horizon_counterexample.py. The tests verify
normalization, identical one-step delta-kernel embeddings, and different
conditioned continuations. This is an existence counterexample to the
specified state-only update, not a trained model or a general lower bound on
all finite-state architectures.

For hypothesis 2, for a discrete future target with finite conditional
entropies and the Markov condition \(Z-H-F\), excess optimal log-loss is

    H(F | Z) - H(F | H) = I(H; F | Z).

Adding a retained-information budget \(I(H;Z)\) yields predictive
rate-distortion / past-future information bottleneck. The objective therefore
has direct prior art. A streaming update constraint was not solved.

For hypothesis 3, the quotient by equality of every finite conditional
future law is exact predictive sufficiency and is established by predictive
state and causal-state work. It supplies no estimator or finite-precision
implementation by itself.

Primary source texts and the access status are recorded in
research/PRIOR_ART.md. Closest work includes HSE-PSRs and PSRNNs for predictive
kernel states, conditional RKHS embeddings for dynamical belief states,
predictive rate-distortion, and recursive conditional kernel mean embedding
estimation. The search remains targeted. The Shalizi and Crutchfield paper
was inspected at record/abstract level; the Marzen and Crutchfield full text
was not accessible in this pass.

#### Decisions and constraints learned

- K1-A is rejected as a core proposal: its representation principle
  substantially overlaps HSE-PSR/PSRNN work, and the marginal state lacks a
  universal closed update.
- K1-B is rejected as a novel objective: it is PRD/past-future IB.
- K1-C is rejected as a new representation: it is the established
  PSR/causal-state quotient.
- No K1 operator, network layer, training method, or performance claim was
  accepted.
- Hidden width is not a memory bound without precision, encoding, stability,
  and regularity assumptions. Information rate, bytes, FLOPs, and latency must
  remain distinct.
- Pitfalls P16–P18 were added to prevent repeating the predictive-state,
  information-bottleneck, and state-capacity errors.

#### Verification and limits

The focused pytest command for tests/test_k1_finite_horizon_counterexample.py
reported 5 passed in 3.76 seconds. Running the counterexample module printed
equal embeddings and different continuations as predicted. PyTorch emitted an
environment warning because NumPy is not installed; the diagnostic does not
use NumPy. No model training, benchmark, accelerator test, or performance
experiment was run in this pass.

After all repository updates, the full suite reported 48 passed in 2.31
seconds on CPU, with the same missing-NumPy environment warning. Pyink check
left both new Python files unchanged. Pylint rated the checked source at
10.00/10. The first Mypy invocation listed the namespace-package diagnostic
file both directly and through test discovery, so Mypy reported that it found
the source under two module names. Rerunning against kskbl, tests, and
experiments only resolved the duplicate discovery and reported no issues in
nine source files. No broad rule suppressions were added.

The repository still has no Git metadata, so commit IDs remain unavailable.
The K1 candidate records are rejected, not deleted. No absolute originality
claim is made.

### 2026-12-04 — K2 finite-state predictive-law capacity

#### Research question

How many finite-precision states are necessary to uniformly preserve a
specified family of history-conditioned future laws, and does a generic
capacity lower bound provide a new KSKBL mechanism?

#### Independent derivation

For a fixed horizon m, let P_h^(m) denote the conditional law of the next m
tokens after history h. A deterministic encoder with at most M states and a
decoder whose total-variation error is at most epsilon for every history
cannot map two laws separated by more than 2 epsilon to the same state: the
triangle inequality would make their distance at most 2 epsilon. Therefore
every pairwise-more-than-2-epsilon packing of size J requires M >= J, or at
least log2(J) fixed state bits. This is a necessary condition only.

For J point-mass future laws and M < J states, the best minimax worst-case TV
error is exactly 1 - 1/ceil(J / M): pigeonhole forces a largest cluster of
at least ceil(J / M) outcomes, and a uniform decoder over a balanced
partition attains the corresponding radius. An exact-arithmetic diagnostic
and tests for this finite witness were added at
`research/candidates/K2/finite_state_capacity_witness.py` and
`tests/test_k2_state_capacity.py`.

#### Adversarial prior-art result

The proposition is a standard metric-packing/pigeonhole argument, not a new
theorem claim or computation rule. Finite-state universal prediction already
studies regret as a function of state count (Meron and Feder, 2004; Dar and
Feder, 2014). Two 2026 arXiv preprints are directly relevant to continuation
and resource accounting: Alvarez, arXiv:2610.13881v1, analyzes update-sufficient
memory, finite-bit ridge prediction, and kernel-attention evidence; Feng and
Meng, arXiv:2611.13760v1, distinguish future-event queries from recursive
generation and derive source-specific finite-state KL bounds. Song,
arXiv:2610.08816v2, gives state/forecast-risk bounds for a specified
algebraic-memory process and linear-state class. The precise conditions,
overlap categories, source versions, inspected text, and access limits are
recorded in `research/PRIOR_ART.md` and the K2 resource-bound record.

These papers do not establish that every possible KSKBL mechanism is already
known. They do make a generic finite-state capacity proposition unsuitable
as an originality claim. The K2 record is rejected as a candidate contribution
and retained only as a constraint on future designs.

#### Scope and limits

The packing bound is deterministic, worst-case, and for a fixed prediction
horizon under total variation. It does not imply expected-risk, KL, or
language-model performance bounds without a distribution and a proved loss
conversion. It does not show an encoder has a closed causal update. Querying a
future block and feeding sampled tokens recursively into a generator are
different tasks. The local finite witness test checks exact point-mass
arithmetic; it does not validate the general theorem or an architecture.

No KSKBL core was implemented. K0 remains rejected and diagnostic-only. The
K1 marginal predictive embedding remains rejected as a general recursive
state. No training, benchmark, accelerator test, or performance claim was
made in this iteration.

#### Executed verification

- Focused K2 tests: 9 passed in 0.02 seconds.
- Full repository suite: 57 passed in 2.11 seconds on CPU. PyTorch emitted
  the environment warning that NumPy is unavailable; the K2 diagnostic uses
  only the Python standard library.
- Pyink: both K2 Python files would remain unchanged.
- Pylint: 10.00/10 with the repository root supplied as the source root.
- Mypy: no issues when checking the K2 source and test in separate
  invocations with explicit namespace-package bases.
- Initial shell calls could not resolve the tools because the project
  virtual environment was not on PATH. A direct Mypy invocation also found
  the same file twice when it was listed alongside its test import. These
  command-discovery pitfalls are recorded as P21 and P22; the corrected
  commands above completed successfully.

These checks validate the local finite witness and repository consistency.
They do not prove the general proposition, algorithmic originality, learning
quality, or performance.

### 2026-12-04 — K1 and K2 originality adjudication

#### K1 findings

K1 is not one algorithm. K1-A represents a conditional finite-future law by
its characteristic-kernel mean embedding. Injectivity follows from
characteristicness, but predictive-state representations and Hilbert-space
embedded PSRs already represent future-test predictions and conditional RKHS
states; PSRNNs include learned recurrent updates. The comparison is
substantial overlap at the representation principle, not identity with the
complete HSE-PSR or PSRNN algorithm. The existing two-context counterexample
still refutes universal update closure for K1-A's marginal state.

K1-B's identity

    H(F | Z) - H(F | H) = I(H; F | Z)

holds under the stated Markov and finite-entropy assumptions. The rate
constraint is the established predictive rate-distortion / past-future
information bottleneck objective. Still (2014) explicitly includes recursive
information-bottleneck dynamics; Hahn and Futrell (2019) give neural PRD
estimation. No new update or theorem was derived in K1.

K1-C is the quotient of histories by equality of every finite-future
conditional law. This is the causal-state construction and an established
predictive-state representation, not a new learning rule.

#### K2 findings

K2's fixed-horizon TV bound is valid under its stated deterministic encoder,
uniform worst-case error, and no-extra-history decoder assumptions. Its proof
is the generic packing/pigeonhole argument. The point-mass minimax witness is
an exact arithmetic consequence, not an algorithm. Meron and Feder (2004)
study finite-state predictor performance as a function of state count.
Alvarez (2026) studies continuation-identifiable evidence, a specified
finite-bit ridge problem, and kernel attention. Feng and Meng (2026) derive
finite-state predictor quantization and accumulated-KL results for specified
generation tasks. Those papers are not all the same theorem as K2; they
establish a substantial prior-art field around the resource question.

#### Decision

K1-A, K1-B, K1-C, and K2 remain Rejected as originality claims. K1 has no
single completed algorithm, and K2 is a necessary capacity lemma rather
than a sequence operator. Local derivation and code provenance are separate
from scholarly novelty. No candidate is approved as a KSKBL core, no
performance claim follows, and human review remains pending. The sources and
scope qualifications are recorded in research/PRIOR_ART.md,
research/SIMILARITY_AUDIT.md, and the K1/K2 candidate records. This is not an
exhaustive literature or patent search.

### 2026-12-04 — NumPy environment correction

The user's global Python installation had NumPy 2.5.2, but it did not contain
PyTorch. The project runs in its isolated `.venv`, where PyTorch 2.15.0+cpu
was installed and NumPy was absent. NumPy 2.5.5 was installed in `.venv` for
optional PyTorch interoperability; `pyproject.toml` and the lock file were not
changed because KSKBL code does not import NumPy. The third-party notice and
inventory record the environment-only package. After this correction, the
full suite reported 57 passed in 1.48 seconds with no NumPy warning.
The updated third-party inventory parsed as valid JSON, and `pip check`
reported no broken requirements.

### 2026-12-04 — Supplemental K1/K2 originality search

Reopened the primary arXiv texts for Brodu and Crutchfield's RKHS ε-machine
work, Wang and Dai's predictive-state-preservation preprint, and Feng and
Meng's recursive-memory preprint. The first explicitly combines causal-state
predictive equivalence with RKHS inference. The second defines a minimal
fixed-target predictive state, derives log-loss information accounting, and
discusses why fixed-horizon states may not be recursively closed. The third
uses finite-state predictor quantization and a KL chain rule for recursive
generation. These sources strengthen the K1 rejection and provide close but
nonidentical context for K2. A targeted search did not find an identical
fixed-horizon TV-packing theorem; K2 remains a generic counting and triangle-
inequality lemma, not a novel sequence mechanism. Updated PRIOR_ART.md,
ORIGINALITY.md, SIMILARITY_AUDIT.md, and both candidate records. No code or
tests changed; no new experiment was run. This is not an exhaustive search or
a human originality certification.

### 2026-12-05 — K2 innovation recheck

Rechecked K2's exact state-count proposition and searched for fixed-horizon
total-variation and finite-state prediction lower bounds. Reopened Meron and
Feder (2004) via the author-affiliated university record and Dar and Feder's
(2011) arXiv full text. Those works analyze finite-state predictor state
counts against regret under different models and losses; neither is the exact
K2 TV inequality. Independently rewrote K2 as the generic metric relation
between a 2ε packing and an ε cover: the decoder outputs form an ε-cover, and
the triangle inequality forces distinct codewords for separated predictive
laws. No identical sequence-specific statement was located, but K2 remains
an immediate generic corollary, not a substantive KSKBL innovation. Updated
K2's resource record, originality decision, and similarity audit. No code or
tests changed; no experiment was run. Search is not exhaustive.
### 2026-12-05 — K2 adjacent-field audit

Expanded the K2 search across rate-distortion/metric entropy, approximate
information states, HMM compression, probabilistic automata minimization,
and approximate trace equivalence. Inspected Polyanskiy and Wu's Section
27.7; Subramanian and Mahajan's CDC paper; Wu and Noé's HMM-compression paper;
and primary arXiv texts by Kiefer and Wachter and by Bian and Abate. Found
substantial prior art for finite-state compression and total-variation
prediction/model reduction, but no exact copy of K2's arbitrary-family
packing inequality. The distinctions are recorded: K2 is a deterministic
worst-case codebook lower bound; neighboring works use expected distortion,
structured HMM reductions, recursive approximate information states, or
automata-specific trace criteria. The evidence further supports low novelty
for K2 as a standalone contribution. Updated K2, PRIOR_ART, ORIGINALITY, and
SIMILARITY_AUDIT records. No code or tests changed; no experiment was run.

### 2026-12-05 — K2 predictive-state and rate-distortion audit

Checked predictive-state representations and predictive rate-distortion as
separate prior-art categories. Inspected the NeurIPS 2001 PSR record, the full
AAMAS 2008 approximate-PSR paper, the full JMLR 2022 approximate-information-
state paper, and the full text of Marzen and Crutchfield's 2016 predictive
rate-distortion paper. The latter directly formulates compression of the past
to preserve conditional future laws, with an expected predictive distortion;
it includes L1 law distance, equivalent to TV up to normalization. K2 shares
the predictive target and distortion family, but its decoder law is free,
whereas the paper's reconstructed law is conditioned on the compressed
representation under the source joint distribution. K2 also uses a
finite-horizon deterministic worst-case state-count guarantee instead of
expected rate-distortion. Its state-count conclusion remains the generic
packing/covering consequence. This is close prior art, not an exact theorem
match or literal inclusion of feasible sets. Updated K2's resource record,
PRIOR_ART, ORIGINALITY, and SIMILARITY_AUDIT. No code or tests changed; no
experiment was run. Search is targeted, not exhaustive.
### 2026-12-05 — K2 finite-state realization audit

Checked state-count and finite-horizon predictive-model results separately.
Inspected the full Cambridge paper by Lacroce et al. on one-letter weighted-
finite-automaton approximation and the full arXiv preprint by Wieczyński on
finite-state epsilon-machine identifiability. The former gives a structured
state-budget/approximation tradeoff in Hankel spectral norm; the latter gives
exact isomorphism from sufficiently long block laws under synchronization
and predictive-separation assumptions. Neither states K2's worst-case TV
packing proposition. They are recorded as adjacent results with explicit
metric and model-class distinctions. Updated K2, PRIOR_ART, ORIGINALITY, and
SIMILARITY_AUDIT. No code, tests, or experiments were run. The 2026 preprint
is not independently reviewed here.

### 2026-12-05 — K2 theorem and diagnostic consistency audit

Re-derived each remaining K2 claim under an explicit fixed-time, fixed-horizon
deterministic encoder and shared-decoder model. The packing proposition is a
valid triangle-inequality/pigeonhole implication when all conditional laws
are defined, epsilon is finite and nonnegative, and history-dependent side
information is counted in the state. A fixed b-bit state then gives
2^b >= J, hence integer b >= ceil(log2 J). A tensor shape alone gives no such
bound without a fixed finite encoding and accounting for metadata and other
history-dependent channels.

For J distinct point masses and M states, derived the exact worst-case TV
minimax error: a cluster of size s has optimal decoder radius 1 - 1/s;
balanced assignment minimizes the largest cluster, yielding
1 - 1/ceil(J/M) for 1 <= M < J, and zero for M >= J. The proof is analytic;
the script uses exact Fraction arithmetic. Added exhaustive encoder
assignment checks for J <= 6, which independently verify only the largest-
cluster combinatorics, not decoder optimization or the general theorem.

Made the recursive closure implication conditional on the encoder actually
satisfying e(h concatenated with x) = U(e(h), x) for every valid input. Under
this premise, equal states remain equal after a shared input string by
induction. The resulting future-law collision bound follows only when both
continued histories are valid, observational prefixes have positive
conditional probability (or another semantics is defined), contexts match,
and the uniform error guarantee covers the same remaining horizon after the
prefix. This does not establish that an arbitrary encoder has a closed
update.

Verification actually run: `python -m pytest tests/test_k2_state_capacity.py
-q` in the project virtual environment reported 15 passed in 0.04 seconds;
Pyink check reported the two K2 Python files unchanged. No full suite, model,
training run, benchmark, or accelerator check was performed in this pass.
Added pitfalls P23–P24 for diagnostic-scope overclaiming and undefined
zero-probability conditional futures.
The findings validate specified proof steps and local diagnostics only; they
do not establish algorithmic originality. K2 remains rejected as a novel
contribution, with human review pending.

### 2026-12-05 — K2 innovation adjudication and source correction

Re-expressed K2 as a metric-entropy statement. Let S be the realized
fixed-horizon predictive-law set and let the decoder outputs be M cover
centers. Uniform TV error epsilon makes them an epsilon-cover. A pairwise
strictly greater than 2 epsilon packing cannot share a center, by the
triangle inequality, so its cardinality is at most M. This is the standard
packing/covering relation specialized to conditional future laws. The exact
wording was not located in the targeted search; that non-match does not
establish novelty.

Reopened the full 2016 Marzen and Crutchfield paper. Its predictive
rate-distortion formulation compares P(future | past) with P(future | R),
then minimizes I(R; past) under expected distortion. The inspected paper
defines a general distortion between those laws and proves a result for
f-divergences; the full text did not explicitly name L1 or TV. On a finite
alphabet, TV is an f-divergence with f(u) = |u - 1|/2, so saying that the
framework permits TV is a mathematical instantiation, not a reported
example. Earlier K2 audit wording that said the paper explicitly includes
L1/TV was too strong and has been corrected in PRIOR_ART, ORIGINALITY,
SIMILARITY_AUDIT, and the K2 resource record. The actual distinction remains:
expected distortion and a source-induced decoder in predictive rate-distortion
versus K2's uniform fixed-horizon guarantee and free decoder codebook.

The [Cambridge metric-entropy chapter](https://www.cambridge.org/highereducation/books/information-theory/CFF2F02ED54398148B7D8AA26E55B2BC/metric-entropy/C4BB7BCC904D20FCCB7803FEA14CF2E7)
explicitly treats deterministic worst-case quantization through covering
and packing numbers. The [JMLR approximate-information-state
work](https://jmlr.org/papers/v23/20-1165.html) studies recursively updated
history compression with approximate successor prediction, and [Wu and
Noe](https://doi.org/10.1137/090774161) study HMM compression under total-
variation probability distances. [Marzen and Crutchfield's
paper](https://doi.org/10.1007/s10955-016-1520-1) defines predictive
distortion between conditional future laws. These sources are related
foundations or structured precedents, not exact copies of K2's arbitrary-
family proposition. The central judgment is unchanged: K2 has no
substantial mathematical or algorithmic innovation established; its
point-mass minimax, bit-count, and recursive-collision statements are
elementary supporting consequences, and it specifies no learning mechanism
or KSKBL architecture. K2 remains rejected as a core contribution. Human
review and a broader literature search remain open.

### 2026-12-05 — K3 ordered-pair investigation

Derived a causal sum and antisymmetric ordered-pair state to test whether
fixed-shape kernel features can separate histories that share a sum. Proved
the pair expansion, antisymmetry, kernel positive semidefiniteness, and a
two-token reversal separation from a sum-only representation. The closest
prior work on ordered tensor features makes the core a fixed projection of an
established construction. K3 is rejected as a new core, not promoted based on
the weak sum-only separation. Full assumptions, cost, limitations and primary
references are in `candidates/K3/DERIVATION.md`. A local PyTorch diagnostic
and focused tests were created. No training, benchmark, or novelty proof was
performed. The first test run passed two tests; Pyink initially requested
formatting, which was applied. The final focused run passed 2 tests in 1.54
seconds, and Pyink reported both Python files unchanged.

### 2026-12-05 — K3 continuation audit

Checked K3's remaining properties and diagnostic. Corrected the claim that
all distinct swaps are detectable: linearly dependent tokens are a
counterexample. Gave two distinct colliding histories and a finite process
with disjoint next-token laws, which proves that state closure does not imply
predictive sufficiency. Derived exact associative chunk composition in real
arithmetic; no parallel scan is implemented or benchmarked. Clarified that
the reference processes one sequence and its empty input produces detached
zeros, and qualified the unmeasured autograd memory bound.

Rechecked Kiraly and Oberhauser Remark 4.10(i): for a linear token kernel,
the order-two feature is T=sum_(i<j) x_i tensor x_j, while K3's A is twice
its standard antisymmetric projection. The same A is the antisymmetric second
signature level of the piecewise-linear path with token increments. The
feature-level mapping does not equate the complete kernels or algorithms.
Added tests for chunk composition, a feature collision, and empty-input
autograd behavior. Focused pytest: 4 passed in 1.48 seconds; Pyink check:
2 files unchanged. No model training, performance experiment, or exhaustive
literature search was performed. K3 remains rejected as an original core.

### 2026-12-05 — K3 component-level innovation assessment

Separately classified the ordered tensor, antisymmetric state, feature kernel,
chunk composition, examples, and implementation. Verified Kiraly and
Oberhauser's Remark 4.10(i) and consulted Chevyrev and Kormilitzin's
signature primer for signed area and Chen's concatenation identity. The chunk
formula is the corresponding first- and antisymmetric-second-level identity.
The examples and reference implementation are useful local audit artifacts;
their independent creation does not establish a new theorem or algorithm.
No K3 component is supported as a substantial original contribution. Added
the component table to `candidates/K3/DERIVATION.md`. No test or experiment
was run in this documentation-only review. Human review remains pending.

### 2026-12-05 — K3 pitfall and checklist update

Retained P25–P26 and added P27–P29 for signature chunk composition, local
artifacts versus originality, and discrepancies between conceptual resource
claims and diagnostic behavior. Added explicit candidate-review checklist
entries for P23–P29. Corrected P15's historical Git status: earlier research
predated Git initialization, and the initial archive is not a reconstructed
development history. This documentation-only update did not run tests.
### 2026-12-05 — K4 continuation-sensitive distance screen

Started from the concrete gap exposed by K1 and K2: a fixed-horizon
predictive state may not remain sufficient after a shared continuation, and
a state-count bound does not construct a recursively valid compressor.
Defined a finite-horizon distance between deterministic-input transducer
states by maximizing output-law TV over all shared continuations up to a
specified length. Proved its recursion and pseudometric property from
pullbacks of total variation. The result is a behavioral comparison
criterion, not a learned update or kernel. Compared the idea with van
Breugel and Worrell's behavioral pseudometrics and Bian and Abate's bounded
trace-TV results. The overlap and lack of a PSD kernel, learning objective,
or scalable continuous-input computation reject K4 before implementation.
Recorded the derivation in `candidates/K4/DERIVATION.md`, added prior-art
entries, and added P30. No code or tests were added or run. This search was
targeted; human review remains pending.

### 2026-12-05 — Full diagnostic test-suite checkpoint

Ran `.venv\Scripts\python.exe -m pytest -q` from the repository root.
Pytest reported 67 passed in 1.60 seconds with Python 3.14.7 and PyTorch
2.15.0+cpu. The source commit was
`c75c4a21101173e9808df137a529a116bf0a7328`; research-document edits were
present in the working tree. The suite exercises diagnostic candidates K0–K3
and prior-art regression tests. It does not test a KSKBL core: no candidate
has passed originality review, and K4 has no code. This checkpoint therefore
does not complete Phase 5 or Phase 6 for KSKBL. No new learning experiment
was run.

### 2026-12-05 — K5 Hankel-rank realization screen

Started from the K1 recursive-closure gap and K2 state-capacity question.
For a finite-alphabet process with sequence probabilities f(w), defined
H(u,v)=f(uv), then derived the finite-rank realization: a factorization of H
gives a fixed-dimensional prefix state, shifted Hankel blocks give symbol
transitions, and normalized continuations give conditional future laws for
positive-probability histories. Checked the equations against the primary
spectral-learning treatment by Arrivault et al. and the sequence-Hankel basis
selection work of Quattoni et al. The state rank, update, and empirical SVD
learner are established weighted-automaton/spectral-PSR machinery; the
candidate also lacks an explicit PSD kernel. Rejected K5 before code.
Recorded its derivation and P31 so future work does not repackage Hankel rank
or a new basis heuristic as a novel core. No code or tests were added.

### 2026-12-05 — K6 discounted continuation-kernel screen

Starting from K4's missing positive-definite kernel, defined a discounted sum
of total-variation distances between endpoint output laws reached after
shared input words. Under a finite output alphabet and discount in (0, 1),
each term is a pullback of half the l1 distance, so the sum is conditionally
negative definite; the exponential transform is positive definite by
Schoenberg's theorem. The fixed-point equation is a contraction for a known
finite transducer, but it does not learn the transition system or a sequence
state. Primary-source review found close established discounted-trace metric
prior art: Song, Deng, and Cai (2007), and the discounted finite-horizon TV
form of the Cantor-Kantorovich distance in Banse, Abate, and Jungers (2025).
The K6 setup is not claimed to be equation-level identical to either full
model. Rejected K6 as a KSKBL core because the distance is established and
kernelization is a generic theorem application, with no distinct learning
rule or capability. Added candidate record, P32, and phase-status notes. No
code or tests were added. Human originality review remains pending.

### 2026-12-05 — Post-audit diagnostic suite rerun

After adding the K6 research and phase-status records, reran
`.venv\Scripts\python.exe -m pytest -q`. Pytest reported 67 passed in 1.56
seconds with Python 3.14.7 and PyTorch 2.15.0+cpu. No Python implementation
changed in this documentation pass, and K6 has no implementation. The result
continues to cover only K0–K3 diagnostic code and prior-art regression tests;
it does not satisfy Phase 5 or Phase 6 for a KSKBL core.

### 2026-12-05 — K7 Hellinger-quantized predictive-filter screen

Started from the unresolved fixed-state precision question and defined the
finite-HMM predictive belief, exact observation-conditioned update, and
finite-codebook recursion. Verified that the proposed belief similarity
`sum_i sqrt(u_i v_i)` is positive semidefinite by its explicit square-root
feature map; this does not imply contraction of the filter in Hellinger
distance. The official arXiv HTML for Feng and Meng (2026) gives the same
Bayesian filter, finite recursive quantization, Hilbert-metric contraction,
and prediction-versus-generation analysis. The official PMLR record for
Belief Net (Chen, Chang, and Mehta, 2026) establishes trainable HMM filtering
under next-observation loss. Pagès and Pham (2005) provide earlier recursive
filter-quantization prior art. Changing the quantizer metric does not create
a distinct learning mechanism, and no Hellinger-specific error theorem was
derived. An independent two-state positive HMM calculation gives a local
Hellinger expansion factor of about 2.7597 under one fixed observation,
which is a concrete counterexample to transferring Hilbert contraction
unchanged. Rejected K7 before implementation. Added the derivation,
counterexample, prior-art comparison, similarity audit, and P33; no code,
tests, or learning experiments were added. Human review remains pending.

### 2026-12-05 — Recurrent kernel-state direction screen

To continue Phase 1 without generating another formula variant, screened the
broader idea of online kernel learning with a recursively reused finite state.
The ScienceDirect publisher preview for Fan et al. (2015) describes SRKOL,
which feeds the previous kernel hidden-state vector forward and jointly
adapts kernel and recurrent weights; full text was unavailable. Inspected the
author-hosted full paper by Van Vaerenbergh et al. (2010), which maintains a
fixed KRLS support budget by adding a new point and pruning a selected point.
Inspected the published-version paper by Shakib et al. (2024), which learns
kernel-based nonlinear state-space models under convex convergence-stability
constraints. These works are not equation-level identical, but they cover
the proposed generic ingredients. Did not create a new candidate or code.
Added the comparison to `PRIOR_ART.md` and `SIMILARITY_AUDIT.md`, and added
P34 to prevent treating a mechanical combination as a core contribution.

### 2026-12-05 — Volterra sequence-kernel prior-art screen

Inspected the institutional full-text preprint and recursive Gram equations
for Gonon, Grigoryeva, and Ortega, “Reservoir kernels and Volterra series.”
Confirmed final journal metadata and DOI in the institutional record; did
not compare the final article line by line. The kernel uses an
infinite-dimensional tensor-algebra feature map while its Gram values have
an explicit recursive update. Inspected the official arXiv full HTML for
Grigoryeva, Lim Jing Ting, and Ortega, “Infinite-dimensional next-generation
reservoir computing,” which establishes equivalence between finite
polynomial lag features and polynomial-kernel ridge regression and extends
the method to Volterra kernels. These sources occupy generic recursive
sequence-kernel and ordered high-order-history directions. Their sample-
Gram estimators are not equivalent to a fixed-size learned neural
recurrence; that difference alone does not establish novelty. No K8
candidate, formula, code, test, or experiment was created. Added the sources
to PRIOR_ART.md, a scoped direction screen to SIMILARITY_AUDIT.md,
DESIGN_SPACE.md, and ORIGINALITY.md, and recorded the recurrence
control in PITFALLS.md. No tests were run because no code changed.

### 2026-12-05 — Finite-rank universality constraint

Derived a scoped no-go consequence from the standard finite-dimensional
subspace theorem and the Volterra reservoir kernel's universality statement.
On an infinite compact history domain K_M, a feature map into fixed finite
R^H yields an RKHS of dimension at most H; that closed subspace cannot be
dense in infinite-dimensional C(K_M). This rules out exact preservation of
that universal RKHS by finite-rank features with linear readout. It does not
rule out task-specific approximation or nonlinear neural readouts, and it
is not claimed as a new theorem. Added the scope and proof argument to
DESIGN_SPACE.md and the recurrence control to PITFALLS.md. This does not
create or admit a KSKBL candidate. No code or tests were changed.

### 2026-12-05 — Universality-scope adversarial check

Checked the finite-rank constraint against the primary JMLR paper by
Grigoryeva and Ortega (2018). It establishes universality over families of
reservoir systems whose state dimension may vary and includes nonlinear
readout families as well as a restricted linear-readout family. This is
consistent with the finite-H linear-RKHS no-go and prevents extending it to
all fixed-state neural architectures. Recorded the scope in PRIOR_ART.md,
DESIGN_SPACE.md, and PITFALLS.md. No algorithm candidate or code was added.


### 2026-12-05 — Recurrent-state kernel prior-art screen

Inspected the official JMLR full text for Tino (2020), which defines a
temporal kernel as the inner product of contractive linear-reservoir
representations of finite histories and analyzes memory motifs and
initial-state dependence. Inspected Al-Shedivat et al. (2017), which define
a recurrent sequence kernel by composing a base kernel with an LSTM
embedding and jointly optimize the recurrent weights and kernel
hyperparameters under a Gaussian-process marginal-likelihood objective.
These works occupy recurrent-state feature kernels and learned recurrent
sequence kernels, but their state and estimator are not identical to a
complete KSKBL architecture. No K8 candidate, formula, code, test, or
experiment was created. Updated PRIOR_ART.md, SIMILARITY_AUDIT.md,
DESIGN_SPACE.md, ORIGINALITY.md, the KSKBL kernel-definition boundary in
FOUNDATIONS.md, and P37 in PITFALLS.md. No tests were run because no code
changed.

### 2026-12-05 — Recurrent kernel online-learning source recheck

Rechecked the recurrent-kernel direction against Fan and Song (2014),
“A linear recurrent kernel online learning algorithm with sparse updates,”
and Fan, Song, Yang, and Xu (2015), “Kernel online learning algorithm with
state feedbacks.” The PubMed abstract record for the 2014 paper describes
recurrent-gradient reuse, error-dependent hybrid recurrent training, and an
adaptive learning rate that is set to zero when its stated convergence
condition is violated. The 2015 publisher-indexed abstract and introduction
describe feedback from the previous kernel hidden-state vector and joint online
adaptation of kernel and recurrent weights; the introduction contrasts these
choices with previous-output feedback and separate training in LRKOL.

The 2015 ScienceDirect page could not be opened, and the indexed method
excerpt truncates before the update equations. The 2014 full paper was also
not inspected. Therefore this is mechanism-level prior art, not an
equation-level equivalence finding. It does not change K0–K7 dispositions
and creates no new candidate. Updated `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
`DESIGN_SPACE.md`, `PHASE_STATUS.md`, and added P38 to `PITFALLS.md`. No
core code changed. The existing suite reported 67 passed in 1.66 seconds
with Python 3.14.7, PyTorch 2.15.0+cpu, Windows 11, CPU execution, and 24
PyTorch CPU threads. CUDA and XPU were unavailable. This run covers only
existing diagnostic implementations and regression checks; it does not
satisfy Phases 4–6.

### 2026-12-05 — Multiple-feedback RFF kernel-filter screen

Screened Zhao et al. (2024), “Random Fourier features based nonlinear
recurrent kernel normalized LMS algorithm with multiple feedbacks,” using
publisher-indexed excerpts from the *ISA Transactions* article (DOI
10.1016/j.isatra.2024.10.014). The excerpts expose the current-regressor and
delayed-desired-output feature branches, separate Gaussian random Fourier
feature maps, their concatenated finite feature vector, the output readout,
and the normalized LMS update. In particular, the update is standard NLMS
applied to the concatenated features; the sequence-specific ingredient is
multiple delayed output feedback in an online scalar adaptive filter.

This is direct prior art against claiming that combination alone as a new
KSKBL core. The paper is not asserted equivalent to a general offline-trained
neural sequence architecture. The ScienceDirect page could not be opened;
the indexed excerpts are incomplete and the reported experiments were not
reviewed or reproduced. No K8 candidate or code was created. Updated
`PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `DESIGN_SPACE.md`, `PHASE_STATUS.md`,
and added P39 to `PITFALLS.md`. No tests were run because this update changes
documentation only.

### 2026-12-05 — Multi-state recurrent kernel prior-art screen

Screened Zhao, Chen, and Li, “A generalized maximum correntropy based
multi-state recurrent kernel online learning algorithm” (DOI
10.1016/j.sigpro.2026.110878), using the ScienceDirect publisher record. Its
indexed abstract describes feedback from kernel hidden states at multiple
past moments, a generalized maximum correntropy objective for non-Gaussian
noise, joint adaptation of kernel and recurrent weights, and a Lyapunov
convergence analysis. The introduction positions the method as an extension
of single-state recurrent kernel online learning and discusses earlier
multiple-delay output-feedback filters.

This establishes a direct mechanism-level prior-art boundary against
claiming multi-state recurrent kernel feedback, robust correntropy training,
or their generic combination as a standalone KSKBL contribution. The article
is listed for the February 2027 issue but is already present in the publisher
record as of this 2026-12-05 screen; the explicit online-publication date
could not be verified. The method equations were not exposed by the accessible
record, so this is not an equation-level equivalence finding. The reported
experiments were not reviewed or reproduced. No candidate, code, tests, or
experiment were created. Updated `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`,
`DESIGN_SPACE.md`, `ORIGINALITY.md`, `PHASE_STATUS.md`, and P40 in
`PITFALLS.md`. Phases 4–6 remain incomplete because K0–K7 are rejected and
no candidate has passed Phase 3.

### 2026-12-05 — Full-text access follow-up

After the publisher-indexed method snippets proved insufficient for an
equation-level comparison, ran a targeted exact-title and PDF search for an
open author copy of the MSRKGMC paper. No author-hosted or institutional PDF
was located in those results. A EurekaMag record exposed the abstract and a
paid article-delivery offer, not the full paper. This limited search does not
prove that no lawful open copy exists elsewhere. No paper text was obtained
from the third party; no equations were inferred, and no candidate or code
was added. Updated the access limits in `PRIOR_ART.md` and
`SIMILARITY_AUDIT.md`.

### 2026-12-05 — Adaptive RKHS principal-subspace screen

Screened Kan Li and José C. Príncipe, “Online filtering in kernel adaptive
principal subspace” (DOI 10.1016/j.sigpro.2026.110552), from the ScienceDirect
publisher-indexed article. The indexed abstract and introduction describe
KAPS: an explicit low-dimensional RKHS representation using dominant kernel
operator eigenfunctions; iSPEED incrementally updates the Gram eigensystem
with a rank-one update and transports filter coefficients to preserve the
represented filter; siSPEED uses a novelty criterion for dictionary control;
LMS and RLS are downstream adaptive filters.

This is direct prior art for generic adaptive kernel principal subspaces,
online kernel eigenspace updates, basis transport, and novelty-selected
kernel dictionaries in online filtering. It is not asserted identical to a
vector-valued neural sequence architecture. ScienceDirect lists the paper in
the August 2026 issue; its method equations were not inspected, so no
equation-level equivalence, complexity verification, or experiment
reproduction is claimed. No candidate, code, tests, or experiments were
created. Updated `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `DESIGN_SPACE.md`,
`ORIGINALITY.md`, `PHASE_STATUS.md`, and P41 in `PITFALLS.md`.

### 2026-12-05 — K8 basis-transported kernel mean derivation and rejection

Defined the problem as preserving a causal RKHS statistic when a finite-rank
feature basis changes. From the standard recursive empirical kernel mean
\(\mu_{t+1}=\tfrac{t}{t+1}\mu_t+\tfrac{1}{t+1}\phi(x_{t+1})\), an
orthonormal basis \(U_t\), and projector \(P_t=U_tU_t^*\), derived the
coordinate update

\[
z_{t+1}=\frac{t}{t+1}U_{t+1}^*U_tz_t+
\frac{1}{t+1}U_{t+1}^*\phi(x_{t+1}).
\]

For the recursive approximation, define \(e_t=U_tz_t-\mu_t\) and
\(\rho_t=\|(I-P_t)\mu_t\|_{\mathcal H}\). Direct substitution gives
\[
e_{t+1}=\frac{t}{t+1}P_{t+1}e_t-(I-P_{t+1})\mu_{t+1}.
\]
The terms are orthogonal, yielding
\[
\|e_n\|_{\mathcal H}^2\leq \frac{\|e_1\|_{\mathcal H}^2}{n^2}
+\sum_{s=2}^{n}\left(\frac{s}{n}\right)^2\rho_s^2.
\]
The coordinate error relative to the oracle projection is
\(z_{t+1}-U_{t+1}^*\mu_{t+1}=\frac{t}{t+1}U_{t+1}^*e_t\). The commonly
written one-step residual formula
\(-\frac{t}{t+1}U_{t+1}^*(I-P_t)\mu_t\) applies only when the update is
started from the oracle state at time t; it is not the general recursive
rollout error. An initial audit draft conflated these comparisons; the
derivation and audit were corrected before archival. Orthogonal basis
rotation remains ordinary coordinate invariance. For a moment-derived basis,
the feature-mean state gives the same result for two-token reversals
\((a,b)\) and \((b,a)\), failing general order-sensitive sequence modeling.

Ran the isolated NumPy witness at
`research/candidates/K8/projection_error_witness.py` with Python 3.14.7,
NumPy 2.5.5, seed 20261205, 24 unit-norm features in R^7, and rank-3
orthonormal subspaces using the linear kernel restricted to the unit sphere.
The recursive error identity, orthogonal decomposition, coordinate identity,
oracle-reset local formula, cumulative residual bound, and moment collision
all passed. Maximum recursive-identity error was 1.25e-16; maximum
coordinate-identity error was 8.78e-17; maximum cumulative-bound violation
was zero. This is one deterministic finite-dimensional numerical check, not
a K8 learning experiment, benchmark, PyTorch implementation, or pytest suite.

The repository suite was rerun with
`.venv\Scripts\python.exe -m pytest -q`; 67 tests passed in 1.58 seconds.
Invoking the `pytest.exe` console entry point directly first failed
collection because the repository root was absent from the import path. The
documented module invocation passed without source changes. These tests cover
existing diagnostics and regressions, not an admitted KSKBL core.

The adversarial comparison found that the ambient recursion is the standard
kernel mean update, recursive KME estimation is prior art, and KAPS (2026)
occupies online adaptive RKHS eigenspaces and filter-coefficient transport.
The motivating record did not demonstrate that existing methods fail at a
task-level objective; the stated difficulty was coordinate bookkeeping
created by basis changes.
At this initial K8 screen, the KAPS exact equations had not been inspected,
so no equation-level identity with that complete algorithm was asserted. K8 is rejected as a KSKBL core before
implementation. Added `candidates/K8/DERIVATION.md`, updated the originality,
similarity, provenance, phase, and design-space records, and added P42–P44 to
`PITFALLS.md`. Added the isolated diagnostic script; no PyTorch core
implementation, K8 pytest suite, or learning experiment was added.

### 2026-12-05 — Fixed-dimensional characteristic-history obstruction

Started from a design question rather than a new state formula: can a
fixed-size continuous state preserve the identity of every probability law
over arbitrary finite histories from a continuous token domain? For a
nonempty open \(U\subset\mathbb{R}^d\), a length-\(n\) encoder
\(s_n:U^n\to\mathbb{R}^H\), and a positive-definite base kernel \(\kappa\),
define \(k_n(x,y)=\kappa(s_n(x),s_n(y))\). If \(k_n\) is characteristic
over all Borel laws on \(U^n\), equality \(s_n(x)=s_n(y)\) makes the
kernel sections for \(x\) and \(y\) equal; characteristicness on Dirac
measures therefore forces \(x=y\). When \(nd>H\), this would be a continuous
injection from an open subset of \(\mathbb{R}^{nd}\) into \(\mathbb{R}^H\).
Composing with the standard inclusion into \(\mathbb{R}^{nd}\) contradicts
Brouwer invariance of domain: the image would have to be open, yet lies in a
proper linear subspace with empty interior.

The result requires an open continuous token domain, continuity of the
length-\(n\) state map, fixed finite \(H\), and characteristicness over every
probability law on the entire history domain. It does not prohibit
task-specific predictive state, restricted process families, finite-horizon
state, increasing dimension, or useful non-characteristic kernels. It is
not a learning-risk bound or a sequence prediction impossibility theorem.

Adversarially compared this with P36. P36 concerns failure of a finite-rank
kernel's linear RKHS to be dense in the continuous functions on an infinite
history space. This argument concerns injectivity of all history-law
embeddings through a continuous bottleneck. They share the resource theme but
have different mathematical properties and scope; the argument is also
distinct from P19's finite-bit prediction-risk bounds. Its proof is an
elementary application of established characteristic-kernel and topology
results, not original research or a KSKBL contribution.

Inspected Sriperumbudur et al. (2010), the official JMLR full text defining
characteristicness through injective probability-measure embeddings, and
Brouwer's original journal scan through the Göttingen Digitalization Center.
Indexed issue metadata vary on the year, so the exact title, volume, pages,
archive link, and date ambiguity are recorded in
`FIXED_STATE_CHARACTERISTICNESS.md`; no DOI is asserted. Added the proof to
that file, a pointer to `FOUNDATIONS.md`, source records to `PRIOR_ART.md`,
and misuse warning P45 to `PITFALLS.md`. This is a Phase 2 design constraint
only. It creates no candidate, code, test, experiment, or originality status.
Phases 3–6 remain open or incomplete; no core algorithm is admitted.

### 2026-12-05 — Adversarial prior-art recheck of the dimension argument

Searched for sequence-memory results using invariance of domain and inspected
the primary arXiv HTML for Robert Jenkinson Alvarez, “Prediction Is Not a
Sufficient Memory State,” arXiv:2610.13881v1 (submitted 2026-10-09).
Lemma 11 and Appendix A.1 state a general dimension lower bound for a
continuous encoder of an open fixed-length history family when distinct
members are distinguishable by an allowed continuation and readout. The
proof embeds the lower-dimensional state into the larger ambient dimension
and invokes invariance of domain, exactly the topological argument pattern
used in the preceding characteristic-kernel note.

The kernel note remains mathematically correct under its explicit
characteristicness assumption: that property makes distinct histories
distinguishable by kernel-section readouts. However, this is a narrow
specialization of the established dimension-obstruction pattern and offers
no new topological technique, general state-capacity theorem, or sequence
algorithm. Alvarez studies specified cumulative-learning and kernel-attention
updates rather than the induced characteristic history kernel; the present
comparison is mathematical-method overlap, not identity of the full task
models. Inspected the arXiv abstract, Lemma 11, Appendix A.1, and scope
statements; the preprint was not independently reproduced or peer-reviewed.

Updated the Alvarez prior-art entry, the similarity audit, the fixed-state
constraint note, P45, and phase status. This strengthens the rejection of
the dimension argument as any potential originality claim. It does not
produce a KSKBL candidate or change the P3–P6 gates.

### 2026-12-05 — Adaptive forgetting prior-art screen and equation check

Continued the candidate search from the problem of temporal change in online
sequence prediction. Inspected Xie, Bijral, and Lavista Ferres, *NonSTOP: A
NonSTationary Online Prediction Method for Time Series* (arXiv:1611.02365v4),
including its weighted-majority expert construction. This establishes prior
art for switching among transformed online predictors. Inspected the primary
arXiv and publisher full texts of Kazi, Adams, and Cohen, *Online Spectral
Density Estimation*, *Journal of Computational and Graphical Statistics*
35(3) (2026): 1166–1176, DOI 10.1080/10618600.2025.2603582. The paper uses a
fixed finite grid of exponentially weighted Fourier accumulators, an online
Whittle estimator, and an adaptively tuned forgetting factor. The spectral
state and objective are task-specific; they do not supply a generic neural
sequence-layer candidate. Inspected the primary arXiv abstract and published
bibliographic link for Guo et al. (2021 preprint; IEEE publication, 2022), DOI
10.1109/TSP.2022.3175014; full method equations were not reviewed.

The adaptive spectral paper defines `h_t` as a product of forgetting factors
and `C_T = Σ_t h_t²`, but its published Eq. (9) states
`C_(T+1) = λ_T C_T + 1`. From the definition, old weights at the next step
are multiplied by `λ_T`, so direct substitution gives
`C_(T+1) = λ_T² C_T + 1`. At `λ_T = 1/2` and `C_T = 1`, the defining sum is
`5/4`, while the printed update is `3/2`. The same printed equation appears
in the arXiv v1 and publisher PDF inspected here. This is a source-level
consistency observation, not an Isvik-Team result, and no conclusion is drawn
about the paper's experiments. The fixed-factor recurrence is internally
consistent. No K9 mechanism was inferred from this discrepancy.

The screen rejected adaptive forgetting, expert switching, and adaptive kernel
structure as standalone novelty directions. It did not establish full-model
equivalence to KSKBL, and it did not identify a task-level gap from which a
distinct operator could be derived. No candidate, implementation, test,
benchmark, or learning experiment was created. Added the scope and citations
to `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, and `DESIGN_SPACE.md`; added P46–P47
to `PITFALLS.md`; updated originality limits and phase status. This leaves
Phase 3 open and Phases 4–6 incomplete.

### 2026-12-05 — Phase 7–8 execution gate

Read the roadmap definitions in the internal project specification: Phase 7
is performance engineering and Phase 8 is comparative evaluation. Neither
can yield valid KSKBL evidence without a Phase 3-admitted mechanism that
passes Phases 4–6.
Because all K0–K8 candidates remain rejected, no Intel/CPU/GPU profiling,
baseline comparison, or ablation was run. Phase 7 and Phase 8 remain not
started; diagnostic profiling would misrepresent rejected mechanisms as the
KSKBL core. Updated `PHASE_STATUS.md` to track these gates explicitly.

### Phase 2–3: K9 positive exponential-mixture history kernel — 2026-12-05

Started from a concrete bounded-state filtering problem: approximate a
causal power-law lag response over a stated finite horizon. The gamma
integral gives an exact continuous positive mixture of exponentials. A
finite positive quadrature suggests the hypothesis
\(g(j)\approx\sum_m a_m\lambda_m^j\), realized by
\(s_{t,m}=\lambda_m s_{t-1,m}+\sqrt{a_m}\psi_\theta(x_t)\). An explicit
inner product over flattened recurrent mode states is a positive-definite
kernel for any fixed feature map, by the standard Gram quadratic-form
argument. This establishes a mathematical property of the proposed feature
map, not an original kernel or a learning result.

The anti-review found the central finite-mode power-law memory component in
FRAC (Kobyzev et al., arXiv:2609.36314v1, full official arXiv HTML inspected).
The K9 nonselective mode bank is a restricted component overlap; the full
FRAC architecture is not asserted equivalent. A conditional proof was added:
if the fixed FRAC mode bank has rates rho_m, writes kappa_m > 0, reads d_m > 0,
and no direct path, K9 with lambda_m = rho_m, a_m = d_m kappa_m, and state
scaling sK_m = sqrt(a_m) sF_m / kappa_m has identical outputs. This is an
exact intersection under matched coefficients, not class-wide equivalence.
FRACTAL (PMLR 306, ICML 2026) is adjacent fractional recurrent-memory prior
art; only the official record and abstract were inspected. RetNet's primary
arXiv full text was inspected and shows fixed exponential decay factors
across retention heads. RetNet uses content-dependent key/value state and
query reads, so this is multi-timescale component overlap rather than
equivalence to the Keyless K9 filter. Tino's recurrent temporal feature
kernels and Al-Shedivat et al.'s learned recurrent kernel embeddings already
establish state-induced sequence kernels. Yau et al. (ICLR 2026) establish
broad prefix-scan / sequential-parallel model classes. Yin et al. (2026)
establish neuron-wise binary selective identity updates; these are a separate
adjacent mechanism, not an equivalence claim. Lee et al. (2026) analyze the
separation between shared recurrent storage and query-dependent read
pathways, which informs the capacity boundary but is not a K9 algorithm.

K9's own derivation lacks a finite-mode error bound, a mode-selection rule,
and a demonstrated task capability absent from the closest methods. Its state
is a diagonal linear system, with K0 as the one-mode case. The one-step
prediction loss is standard and does not create a distinct learning
mechanism. **Decision: Rejected before core implementation.** No PyTorch core,
candidate correctness suite, performance measurements, or learning
experiments were added. A subsequent source recheck found Song (2026,
arXiv:2610.08816v2, Theorem 1), which supplies an external target-specific
forecast-risk rate for the aligned power-law filter under stricter stationary
process and linear-state assumptions; see the follow-up below. This does not
change the statement that K9 itself derived or instantiated no such bound.

This review also attempted to advance the requested roadmap through Phase 8.
Phase 7 is hardware performance engineering; Phase 8 is fair benchmarking
and ablation. Because there is no candidate admitted by Phase 3 and no
correctness- and learning-validated core from Phases 4–6, executing either
phase on K9 or the rejected diagnostics would produce no valid KSKBL evidence.
The gate review was recorded, but Phases 4–8 remain incomplete and no
performance or comparative result is claimed.

An isolated NumPy witness was added at
research/candidates/K9/verify_fixed_bank_equivalence.py and run with Python
3.14.7 and NumPy 2.5.5. Maximum state error was 4.44e-16, maximum output
error was 2.22e-16, and the minimum eigenvalue of one finite prefix-feature
Gram matrix was -7.78e-14, consistent with float64 roundoff. The script
checks the derived coordinate identity and one numerical Gram matrix only;
the analytic PSD proof is the feature-inner-product argument. This is not a
general test suite, uniform approximation proof, learning result, performance
measurement, or originality evidence.

### 2026-12-05 — K10 query-free stable pooling screen

Started from the constrained question of whether itemwise query-free
relevance scoring can produce a causal, fixed-memory weighted summary. For
scores \(a_i=g(x_i)\) and values \(v_i=f(x_i)\), defined the prefix output as
\(p_t=\sum_{i\le t}e^{a_i}v_i/\sum_{i\le t}e^{a_i}\). Subtracting the running
maximum gives the stable normalizer and numerator states. The recurrence and
chunk merge were derived from their defining sums. The merge is associative
because it represents addition after common rescaling; permutation invariance
of the terminal itemwise pool follows because both numerator and denominator
are sums over the paired items.

Inspected the official AAAI proceedings record and paper for Long et al.
(2018), the author-hosted published PDF for Liu et al. (2024), official arXiv
v2 texts for Milakov and Gimelshein's online softmax and Dao et al.'s
FlashAttention, and Gao and Xu's official arXiv v3 text including Theorems 1
and 2. The prior-art record now distinguishes three meanings of “Keyless
Attention”: annotation-level pooling with a bidirectional encoder, hierarchical
itemwise embedding pooling, and query-to-cached-value attention. The latter
paper's single-head attention-logit match requires square full-rank \(W^V\);
its multi-head result requires full column rank and a stated column-space
inclusion. Neither conditional result establishes equivalence to KSKBL.

K10 is rejected before core implementation. The pooling rule is established
query-free weighted aggregation; its stable update is standard online softmax
with a weighted numerator; the terminal itemwise form is permutation
invariant; and no positive-definite kernel participates in a learning rule.
An isolated witness ran under Python 3.14.7 and NumPy 2.5.5 with seed
20261205: maximum absolute errors were 0 for tokenwise evaluation, 2.22e-16
for chunk combination, 0 for the two associative merge orders, and 2.22e-16
for permutation. The maximum tested normalizer was within the analytic
\([1,37]\) bound. These are finite numeric checks, not proofs of novelty or
learning utility. The existing suite reported 67 passed in 1.63 seconds under
Python 3.14.7 and PyTorch 2.15.0+cpu. Pyink left the witness unchanged and
Pylint rated it 10.00/10.

Updated `candidates/K10/DERIVATION.md`, the isolated witness, prior-art,
similarity, foundation, originality, provenance, pitfalls, phase, README, and
reproducibility records. No PyTorch core, learning experiment, performance
profile, or fair comparative benchmark was created. Phase 3 remains open;
Phases 4–6 remain incomplete. Phase 7–8 remain not started because running
them on rejected candidates would not produce KSKBL evidence.

### 2026-12-05 — K11 RKHS innovation-filter screen

Continued the search under the stricter requirement that KSKBL's core be a
kernel mechanism over causal sequence information, rather than merely a model
with the Transformer Key projection removed. Screened the hypothesis of a
causal RKHS state advanced by a transition operator and corrected by a
kernelized observation residual. Read the primary full text of Gebhardt,
Kupcsik, and Neumann's 2019 Kernel Kalman Rule, including its innovation gain,
empirical update equations, covariance recursion, and finite-subspace
representation. Compared the mechanism with the official ICML 2009
conditional-embedding filter paper and Ke, Tanaka, and Kawahara's AISTATS
2025 ELTO paper and full preprint. Also checked Jorgensen and Tian's
operator-valued kernel framework for foundation-level context.

The generic state-prediction and feature-residual correction has direct
equation-level component overlap with KKR; its fixed/subspace representation
does not rescue the novelty claim. ELTO and conditional mean embedding are
adjacent prior art. No concrete sequence-learning task gap was established.
The finding is scoped: this is not full-model equivalence to a neural
next-token architecture, and it does not imply that all RKHS filters violate
the project-specific Keyless definition. K11 is rejected before core
implementation. No PyTorch code, correctness test, learning experiment, or
performance run was made. Added the K11 screen and equation comparison, a
stricter core-kernel admission checklist, four prior-art records, and P53.
Phases 1–3 remain in progress; Phases 4–6 remain incomplete. Human review is
pending.

### 2026-12-05 — continuation-sufficient memory and kernel-attention screen

Continued the finite-state sequence-information investigation with Alvarez's
35-page arXiv preprint *Prediction Is Not a Sufficient Memory State*
(arXiv:2610.13881v1). Inspected the stated assumptions and relevant results
for ridge continuation-state dimension, bounded logistic updates,
finite-bit average one-update ridge risk, and kernel-attention closure,
including Appendix F's continuation probes and feature-section dimension
argument. The general attention theorem assumes a strictly positive score
function and does not require Mercer positive definiteness; exponential dot
product is a positive-definite special case. The paper explicitly states
that it does not propose a new regression algorithm or claim trained-model
gains.

The kernel-attention theorem gives an exact boundary for its own query-to-key
operator: finite-dimensional kernel-section span yields a finite exact state
for positively weighted histories; infinite span does not, under the stated
continuity and positivity assumptions. Open-domain exponential attention
with distinct real keys has a length-dependent exact state dimension. This
mechanism stores/query-addresses token keys and values, so it is not a
Keyless KSKBL core. Its result must not be copied as a KSKBL algorithm or
transferred to a different learner without a reduction. K10's weighted pool
has a fixed-query algebraic restriction of the numerator/denominator
calculation, but the source does not give K10 a kernel-learning rule or order
sensitivity. K2's worst-case TV packing bound remains mathematically distinct
from the source's task-specific continuous-state and randomized average-bit
results.

No new candidate, code, test, or experiment was created. Expanded the Alvarez
prior-art entry, added the continuation-state audit and P54, and cross-linked
the K2 resource record. The source was not independently reproduced, and its
peer-review status was not verified. No Phase 3 candidate has passed;
Phases 4–6 remain incomplete.

### 2026-12-05 — recurrent decayed signature-feature screen

The targeted prior-art search located Tóth, Adachi, Osborne, and Oberhauser,
“Learning to Forget: Bayesian Time Series Forecasting using Recurrent Sparse
Spectrum Signature Gaussian Processes,” AISTATS 2025, PMLR 258:4654–4662.
The published paper defines Random Fourier Decayed Signature Features
(RFDSF), a data-driven forgetting mechanism over random Fourier signature
features, with variational Gaussian-process prediction and a one-pass
recurrent sequence transform.

This closes a generic “signature feature state plus learned/adaptive decay”
direction as a standalone novelty claim. It does not prove equivalence to an
unspecified KSKBL architecture. In the paper, each signature-level feature
weights each increment by its age and a channel-wise exponential decay; its
state recurrence multiplies the previous level by \(\lambda^{\odot m}\) and
adds products of lower-level states with current lifted increments. The
paper learns random Fourier feature distributions and a Bayesian linear
readout using variational inference. Under this repository's definition, its
feature state is keyless and its random Fourier signature kernel participates
in learning, making it close architectural prior art. Reusing the same
feature map and recurrence would be a substantially equivalent core
operator. The full RS\(^3\)GP objective is not asserted equivalent to every
possible KSKBL learner.

Inspected the official PMLR proceedings PDF pages for Eqs. 13–19 and 25–29,
Algorithms 1–2, and the arXiv HTML. Read the authors' public
`tgcsaba/rs3gp/src/_s3gp_model/_feature.py` implementation without copying or
running it; it registers `raw_decay` as a trainable parameter constrained to
\([0,1]\). The listed variational posterior covers readout, frequencies, and
phases, but not decay. The authors state work complexity
\(O((M+W)MLD+MLDd)\), linear in sequence length when other design dimensions
are fixed. Neither the implementation nor experiments were executed or
independently reproduced.
The existing signature-kernel and kernel causal-state records remain
relevant additional prior art.

The remaining question is not yet a candidate: specify a process family,
continuation probes, objective, and state budget where the positive-definite
kernel changes a genuinely keyless state transition or learning rule; then
derive a falsifiable risk or capability result and search that narrower
problem before writing an equation. This pass produced no operator, theorem,
code, test, or experiment. Phases 1–3 remain in progress, no candidate has
passed the originality gate, and Phases 4–6 remain incomplete. See
`PRIOR_ART.md`, `DESIGN_SPACE.md`, `SIMILARITY_AUDIT.md`, and P55 in
`PITFALLS.md` (P55–P57).

### 2026-12-05 — kernel causal-state mechanism screen

The primary papers by Brodu and Crutchfield (2022) and Jurgens and Brodu
(2025) were inspected to sharpen the project's kernel and Keyless boundaries.
The former defines predictive-equivalence causal states as RKHS embeddings of
conditional future laws and develops state evolution and prediction. The
latter's empirical estimator solves for weights over a stored set of past
windows and embeds paired future windows, then uses diffusion coordinates to
analyze predictive structure. Its stated application scope leaves inference
of the empirical state dynamics to future work; this limitation does not
apply to the earlier paper's evolution-operator result.

This makes generic RKHS predictive-state semantics, characteristic-kernel
future-law embeddings, and kernel similarity between such states direct prior
art. The empirical estimator also performs query-to-training-window kernel
lookup; this differs from a token-indexed KV cache but remains sample-support
retrieval that must be disclosed. Neither the 2025 diffusion coordinates nor
a finite neural parameterization prove an exact, data-independent recurrent
state closure.

No new candidate, equation, theorem, code, test, experiment, or performance
claim was produced. The audit is a design boundary, not full-model
equivalence or a global originality result. A task-level gap and state budget
are still missing, so Phase 3 remains open and Phases 4–6 remain incomplete.
See PRIOR_ART.md, SIMILARITY_AUDIT.md, KERNEL_CAUSAL_STATE_SCREEN.md, and
P58 in PITFALLS.md.

### 2026-12-05 — fixed-dimensional predictive-kernel filter screen

The task-first search for support-free, fixed-size kernel predictive states
located two close primary sources: Hefny, Downey, and Gordon's RFF-PSR
(AAAI 2018) and Hefny et al.'s RPSP (ICML 2018). RFF-PSR uses predictive
states for future observations conditioned on future actions, random Fourier
features, kernel embeddings, moment matching, and recursive filtering.
RPSP uses a linear predictive-state extension followed by kernel Bayes
conditioning, a finite RFF/PCA representation, and backpropagation through
time on a prediction-regularized recurrent filter.

These are direct prior art for fixed-dimensional, kernel-feature,
keyless-in-the-project's-operational-sense predictive sequence updates and
differentiable training, in controlled partially observed settings. They do
not establish complete-model equivalence to generic next-token modeling:
the action-conditioned finite-horizon predictive target and policy objective
are material scope differences. They do rule out claiming the generic
combination of fixed state, kernel features, recurrence, and prediction loss
as a KSKBL innovation.

No K12 candidate, new equation, code, test, experiment, or performance result
was produced. The existing Phase 3 gate remains open. Phases 4–6 remain
incomplete because no candidate has passed originality review. See
PRIOR_ART.md, SIMILARITY_AUDIT.md, KERNEL_CAUSAL_STATE_SCREEN.md, and P59 in
PITFALLS.md.

### 2026-12-05 — recurrent kernel sequence-model boundary

The search was broadened from predictive-state filters to the general
keyless sequence-kernel category. The primary NeurIPS 2019 paper by Liang,
Wang, Li, Henao, and Carin was inspected at equation level. It derives a
recurrent kernel machine with finite memory cell
`c_t = X̃ x_t + q_θ(c_{t−1})`, kernel feature output `h′_t = q_θ(c_t)`,
and learned readout `y_t = A h′_t`. The paper states a Mercer condition,
derives recurrent feedback and dynamic-gate variants, and evaluates
next-word prediction on Penn Treebank and WikiText-2.

Under the repository's operational definition, the RKM carries a fixed
recurrent state and does not retrieve token-indexed past values via
query-to-token-address lookup. This is direct prior art for keyless recurrent
kernel sequence learning. It rules out treating that broad combination as
unoccupied, but does not prove complete-model equivalence to an unspecified
KSKBL architecture. It reinforces that the project's distinction cannot be
“remove the Transformer Key matrix.”

No candidate was opened, and K0–K11 dispositions did not change. No new
algorithm, code, test, or experiment was produced. The paper's experiments
were not reproduced. Phase 1 and Phase 2 remain in progress; Phase 3 remains
open; Phases 4–6 remain incomplete. The search remains targeted, and human
review is pending. See PRIOR_ART.md, SIMILARITY_AUDIT.md,
KERNEL_CAUSAL_STATE_SCREEN.md, DESIGN_SPACE.md, and P60 in PITFALLS.md.

### 2026-12-05 — parallel-scan semantics for kernel recurrences

After recording the 2019 recurrent-kernel sequence model, the search checked
whether its sequential recurrence leaves parallel training as an unoccupied
mechanism. The RKM paper explicitly notes that its hidden-state computation
is sequential and undermines parallel training. This describes its stated
recurrence, not a lower bound on all reformulations.

The full ICLR 2026 paper by Yau et al. was then inspected. Prefix-Scannable
Models (PSMs) cover associative affine scans and define non-associative
aggregation under a fixed Blelloch tree. Their binary-counter streaming
algorithm reproduces that same tree with logarithmic aggregate-root memory.
The paper claims amortized constant aggregation calls online. For
non-associative operators, the tree semantics differ from the left fold in
general. The elementary operator
`a ⊕ b = a + b + a²b²` has identity zero yet produces 41 for
`(1 ⊕ 1) ⊕ 2` and 57 for `1 ⊕ (1 ⊕ 2)`.

PSM is direct computational prior art for generic parallel prefix trees and
sequential/parallel consistency under tree semantics. The framework does not
require a Mercer kernel or the project's Keyless read path. Its general
non-associative state grows logarithmically with chunk count; fixed-state
affine scans are also an established family. No complete PSM/RKM equivalence
is claimed. No new K12 candidate, operator, KSKBL implementation, model test,
experiment, or performance claim was produced. A finite symbolic consistency
check is recorded below. Phase 3 remains open and Phases 4–6 remain
incomplete. See `PREFIX_SCAN_SCREEN.md`, `PRIOR_ART.md`,
`SIMILARITY_AUDIT.md`, `DESIGN_SPACE.md`, and P61 in `PITFALLS.md`.

### 2026-12-05 — PSM emitted-prefix operation count

A closer read of Algorithm 2 in the ICLR 2026 paper found that the pseudocode
emits each prefix by folding all occupied binary-counter roots. For a prefix
of length `m`, this is `popcount(m)` calls to the general aggregation
operator, separate from the carry merges. Since
`Σ_{m=1}^R popcount(m) = Θ(R log R)`, where `R` is the number of chunks, the
displayed pseudocode does not itself show the claimed amortized `O(1)` total
work per output prefix. Appendix E's work argument counts carry merges, while
the displayed work argument does not mention this fold.

An `O(log R)` cache of prefix folds is sufficient: keep the MSB-to-current
root fold for each occupied level, where a cache at level `k` stops at that
root and excludes lower levels. When a carry creates a root at `k`, the
nearest occupied higher level `j` and its cache are unchanged; set
`P_k = Agg(P_j, carry)`, or use the carry directly if no such `j` exists.
This preserves the MSB-to-LSB fold and adds at most one aggregation per
insertion, while carry merges remain amortized constant. The number of root
array slots inspected while locating `j` is also `O(R)` over a stream: for
`R = 2^L`, prefixes whose lowest two set bits are separated by `d` positions
occur `2^(L-d) - 1` times, so total probes are
`Σ_{d=1}^{L-1} d(2^(L-d)-1) < 2R`; arbitrary `R` is bounded by the next
power of two. This is a unit-cost slot-access bound, not a hardware claim.

The standalone diagnostic `research/diagnostics/psm_prefix_cache_audit.py`
matched exact parenthesizations for the printed root fold, the cached update,
and an independently constructed static Blelloch scan. It checked every
prefix through 512 chunks and non-power-of-two lengths 3, 7, 17, 37, and 255
with right-padding by identity leaves.
At 512 chunks it counted 2,816 calls for the printed procedure, 1,013 for the
cached update, and 968 root-level inspections. This finite check validates
the transition implementation and counts, not the general proof or device
runtime. The cache is an accounting repair, not a new algorithm or a
refutation of the PSM result. See `PREFIX_SCAN_SCREEN.md`,
`SIMILARITY_AUDIT.md`, and P62 in `PITFALLS.md`.

### 2026-12-05 — K12 finite-group product state and kernel readout

Derived a candidate from the requirement that a fixed causal state retain
order without token-address lookup: compose finite-group elements and place a
PSD kernel on the resulting group state. The sequence kernel is PSD by a
feature-map pullback proof. The update is the cumulative-product task studied
by Marchetti et al. (ICML 2026). The review inspected the authors' arXiv v2
full HTML, including Eqs. 19–21: they construct a quadratic RNN whose decoded
output at each step is the encoding of the prefix product, with hidden width
independent of sequence length. Eqs. 22–26 give a balanced parallel
construction. This is overlap in computed task and prefix semantics, not an
identity between the paper's nonlinear hidden state and K12's direct abstract
group state; the paper also states that its construction does not analyze
whether gradient descent finds it. Fukumizu et al. (NeurIPS 2008) establish
the relevant positive-definite group-kernel theory.

The group state loses all distinctions within the same product fiber. In
\(S_3\), histories \((a,b)\) and \((ab,e)\) have the same product but
different final tokens, which gives an exact counterexample for a
last-token-dependent next-token target. The proposal also specifies no
trainable map from continuous inputs to group elements and no distinct
learning objective. Rejected K12 before implementation; this is component
overlap, not a claim of complete-model equivalence to every kernel readout.
Updated its derivation, prior-art, similarity, originality, provenance,
pitfall, and phase records. No code, tests, training, or experiments were
created. Phase 3 remains open; Phases 4–6 remain incomplete.

### Phase 1–2 follow-up — infinite-memory logistic prediction, 2026-12-05

Inspected the official arXiv v3 HTML and abstract for Aggarwal's logistic
source model, minimax regret theorem, horizon-specific active set, ONS
update, and stated computation/storage. Independently checked the active-set
growth implication: for each fixed lag j with r_j > 0, n_{T,j}r_j^2
eventually exceeds one as T increases. Thus an infinite-support envelope
makes the ONS active set unbounded with horizon; for nonincreasing
exponential and polynomial envelopes, the threshold yields logarithmic and
$T^{1/(2s)}$ scales in the regimes described in the paper.

This online learner maintains parameter/covariance state and an input
buffer. Those resources are distinct from a neural layer's history state.
The source is direct task-level prior art for its bounded-coefficient
infinite-lag logistic prediction objective, but it is neither a Mercer
kernel learner nor a fixed-state KSKBL architecture. Its ONS update is
established machinery, and no candidate was inferred from it. Updated the
prior-art, similarity, design-space, pitfall, and phase records. No code,
test, benchmark, or model experiment was added. Phase 3 remains open and
Phases 4–6 remain incomplete.

### Phase 1–2 follow-up — online approximate Bayes and sparse GP, 2026-12-05

Inspected Ohn's official arXiv v1 HTML for the general predictive comparison
theorem and both online applications relevant to state resources. In
Section 4, i.i.d. categorical contexts select fixed coordinate parameters
in a canonical exponential family. The conjugate posterior stores
coordinate counts and response sums; Algorithm 2 updates only the first m
coordinates and leaves the prior on the tail unchanged. Under its oracle
Sobolev/prior assumptions, m ≍ T^(1/ζ), ζ = a + 2s + 1, yields the stated
minimax predictive regret order with O(m) storage and O(1) update work per
observation apart from a scalar normalizer calculation. This is not a
memory lower bound.

Section 5 studies random-design GP regression. Its sparse variational
posterior uses population spectral features and a Sherman–Morrison
covariance update costing O(J^2) per observation. The rank J grows as
T^(d/(d+2s)) for the reported regret order. This overlaps generic
streaming sparse-GP posterior updates but does not create an
order-sensitive state over temporal input history.

The Section 4 sufficient statistics and Section 5 regression statistics
are commutative aggregates of sample pairs. This distinguishes online
sample processing from the project's causal, order-sensitive sequence
task. No candidate was created and no implementation, test, benchmark, or
experiment was run. Updated prior-art, similarity, design-space, pitfall,
phase, and AI-usage records. Phase 3 remains open; Phases 4–6 remain
incomplete.

### Phase 2 — predictive sufficiency boundary, 2026-12-05

Starting from the sequence-prediction question rather than an update formula,
I fixed a history `H`, deterministic compressed state `S=f(H)`, future block
`Y`, and log-loss objective. Direct conditioning gives
`R(S)-R(H)=E[KL(P(Y|H)||P(Y|S))]`; equality holds exactly when the
conditional laws agree almost surely for that specified target. A simple
separator construction shows that a one-step partition at one prefix need
not preserve a two-step continuation. Adversarial review also established
the closure implication: exact one-step sufficiency at every reachable prefix
plus a closed state update implies all finite-horizon laws by induction.
Strictly proper losses give the analogous zero-risk criterion through their
associated divergences, subject to their domain and integrability
assumptions.

This is established decision theory and predictive-state semantics. PSRs,
causal states, and kernel causal-state inference are direct prior-art context;
no distinct KSKBL mechanism follows. Added a scoped theorem note, design
constraint and P67–P68 to prevent both overclaims and an overbroad no-go
reading. No numbered
candidate, implementation, test, training run, or experiment was made. Phase
3 remains open and Phases 4–6 remain incomplete.

### Phase 1 — path-kernel scoring and prequential objectives, 2026-12-05

Inspected Bonnier and Oberhauser's arXiv full text on scoring rules over
paths and signature features; Pacchiardi et al.'s JMLR paper on prequential
scoring-rule training and its consistency conditions; and Dodson and Dutta's
arXiv v2 full text defining a signature-kernel score over future paths and
training a sliding-window generative U-Net with a prequential objective.
The latter gives pairwise kernel evaluations among forecast samples and
forecast-to-observation path terms. The paper reports numerical instability
for some kernels/high-dimensional settings; its weather experiments were not
reproduced.

This screen blocks originality claims based only on a kernel score, path
signature score, or prequential sequence objective. It does not show full
equivalence to a KSKBL fixed-state recurrent architecture. No K13 was opened;
no code, tests, model training, benchmark, or experiment was added. Updated
the prior-art, similarity, design-space, kernel-causal-state, pitfall,
phase-status, AI-use, and provenance records. Phase 3 remains open and Phases
4–6 remain incomplete.

### Phase 2 — strict-score quotient and path-score cost, 2026-12-05

From the conditional-risk identity, derived that all strictly proper scores
on the same target-law class have the same zero-risk history partition:
conditional target laws must agree almost surely. A characteristic kernel
score changes the divergence geometry but not the exact quotient; a
non-characteristic kernel can collapse distinct laws. Different divergences
can still rank approximate finite-state compressions differently. This is a
standard consequence of strict propriety, not a novel state theorem.

Counted the signature-kernel score's reported ensemble terms as
`O(P M^2)` kernel evaluations per path window, and kept its conditional
per-kernel Goursat-solver cost separate from sampling, generation, gradient,
optimizer, and hardware costs. Added P71 to prevent treating that solver cost
as end-to-end complexity. No candidate or implementation was opened. Phase 3
remains open; Phases 4–6 remain incomplete.

### Phase 1–2 follow-up — predictive-state and compression screen, 2026-12-05

Inspected the primary HSE-PSR source and checked its state definition and
recursive update equations. The state is a conditional RKHS embedding
operator over future observation/action tests; the update conditions
extended tests on the selected action and applies kernel Bayes' rule to the
new observation. The infinite-RKHS Gram realization stores coefficients
over training histories, while the source also describes finite,
low-dimensional RKHS variants. This is direct mechanism-level prior art for
kernel predictive states, not full-model equivalence to an unspecified KSKBL
layer.

Also inspected the NPRD primary source. Its `I(Z; future) - λ I(past; Z)`
objective is the predictive information bottleneck already identified in
K1-B, and the paper uses recurrent encoder/decoder networks with finite
context blocks. This is direct objective-level overlap; NPRD is not a
sequence-kernel state transition.

Added `PREDICTIVE_STATE_AND_COMPRESSION_SCREEN.md` and updated the related
prior-art, design-space, originality, similarity, provenance, AI-use, and
pitfall records. Added P72 to prevent generic predictive-kernel-state or
predictive-compression claims. No K13 candidate, implementation, test,
benchmark, or experiment was created or run. K0–K12 dispositions remain
unchanged. Phase 1–3 remain open; Phases 4–6 remain incomplete. Human review
is pending.

### Phase 1–3 follow-up — restricted HSE-PSR mapping for K1-A, 2026-12-05

Sharpened the K1-A comparison using the primary HSE-PSR equations. For an
uncontrolled process represented with a singleton action and constant feature
one, and with a matching finite future-test feature map, the population
conditional covariance operators reduce to `C_(Y,A|h)=E[φ_m(Y)⊗1|h]` and
`C_(A,A|h)=1`. Evaluating the HSE-PSR conditional operator at the singleton
action gives exactly `E[φ_m(Y)|h]`, K1-A's state. This proves a restricted
representation-level specialization; it does not map HSE-PSR's complete
algorithm to K1-A. HSE-PSR additionally has test-extension operators and a
kernel-Bayes filtering update, while K1-A's fixed marginal state is not
recursively closed for unrestricted processes.

The same audit made the K1-B/NPRD relation explicit: from `Z-H-F`,
`I(H;F|Z)=I(H;F)-I(Z;F)`, so the compression objective and NPRD's
predictiveness-minus-rate objective differ only by the constant `I(H;F)`
for matching finite-block targets. This is exact objective equivalence, not
full-model or state-update equivalence.

### Phase 0–3 follow-up — kernel-core admission clarification, 2026-12-05

An audit of `FOUNDATIONS.md` found that its checklist permitted a kernel to
appear only in the training objective, which was weaker than the project
requirement that the core computation itself be a Keyless Sequence Kernel
mechanism. Tightened the operational gate: a specified positive-definite
kernel or equivalent feature map must determine or materially alter the
inference-time causal state formation, transition, or prediction readout.
A kernel used only in the loss, regularizer, initialization, or a diagnostic
is auxiliary and cannot qualify the core. Updated the predictive-sufficiency
and prequential-score constraints and clarified P69. This is a correction to
the project's admission contract, not an algorithm or novelty claim. No
candidate, code, test, or experiment was added; existing candidate statuses
and the Phase 3 gate are unchanged.

Updated the K1 derivation, similarity audit, originality summary, provenance,
and prior-art screen. Added P73 to distinguish state-object equivalence from
full-model equivalence. This is an elementary mapping to prior art, not a new
theorem or candidate. No code or tests were added or run. Candidate statuses
are unchanged; Phase 3 remains open and Phases 4–6 remain incomplete.

## 2026-12-05 — K13 truncated path-signature candidate rejected

Started from ordered finite-order interactions, exact chunk composition, and
a positive-definite similarity. The resulting truncated tensor-signature
state has the exact update (S_t=S_{t-1}\otimes_m E_m(x_t)), PSD kernel
(k_m(X,Y)=\langle S_m(X),S_m(Y)\rangle), and Chen chunk law. Its state
dimension is \(H_m=\sum_{j=0}^m d^j\), with a dense \(O(mH_m)\) update per
token. Primary-source screening found direct feature-family overlap with
Király–Oberhauser's sequentialized kernels and close recurrent state prior
art in Tóth et al.'s RFDSF model. K13 only raises K3's signature order; no
distinct learner or process-specific capability emerged. Rejected before
implementation. Added the full record in `candidates/K13/DERIVATION.md`,
updated the candidate register and similarity/prior-art records, and extended
P25. No code, tests, training, or experiments were added or run.

## 2026-12-05 — Distinguishing SSM operator kernels from Mercer kernels

Reviewed the anonymous OpenReview manuscript *On Structured State-Space
Duality*, marked under review at ICLR 2026. It calls the lower-triangular
input-output coefficient array of a causal SSM an “SSM kernel.” Derived a
two-step scalar instance \(M=\begin{bmatrix}0&0\\1&0\end{bmatrix}\), which
is asymmetric and therefore is not a real positive-definite Gram matrix.
This establishes that the source's general coefficient object is an
impulse-response operator, not an RKHS kernel on sequence examples; no claim
is made about every individual parameterization. Updated `FOUNDATIONS.md`,
`PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, and P75. No candidate, code, test, or
experiment was created.

## 2026-12-05 — Bai–Xue temporal-kernel forecasting screen

Added a scoped prior-art record for Weimin Bai and Hui Xue (2025), *A temporal
kernel for time series forecasting*. The official publisher preview describes
an attention-derived kernel machine, a spectral/arc-cos mixed kernel mapping,
and Bayesian learning. The publisher preview does not expose complete
equations or implementation, so exact Mercer conditions, inference-time
keylessness, fixed-state streaming, and equivalence to KSKBL remain
unresolved. Classified this as Potential Overlap at the broad component
level; no candidate was opened and no originality conclusion was assigned.
Updated `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `PHASE_STATUS.md`, and P76. No
code, tests, experiments, or reproduction were added.

## 2026-12-05 — equation audit of the KAPS-related eigenfunction filter paper

Read the authors' January 2025 arXiv v1 full HTML for *Spectral Eigenfunction
Decomposition for Kernel Adaptive Filtering* and compared its scope with the
official publisher-indexed abstract/introduction for their 2026 KAPS journal
article. The relationship between the two versions was not verified, so
equations from the 2025 paper are not attributed to the journal version.

The related paper's feature map is the normalized Gram-eigenvector
kernel-PCA/Nyström map. Its rank-one Gram eigensystem update cites existing
symmetric-eigenproblem and incremental-kernel-PCA work. The algorithm
processes scalar-response kernel-filter examples and stores a sample
dictionary; its eigenmap requires n kernel evaluations and an m-by-n
projection, while dictionary/eigensystem costs scale with n. This is adjacent
prior art for adaptive kernel subspaces, not a fixed-size causal state for
arbitrary raw sequence histories.

Independently derived a finite linear-kernel counterexample to exact
function-preserving weight transport in the 2025 paper's Algorithm 4. With
the dictionary changing from (1) to (1, 2), the one-dimensional feature map
remains exactly x; the zero-padding transfer changes the predictor x to x/5,
and the nearest-neighbor option gives 3x/5. This is a symbolic audit of those
two transfer choices, not a reproduction, not a judgment of the full filter,
and not a finding about the 2026 journal equations. Added
KAPS_TRANSFER_AUDIT.md and P78. The full Hallgren–Northrop 2018 arXiv HTML was
also checked: its rank-one kernel-PCA updates and incremental Nyström method
are direct component prior art. It cites Bunch–Nielsen–Sorensen for the
rank-one eigensystem primitive; the original 1978 full text was not
independently reviewed. Repaired LaTeX corruption in the audit note and
recorded the source-escaping pitfall as P79. Refined the prior-art,
similarity, K8, originality, design-space, phase, and provenance records. No
candidate or code was created; no tests or experiments were run. The Phase 3
gate remains open and Phases 4–6 remain incomplete.

## 2026-12-05 — infinite-memory predictive-state prior-art review

Reviewed the full arXiv v4 HTML for Wieck-Sosa and Shalizi's *Generative
Sequence Modeling for Infinite Memory Processes via Predictive States*,
revised 2026-11-17. Equations 3–17 and Theorems 1–3 define a recursively
predictively sufficient state and identify it through conditional
expectations of \(k\geq2p+1\) random Fourier functions on a finite future
block, under explicit state-space, injectivity, and analytic assumptions.
Theorem 1 extends one-step plus recursive predictive sufficiency to all
future horizons on standard Borel spaces. The RNN estimates witness
expectations; an MDN estimates the next-observation density. Traced the
\(2p+1\) count to Amir et al.'s finite-witness theorem (NeurIPS 2023), a
general analytic-embedding result rather than a sequence update.

The paper explicitly distinguishes the witness role of its random features
from the usual kernel-approximation use and says it is a theoretical study of
predictive-state modeling rather than a new architecture or training
procedure. An independent audit derives the finite-rank kernel on future
blocks and histories induced by the witness map. The source's injective
embedding and latent transition also imply an abstract conjugate update, but
the estimator does not compute it. This is substantial kernel-feature-state
prior art under the project's broad definition, not a complete-model
equivalence to an unspecified candidate. Synthetic and *C. elegans*
experiments were read as source claims and were not reproduced. Added
prior-art rows for both the sequence paper and its finite-witness theorem
source, similarity and design-space notes, the predictive-state screen entry,
and P83–P84.
No candidate, core code, tests, or experiment was added; Phases 1–3 remain
open and Phases 4–6 remain incomplete.

## 2026-12-05 — correction: induced kernel in predictive-state witnesses

The first pass recorded the authors' statement that their random Fourier
features are witnesses rather than kernel approximations, but described the
method too categorically as lacking a kernel-based state operator. This
confused the paper's stated algorithmic framing with the mathematical
consequences of its feature map. For the finite feature map \(\varphi\),
\(k_\varphi(u,v)=\langle\varphi(u),\varphi(v)\rangle\) is positive
definite, and the conditional feature means induce the history kernel
\(K_\varphi(h,h')=\langle Z(h),Z(h')\rangle\). On the theorem's assumed
predictive-state family, injectivity gives the abstract conjugate update
\(\widetilde{\tau}(z,x)=\Phi(\tau(\Phi^{-1}(z),x))\). This is a coordinate
reparameterization, not a new update, and the practical estimator does not
compute it; it learns the feature means with an RNN.

The corrected classification is substantial prior art for the project's
keyless kernel-feature state scope, without complete-model equivalence to an
unspecified KSKBL candidate. The finite-rank kernel is not generally
characteristic beyond the assumed state family. Added P84 and corrected the
similarity, prior-art, originality, design-space, and phase records. No
candidate or implementation was admitted; Phase 3 remains open and Phases
4–8 remain incomplete.

## 2026-12-05 — RFSF-TRP sequence-feature recurrence audit

Read Tóth, Oberhauser, and Szabó's full arXiv v2 HTML for Random Fourier
Signature Features and checked the SIAM publisher record. Equation 38 defines
the tensor-random-projected feature through a sum over increasing subsequence
indices. Independently partitioned the tuples by whether the newest increment
is selected, deriving a descending-degree fixed-width recurrence. Its
finite-feature inner product is positive semidefinite; the source's
approximation guarantees retain their stated regularity and moment assumptions.

This is direct component prior art for keyless ordered sequence features,
signature-kernel approximation, random tensor projection, and
linear-in-sequence-length construction. It is not complete-model equivalence
to a neural autoregressive learner: the paper evaluates an SVM over fixed
sequence features. An independent seeded NumPy diagnostic compared explicit
subsequence enumeration and recurrence at all 8 prefixes (maximum absolute
error 1.776e-15) and checked one realized Gram matrix (minimum eigenvalue
0.6419). This is a finite identity/PSD diagnostic, not theorem verification,
learning evaluation, or benchmarking.

No candidate was admitted and K0–K13 remain rejected as KSKBL cores. Added
RFSF_STREAMING_AUDIT.md, its diagnostic script, and cross-references in the
prior-art, similarity, design-space, phase, and pitfall records. No core code
changed; the repository test suite was not run. Phases 4–6 remain incomplete.

## 2026-12-05 — RFSF-DP recurrence and diagnostic layout follow-up

Continued the primary-source review through Definition 5, Eq. 31, Theorem 6,
Remark 7, and Algorithm 2. The RFSF-DP feature contains, for each of
\(r\) diagonal samples, tensor levels of dimensions \(2^m\). Partitioning
ordered increment tuples at the newest index yields the update
\(v_{m,q,t}=v_{m,q,t-1}+v_{m-1,q,t-1}\otimes
\delta\hat{\phi}_{m,q,t}\). Its state scales as
\(O(r2^M+d)\), and its per-token work is \(O(r(Md+2^M))\), consistent with
the paper's dataset cost. This gives fixed state only for fixed truncation;
the state is exponential in \(M\). The result is another established feature
construction, not a KSKBL candidate.

Extended the independent NumPy diagnostic to enumerate RFSF-DP tensor sums
and compare all prefix features with the derived recurrence. The first run
failed because the explicit oracle concatenated sample-major blocks while
the recurrence used the paper's degree-major direct-sum order. This was a
layout mismatch, not a mathematical counterexample. After aligning layouts,
the maximum absolute error was 8.882e-16 over 8 prefixes; the minimum Gram
eigenvalue was 0.09017. Added P81 to preserve the failure and its control.
These checks remain finite diagnostics, not theorem, learning, or performance
evidence. Pyink initially requested formatting; Pylint found three style
issues (an unused variable, excessive locals, and assigned lambdas). All were
corrected without suppressions; the final checks were Pyink unchanged and
Pylint 10.00/10. Added P82 to preserve this quality-control requirement.

## 2026-12-05 — K12 full-text equation-level review

Continued the K12 prior-art audit after locating the authors' arXiv v2 full
HTML and confirming the ICML 2026 proceedings record. Eqs. 19–21 construct a
quadratic Elman RNN whose decoded output is the encoded cumulative product at
each prefix, with hidden width independent of sequence length. Eqs. 22–26
construct balanced parallel composition. The equations establish direct
overlap in task and computed prefix map, not identity between the nonlinear
RNN hidden state and K12's abstract group state. The paper explicitly frames
these as constructive solutions, not a gradient-descent convergence analysis.
The reported experiments and code were not reproduced or run.

K12 remains rejected before implementation: its kernel is a standard PSD
pullback, no distinct learning objective or target capability is specified,
and the product state merges histories that some causal targets distinguish.
Added P77 to record the distinction between computed-function overlap, latent
state identity, and training convergence. Updated the candidate, prior-art,
similarity, originality, provenance, and phase records. No tests were run
because no code changed; Phases 4–6 remain incomplete.

## 2026-12-05 — Spectral Mean Flows prior-art screen

Inspected the full NeurIPS 2025 paper and arXiv v1 HTML appendix for
*Sequence Modeling with Spectral Mean Flows*. The method uses a product kernel
over fixed-length sequences, tensor-product RKHS mean embeddings, a rank-r
spectral approximation of an HMM conditional transition operator, and a
tensor-network contraction. It trains a sequence-level MMD vector field with
conditional flow matching and samples by integrating an ODE over all sequence
coordinates. The paper's flow time is distinct from sequence position.

The work is substantial adjacent prior art for kernelized global sequence
generation and spectral sequence-embedding factorization. It does not define
a causal next-observation operator or fixed-size online prefix state, and the
authors identify partial-observation conditioning as a limitation. A modeled
joint law may yield conditional distributions by disintegration, but the
published procedure does not supply an online fixed-size state realization.
This screen does not establish equation-level equivalence to a causal KSKBL
model, and it does not establish that causalization is impossible.
As a scope check, recorded the elementary binary copy-process witness: at the
midpoint, its (2^L) distinct point-mass future laws require (2^L) states
for uniform total-variation error below (1/2), by the same packing argument
as K2. This is not a new theorem. No candidate was opened, no source
code/data/figure was copied, and the reported experiments were not
reproduced. Added
`SPECTRAL_MEAN_FLOW_SCREEN.md`, cross-references in prior-art, similarity,
originality, design-space, and pitfall records, and P85. No code changed; no
tests or experiments were run. Phase 1–2 remain in progress, Phase 3 remains
open, Phases 4–6 remain incomplete, and Phases 7–8 remain not started.

## 2026-12-05 — memory-bounded online kernel selection screen

Inspected Li and Liao's full arXiv paper *Learnability in Online Kernel
Selection with Memory Constraint via Data-dependent Regret Analysis*,
including its supervised online setup, optimistic-mirror-descent experts,
adaptive sampling, buffer removal, main regret theorem statements, and
experimental methodology. Each expert is an RKHS predictor expanded over
buffered labeled examples. The paper proves data-dependent regret bounds for
hinge and smooth losses; its logarithmic buffer result for a low-loss
comparator depends on the smooth-loss assumptions. The budget is an abstract
memory-quanta-to-buffer-size relation, not a byte or sequence-state bound.

This is direct prior art for memory-bounded online kernel selection, but it
does not define a kernel on causal prefixes or an inference-time recurrent
state update. Replacing examples with history windows produces standard
support-vector retrieval over histories; whether such support storage meets
the project's Keyless criterion depends on the exact retained data and read
rule. Reusing the published buffer or expert algorithm would not be an
original KSKBL core. Added `ONLINE_KERNEL_SELECTION_MEMORY_SCREEN.md`, prior-
art and similarity entries, design-space constraints, P86, and cross-links.
No candidate or implementation was added; tests, benchmark reproduction, and
training experiments were not run. Phase 1 remains in progress, Phase 3
remains open, and Phases 4–6 remain incomplete.

## 2026-12-05 — selective SSM rough-path theory screen

Inspected the official NeurIPS 2024 paper's Linear CDE formulation, Theorems
4.1–4.3, Corollary 4.4, Proposition 4.5, signature expansion, and empirical
setup. It represents input-controlled linear recurrences as CDEs driven by
gated path transforms and expands their states into ordered signature terms.
Under the stated compact path and gate assumptions, dense CDEs approximate the
specified functional class; diagonal CDEs have a narrower closure, with
chaining restoring the target class at sufficient depth and width. Theorem
4.2 gives a target-wise random-matrix approximation result for a trainable
linear readout, not a finite-width universal guarantee.

For fixed parameters, independently derived the PSD kernel
\(K_\theta((X,t),(X',t'))=\langle Z_t^X,Z_{t'}^{X'}\rangle\) induced by the
finite CDE state feature. This is a standard feature-map consequence and is
not the paper's stated new kernel construction. It is direct component prior
art for keyless causal path features, gated higher-order interactions, and
random-reservoir readouts, without complete-model equivalence to any KSKBL
candidate. Added `SELECTIVE_SSM_ROUGH_PATH_SCREEN.md`, prior-art,
similarity and design-space entries, P87, and cross-references. No candidate,
code, test, or experiment was added or run; reported results were not
reproduced. Phase 1–2 remain in progress, Phase 3 remains open, and Phases
4–6 remain incomplete.

## 2026-12-05 — finite-state feature-kernel boundary

Derived the standard Gram-factorization lemma for an arbitrary map from
causal prefixes to a finite-dimensional state: every such map induces a PSD
kernel of rank at most the state dimension. This elementary identity is not
a KSKBL contribution. It shows that post-hoc positive definiteness alone
cannot establish that a recurrence computes a kernel mechanism. Added a
project-specific scope rule to `FOUNDATIONS.md`, P88 to `PITFALLS.md`, and a
clarification to the selective-SSM screen. The rule requires candidates to
specify a sequence kernel and derive an operative kernel-dependent update,
readout, or learning rule; it does not require pairwise kernel evaluation in
every valid implementation. No candidate was opened; K0–K13 are unchanged.
No code, tests, or experiments were added or run. Phase 1–2 remain in
progress, Phase 3 remains open, and Phases 4–6 remain incomplete.

## 2026-12-05 — kernel occupation readout prior-art screen

Inspected the full four-page official J-STAGE conference paper by Inui et al.
on Kernel Occupation Readout for oscillatory recurrent neural networks. The
method embeds the empirical distribution of recurrent hidden states with a
kernel mean embedding and trains a linear classification readout. Its
Gaussian-kernel implementation averages fixed random Fourier features and
can train the recurrent model and classifier end to end.

Derived the exact trajectory kernel
\(K_{\mathrm{occ}}(h,h')=(TS)^{-1}\sum_{t=1}^{T}\sum_{s=1}^{S}
k(h_t,h'_s)\). For any permutation of the hidden-state list, the empirical
occupation measure and its exact or finite-RFF mean embedding are unchanged.
The resulting collision concerns the readout; the upstream RNN may still
encode input order. Exact pairwise trajectory-kernel evaluation includes a
double sum over positions and the paper reports quadratic storage in the
training-sequence count. The finite RFF feature map has dimension \(2M\);
its feature projection costs \(O(Md_h)\) per hidden state, with an
\(O(M)\) accumulated feature vector for fixed \(M\). These are equation-
derived operation counts, not benchmarks.

This is direct prior art for kernel embeddings of recurrent trajectories and
sequence-classification readouts, not a causal next-token state transition.
A prefix-wise running mean is the standard empirical-KME update, not a new
operator. K0–K13 remain rejected; no candidate was opened. Added
KERNEL_OCCUPATION_READOUT_SCREEN.md, prior-art/similarity/design-space
entries, P89, and cross-references. No code, tests, or experiments were added
or run; the paper's reported results were not reproduced. Phase 1–2 remain
in progress, Phase 3 remains open, and Phases 4–6 remain incomplete.

## 2026-12-05 — K-prop temporal-filter terminology screen

Inspected the complete arXiv HTML/PDF and official NeurIPS 2026 downloads
listing for Liu et al.'s K-prop. It studies online gradient propagation in
feed-forward leaky networks by decomposing nested causal exponential
filters and propagating their scalar gains. The displayed impulse response
is `g_tau(t) = Theta(t) exp(-t/tau) / tau`. Under the lag-function
interpretation `k(t, s) = g_tau(t - s)`, `k(0, 1) = 0` and
`k(1, 0) = exp(-1/tau) / tau > 0`; therefore it fails the symmetry
condition for a real Mercer kernel. A separate symmetric autocorrelation
construction might be positive definite, but it is not the object defined
as K-prop's temporal filter.

Classified K-prop as adjacent prior art for temporal-filter gradient
decomposition, not as a kernel-based causal sequence-state operator or a
complete-model equivalent to KSKBL. Added
`TEMPORAL_FILTER_KERNEL_SCREEN.md`, prior-art/similarity/design-space
cross-references, and a clarification to P75 and `FOUNDATIONS.md`. No
candidate was opened; K0–K13 remain rejected. No code, tests, or experiments
were added or run. Phase 1–2 remain in progress, Phase 3 remains open, and
Phases 4–6 remain incomplete.

## 2026-12-05 — weighted-automata sequence-kernel screen

Searched for established sequence-kernel mechanisms that could be mistaken
for a keyless causal kernel learner. The ACM 2017 and Elsevier 2021 publisher
records for Bellaouar, Cherroun, Nehar, and Ziadi report weighted automata
for subsequence features and pairwise kernel evaluation via intersection
automata. A public pre-proof preview contained corrupted placeholder text,
so only publisher records and abstracts were used. Exact PSD assumptions,
online state semantics, and memory growth remain unverified. This is direct
prior art for automata-based sequence-kernel evaluation, not evidence of
equivalence to a fixed-state next-observation learner. Added
`WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md` and P96. No KSKBL candidate or
implementation was created; no tests or experiments were run. K0–K13 remain
rejected and Phases 4–8 remain gated.

## 2026-12-05 — exact discrete history realization screen

Read the full primary arXiv text of Zhou, Gao, and Li, “Discrete History
Operators: Exact State-Space Realization for Sequence Memory”
(arXiv:2611.07396). For a prescribed linear state \(x_k=K_kh_k\) and
history transport \(h_{k+1}=S_kh_k+E_{k+1}u_{k+1}\), checked the exact
closure condition \(K_{k+1}S_k=A_kK_k\) and, under surjectivity, its
equivalent kernel-inclusion criterion. The direct well-definedness argument
shows that discarded history directions must remain irrelevant after
transport. The paper's finite-horizon augmentation is scoped to linear
realizations; it does not cover nonlinear state encoders.

Inspected the stationary Meixner recurrence and verified its one-state
update \(p_{t+1}=\sigma p_t+(1-\sigma)u_{t+1}\). The rescaling
\(p=(1-\sigma)s\) makes it the same state update as K0. The paper's
\(O(N)\) cost is per input at fixed state width; its coordinate scaling has
condition number \(\sigma^{-(N-1)/2}\), with no uniform floating-point
error bound established. The DHO paper defines no Mercer kernel or learning
objective, so its exact history realization is prior art for linear memory
design but not a KSKBL core. Added
`DISCRETE_HISTORY_OPERATOR_PRIOR_ART_SCREEN.md`, the K0 relation, P95, and
cross-references. No K14 or accepted candidate was created. One diagnostic
regression test checks the K0/Meixner rescaling; it cannot establish
originality or learning ability. Phase 1–2 remain in progress; Phase 3
remains open; Phases 4–6 are incomplete and Phases 7–8 remain gated.

## 2026-12-05 — kernel state-space model family screen

Inspected the full author-hosted ICME 2014 and IEEE TCSVT 2017 papers on
kernel state-space (KSS) modeling. Independently compared the model equations
with the repository's admission criteria: the model combines a finite
latent linear recurrence, an RKHS observation feature, online kernel-PCA /
state updates, parity-space residual detection, and a Binet–Cauchy kernel
between modeled trajectories. Its kernel-based sequence-model family is
direct prior art that satisfies the project-specific Keyless criterion at
the sequence-history level. The observation kernel and model-comparison
kernel have distinct domains. The published interaction-recognition system
is not claimed to be completely equivalent to an unspecified KSKBL learner.
Added `KERNEL_STATE_SPACE_PRIOR_ART_SCREEN.md`, cross-references in the
foundations, design, originality, and prior-art records, and P94. No K14 was
opened. No implementation, test, experiment, or paper reproduction was made.
Phase 1–2 remain in progress; Phase 3 remains open; Phases 4–6 are
incomplete and Phases 7–8 remain gated.

## 2026-12-05 — EWS and Volterra-signature prior-art screens

Inspected the complete arXiv HTML for Bloch et al.'s “Extending SSMs with
the Exponentially Weighted Signature” (arXiv:2603.19198v3) and Hager et
al.'s “The Volterra Signature” (arXiv:2603.04525v2). The EWS defines a
learnable causal matrix-exponential weighting of ordered signature features,
a tensor-state CDE, an associative scan, and closed-form links to depth-one
SSM, Mamba, and Mamba-2 components. The Volterra signature defines
kernel-weighted ordered path interactions, a path kernel with an integral
equation, and finite-mode tensor-algebra dynamics. The EWS feature map
induces a PSD path kernel at finite truncation; this is an independently
derived Gram identity, not the source paper's main algorithmic claim.

Compared EWS and Volterra signature equations: they coincide at level one
for matching exponential weighting, but differ above level one because EWS
weights relative to the terminal time while Volterra signature weights
relative to the next integration vertex. The temporal response in Volterra
signature is not itself necessarily a Mercer kernel; the induced path
kernel is PSD. Finite response modes do not make the full tensor state
finite-dimensional across all levels. Added two source screens, prior-art
and similarity records, design constraints, K13 addendum, and pitfalls
P91–P93. K0–K13 remain rejected; no candidate, code, tests, or experiments
were added. Phases 1–2 remain in progress, Phase 3 remains open, and Phases
4–8 remain gated.

## 2026-12-05 — kVNN polynomial-kernel Volterra screen

Inspected the full arXiv HTML by Yun, Krim, and Bao, “KVNN: Learnable
Multi-Kernel Volterra Neural Networks” (arXiv:2604.15141), and verified the
conference title in the official NeurIPS 2026 downloads. The paper defines
`K_r(x, x') = (x^T x')^r` and uses learned centers in finite expansions
`sum_{r,i} gamma_{r,i} K_r(x, w_{r,i})`, separated into order-specific
branches. Its PSD multi-kernel theorem uses nonnegative squared weights; its
finite-atomic theorem represents truncated Volterra polynomials using a
finite set of these atoms.

Derived the exact component overlap boundary: the polynomial-kernel atom
and learned-center expansion are direct prior art for any KSKBL proposal
using the same local operator. Changing the domain from local input `x` to
recurrent state `h_t` alone does not distinguish that operator. kVNN's
reported architecture is a convolutional image/video construction and does
not define a causal prefix-state update, so complete-model equivalence is
not established. Added `KVNN_PRIOR_ART_SCREEN.md`, prior-art, similarity,
design-space and white-paper notes, originality guidance, and P90. No
candidate was opened; K0–K13 remain rejected. No code, tests, or experiments
were added or run. Phase 1–2 remain in progress, Phase 3 remains open, and
Phases 4–6 remain incomplete.

## 2026-12-05 — finite-rank prefix-kernel closure constraint

Started from a concrete Phase 2 question: when does a finite-dimensional PSD
feature of a prefix admit an exact affine state update under symbol append?
Lifted each feature with a constant coordinate and proved that the update is
well-defined exactly when every finite linear dependency among reachable
lifted features is preserved by appending each symbol. The proof is direct
linear-map well-definedness on the reachable span; it is not presented as a
new theorem.

The adversarial check identifies the finite-alphabet realization with the
weighted-automaton/linear-representation family and connects it to K5's
Hankel-rank rejection. Sp2Learn's official PMLR PDF was inspected for its
linear representation and Hankel transition construction. The condition
does not imply order sensitivity: the PSD count kernel
`k(p,q)=n(p)^T n(q)` has an exact two-dimensional additive update but
collapses `AB` and `BA`, so a state-only readout cannot emit different
required next symbols for them. The DHO comparison is recorded as a
nullspace-invariance analogy, not equivalence.

Added `KERNEL_FEATURE_CLOSURE_CONSTRAINT.md` and cross-references in the
foundations, design space, prior-art, similarity, originality, phase, and
pitfall records. No candidate was opened, no code or test was added, and no
experiment was run. K0–K13 remain rejected; human review is pending. Phases
1–2 remain in progress, Phase 3 remains open, and Phases 4–6 remain
incomplete. Primary source: [Sp2Learn
(PMLR)](https://proceedings.mlr.press/v57/arrivault16.html).


## 2026-12-05 — Kernel Dynamical Modeling prior-art screen

A targeted follow-up search found Ralaivola and d'Alché-Buc's NIPS 2003
Kernel Dynamical Modeling paper, which had not been listed in the current
KSKBL prior-art register. I inspected the official full paper, including
Eqs. (2)–(8) and the Mackey–Glass and Santa Fe Laser evaluation sections.
KDM embeds observed vectors with a Mercer feature map, estimates affine
feature-space dynamics, projects the finite observed trajectory to an RKHS
subspace, and learns a support vector preimage regressor for prediction.

This is direct family-level prior art for causal prediction with an
operative kernel feature state and no token-addressed retrieval of past
sequence values under the project's operational Keyless definition. The
paper's finite-sample basis and fixed-delay/vector domain do not establish
complete-model equivalence to a general fixed-width neural token-sequence
architecture. The paper's experimental results were not reproduced.

Added `KERNEL_DYNAMICAL_MODEL_PRIOR_ART_SCREEN.md`, P98, and cross-references
in prior-art, similarity, originality, foundations, design-space, README,
white paper, and phase records. No candidate was opened; K0–K13 remain
rejected. No code, test, benchmark, or experiment was added or run. Phase 1
remains in progress, Phase 3 remains open, and Phases 4–6 remain incomplete.
Primary sources: [official NIPS record](https://papers.nips.cc/paper_files/paper/2003/hash/8d09e4b85c783cbc30c9b8ae175f2d33-Abstract.html),
[full paper](https://proceedings.neurips.cc/paper_files/paper/2003/file/8d09e4b85c783cbc30c9b8ae175f2d33-Paper.pdf).


## 2026-12-05 — Kernel Kalman Filter prior-art screen

A focused source search found the official GRETSI record and full paper by
Ralaivola and d'Alché-Buc, “Filtrage de Kalman non linéaire à l'aide de
noyaux” (2003), pp. 1006–1009. The full French paper was inspected. It maps
latent states and observations into a Mercer feature space and applies the
Kalman prediction/covariance equations and observation-innovation correction
to those features. It also gives a finite feature-span realization using
kernel evaluations and Woodbury identities, and estimates model parameters
in a stated special case.

This is direct prior art for the kernel-feature filtering component proposed
by K11 and predates the 2019 Kernel Kalman Rule. It does not define a general
neural token-prediction architecture: its target is latent-state filtering,
smoothing, and parameter identification. The screen therefore records
substantial mechanism-family overlap without asserting full-model
equivalence or an unconditional Keyless classification of every possible
landmark basis. No K14 was opened; K0–K13 remain rejected. No code, tests,
training, benchmarks, or experiments were added or run. Phase 1 remains in
progress, Phase 3 remains open, and Phases 4–6 remain incomplete. Human
review remains pending.

Added `KERNEL_KALMAN_FILTER_2003_SCREEN.md`, corrected K11's prior-art
chronology, added P99, and updated the prior-art register, similarity audit,
foundations, KDM screen, originality register, README, phase record, and AI
use record. Primary sources: [official GRETSI record](https://www.gretsi.fr/archives/colloque/2003),
[complete paper](https://www.gretsi.fr/data/colloque/pdf/2003_001-0405_13730.pdf).


## 2026-12-05 — Kernel Analog Forecasting prior-art screen

Inspected the authors' full arXiv preprint for “Kernel-based prediction of
non-Markovian time series” and checked the journal record and DOI. The paper
poses forecasting as conditional-expectation regression from covariates to
future observables. Its covariates can be finite delay-coordinate windows;
the authors derive Nyström projection and kernel-smoothing estimators and
connect the regression map to delay-embedding theory and projected
Mori–Zwanzig dynamics. The preprint reports examples on Hamiltonian,
Lorenz-63, and Lorenz-96 systems; none were reproduced.

This establishes kernel-based forecasting for partially observed,
non-Markovian time series, but does not specify a learned recurrent
fixed-width prefix state or a general variable-length sequence kernel. The
estimators use sample/eigenfunction representations and compare new
covariates with training-derived structure, so Keyless classification
depends on the storage and addressing contract. This is prior-art boundary
evidence, not full-model equivalence or a candidate. No K14 was opened;
K0–K13 remain rejected. No implementation, tests, benchmarks, training, or
experiments were added or run. Phase 1 remains in progress, Phase 3 remains
open, and Phases 4–6 remain incomplete. Human review remains pending.

Added `KERNEL_ANALOG_FORECAST_PRIOR_ART_SCREEN.md`, P100, and cross-references
in the prior-art register, similarity audit, design space, foundations, white
paper, README, phase status, and AI usage. Primary sources: [journal record
and DOI](https://doi.org/10.1016/j.physd.2020.132829),
[authors' full preprint](https://arxiv.org/abs/2007.04286).


## 2026-12-05 — Streaming Kernel Analog Forecasting screen

Inspected the official SIAM article record, arXiv preprint, and complete
author-hosted manuscript for Giannakis, Henriksen, Tropp, and Ward,
“Learning to Forecast Dynamical Systems from Streaming Data” (2023). The
method uses random Fourier features to approximate a translation-invariant
kernel, accumulates feature and covariate/response covariance statistics,
and applies randomized Nyström/streaming PCA to produce a finite forecast
map. Its equations yield training arithmetic linear in sample count and
forecast cost independent of that count for fixed approximation dimensions.
The forecast horizon requires an `O(qd)` training buffer. The article
reports that its equations support a one-pass streaming algorithm while its
modular prototype uses two passes. Results on Lorenz-63 and Lorenz-96 were
not reproduced.

This is strong prior art for finite-feature kernel forecasting without
inference-time lookup of training samples. Its kernel acts on a current
covariate/state, and it does not define a learned recurrent transition over
arbitrary token prefixes. This narrows broad keyless/streaming-kernel claims
without proving complete-model equivalence. Added
`STREAMING_KERNEL_ANALOG_FORECAST_SCREEN.md` and cross-references in the KAF
screen, prior-art, similarity, design-space, foundations, white paper,
README, phase status, and AI-use records. No candidate was opened; K0–K13
remain rejected. No code, tests, benchmarks, or experiments were added or
run. Phase 1 remains in progress, Phase 3 remains open, Phases 4–6 remain
incomplete, and human review is pending. Primary sources: [SIAM record and
DOI](https://doi.org/10.1137/21M144983X), [arXiv preprint](https://arxiv.org/abs/2109.09703),
[full technical draft](https://tropp.caltech.edu/drafts/GHTW21-Learning-Forecast-draft.pdf).


## 2026-12-05 — SPARE recurrent-state compression screen

Inspected the complete v3 PDF of Wan, Zheng, and Chen's “SPARE:
State-Aware Recurrent Memory Compression for Efficient Hybrid Language
Models” (arXiv:2611.07552v3, 2026-11-30). SPARE estimates fixed low-rank
right subspaces from calibration recurrent states, allocates ranks across
layers and heads, and executes recurrent writes and reads in compact state
coordinates. The manuscript covers both Gated DeltaNet and Mamba-2. The
Mamba-2 branch has no token-addressed key retrieval, while the Gated DeltaNet
branch retains query/key retrieval.

The reported exactness condition is subspace invariance: if the initial
matrix state is representable and every write direction lies in the fixed
subspace, the projected recurrence agrees with the original. This does not
give lossless compression for arbitrary trajectories. SPARE is prior art for
compact recurrent matrix states, including a keyless state-space instance;
it does not define a positive-definite kernel on histories or a kernel-based
learning objective. The authors report 4x state compression and up to 2.00x
peak decoding throughput on OLMo Hybrid 7B and Granite 4.0 H-Small using A100
GPUs; these results were not reproduced. No candidate was opened; K0–K13
remain rejected. No implementation, tests, benchmarks, or experiments were
added or run. Phase 1 remains in progress, Phase 3 remains open, Phases 4–6
remain incomplete, and human review is pending. Added
`SPARE_PRIOR_ART_SCREEN.md`, P102, and cross-references in prior-art,
similarity, design-space, foundations, phase status, AI usage, README, and the
white paper. Source: [arXiv:2611.07552v3 full PDF](https://arxiv.org/pdf/2611.07552v3).

## 2026-12-05 — recurrent state-rank and compression screen

Followed SPARE's state-compression references and inspected the primary
sources for ten works: Nazari and Rusch (ICML 2026), Sun et al.
(arXiv:2602.02195), GHOST (ICML 2026), BASS/SPAR (arXiv:2610.36617v2),
SinkState (arXiv:2611.14246v1), Ezoe and Sato (IEEE Access, 2024),
Schwerdtner et al. (NeurIPS 2025), Gwak et al.'s LAST (NeurIPS 2024),
Sakamoto and Sato's finite-time H2 compression for diagonal SSMs (IEEE
Control Systems Letters 2025), and their deep-SSM error-bound compression
paper (arXiv:2510.14542v3; related JACC 2025 record).
Together these works cover linear-attention state-rank
bounds and query-noise analysis, post-training rank pruning, output-aware
coordinate scoring, balanced write/read subspaces, layer-wise rank
allocation, adaptive low-rank runtime storage, balanced truncation of S4/DSS,
finite-time H2 model reduction, training-time Hankel singular-value
regularization, \(\mathcal{H}_\infty\)-
based layer-adaptive pruning, and layer-weighted finite-horizon output-error
allocation for cascaded LQO systems. The core projected recurrence algebra in
BASS was checked: the scalar-identity transition
commutes with subspace projection, but truncation below full rank is
generally approximate for outputs. Classical balanced-truncation guarantees
are not automatically valid for their data-dependent time-varying system;
the authors use empirical Gramian analogues.

These papers narrow claims around fixed-size state, rank analysis,
compression, subspace evolution, and spectral shaping. Their screened methods
operate on specified recurrent architectures and do not define a learned
positive-definite kernel over causal sequence histories. Mamba-2's lack of
token-address lookup is recorded only as the project's operational
keylessness criterion. No candidate was admitted, and no implementation,
test, benchmark, or experiment was added. K0–K13 remain rejected; Phase 1 is
in progress, Phase 3 is open, Phases 4–6 remain incomplete, and human review
is pending. The Sakamoto–Sato bound is deterministic and finite-horizon, not
a minimax prediction-risk guarantee. Its displayed recurrence unrolling was
checked for coefficient consistency, but the proof was not fully audited.
Added RECURRENT_STATE_COMPRESSION_PRIOR_ART_SCREEN.md, P103–P104, and
cross-references
in prior art, similarity audit, design space, foundations, phase status,
README, and the white paper. Source-reported results were not reproduced.

## 2026-12-05 — K14 predictive-law quotient kernel

### Research question

Can a causal kernel learner preserve only the distinction between histories
that induce different complete future laws, while maintaining a finite,
recursively updateable state?

### Independent derivation

For a finite observation alphabet, define each history's future law through
its finite-cylinder probabilities. The weighted Hilbert direct sum of these
probability vectors is bounded in norm by one and separates the complete
future law because cylinder sets generate the path sigma algebra. The
associated prefix-match kernel is positive definite, and a Gaussian kernel
over the resulting embeddings is positive definite by Schoenberg's theorem.
Conditioning on the next observation shifts each length-n cylinder
probability to a length-(n+1) probability and normalizes by the observed
symbol's probability.

The embedding norm between two predictive laws is exactly their squared MMD
under the cylinder kernel. The outer Gaussian is a standard radial kernel on
this distribution discrepancy, not a new discrepancy construction.

The exact state therefore requires the infinite cylinder family. For a
finite horizon m, uniform laws over even- and odd-parity strings of length
m+1 agree on all proper marginals but produce different post-observation
m-symbol future laws. This disproves exact closure of the truncated state for
unrestricted processes. The proof does not exclude restricted process
classes or approximate finite states.

### Adversarial review and decision

Kernel ε-machines already use predictive equivalence, RKHS future-law
embeddings, and causal evolution over predictive states. HSE-PSRs use
conditional RKHS embeddings of future tests with prediction and observation
updates. K14's exact cylinder feature is a specific construction and is not
claimed to be identical to those papers' empirical kernels or complete
estimators. The overlap is in the core predictive-law state semantics and
conditioning update. The Gaussian transform is standard; K14 defines no
separate learning objective or update rule. The natural finite-horizon state
is not closed, and no approximation theorem or task-specific advantage was
derived. Decision: **Rejected as a KSKBL core before implementation**.

### Provenance and validation

Primary records checked: Brodu and Crutchfield (2022),
[arXiv:2011.14821](https://arxiv.org/abs/2011.14821); Boots, Gordon, and
Gretton (2013), [PMLR proceedings](https://proceedings.mlr.press/r11/boots13a.html);
and Schoenberg (1938), DOI
[10.1090/S0002-9947-1938-1501980-0](https://doi.org/10.1090/S0002-9947-1938-1501980-0).
The MMD decomposition was checked against Gretton et al. (2012),
[official JMLR record](https://jmlr.org/papers/v13/gretton12a.html).
No complete-model equivalence is asserted. The search is targeted, not
global. No code, test, benchmark, training, or experiment was added or run.
The mathematical checks are analytic arguments recorded in
`candidates/K14/DERIVATION.md`, not experimental evidence. Human review is
pending. See P105 for the recorded failure constraint.

### K14 prior-art extension: shared-prefix kernel

A targeted search for the base path-kernel formula found Hamzi and Hutter's
“Category-Native Solomonoff Approximation: From Algorithmic Geometry to
Kernels, Operators, and Induction,” *Entropy* 28(9), 1005 (2026),
[DOI 10.3390/e28091005](https://doi.org/10.3390/e28091005). Equation 16
defines a PSD kernel by summing \(2^{-|u|}\) over prefixes shared by two
strings. This is an exact component-level match to K14's cylinder-prefix
feature sum after removing the empty-prefix constant; K14 uses the convergent
extension to infinite paths. The comparison is limited to this kernel
component, not the paper's complete framework or learning procedure.

This new source strengthens, but does not replace, the earlier scoped
comparison to kernel \u03b5-machines and HSE-PSRs. Combined, the evidence shows
the base kernel formula itself and the predictive-law state/update family are
already occupied. K14 remains rejected before implementation. No code, test,
benchmark, or experiment was added or run. The targeted search is not a
global novelty search, and human review remains pending.

## 2026-12-05 — bounded-memory online kernel classifier screen

### Research question

Does bounded-memory online kernel learning already provide the same core
mechanism as a KSKBL fixed-size, keyless state over causal sequence prefixes?

### Source-level comparison

Inspected Orabona, Keshet, and Caputo's Projectron paper and the official
AAAI 2024 Ahpatron paper. Projectron uses a kernel-expansion classifier over
support examples and projects a new RKHS section onto the current support
span when the residual is below a threshold. Ahpatron maintains a fixed
example budget, removes half of the supports, and projects the removed
classifier contribution onto retained supports. Both papers analyze online
classification mistakes under their stated assumptions.

These mechanisms compress the classifier hypothesis, not a hidden causal
sequence state. Mapping examples to complete prefixes makes the prediction a
kernel comparison against stored support histories and leaves the support
set as history-indexed retrieval. Mapping examples to fixed windows changes
the input representation but still does not define recurrent state
formation. The papers therefore establish adjacent prior art for bounded
online kernel hypothesis learning, not complete-model equivalence to KSKBL.

### Decision and record

No K15 was opened: this screen did not identify an unmet sequence-prediction
problem or a candidate learning rule. Added
`BOUNDED_MEMORY_ONLINE_KERNEL_SCREEN.md`, added P106, and updated prior-art,
design-space, phase, and provenance indexes. K0–K14 remain rejected as core
mechanisms; no candidate was admitted. No code, test, benchmark, training run,
or experiment was produced. Phase 1 remains in progress, Phase 3 remains
open, and Phases 4–6 remain incomplete. Human review remains pending.

Primary sources: [Projectron (ICML 2008)](https://doi.org/10.1145/1390156.1390247),
[expanded JMLR 2009 paper](https://jmlr.org/papers/v10/orabona09a.html), and
[Ahpatron (AAAI 2024)](https://doi.org/10.1609/AAAI.V38I12.29284). The papers'
reported evaluations were not reproduced. The search was targeted, not
exhaustive.

## 2026-12-05 — TKRNN exponential temporal-filter screen

### Research question

Does the Temporal-Kernel Recurrent Neural Network already define the kind of
positive-definite sequence kernel required by KSKBL, and what recurrence
overlap does it establish?

### Equation audit

Inspected Sutskever and Hinton's full author-hosted manuscript. Its hidden and
input histories use lag weights \(\lambda^{k-1}\), with traces that obey
\(r_t=y_{t-1}+\lambda r_{t-1}\). This is a fixed-width recurrent realization
of exponential temporal connections. If the causal weighting profile is
written as \(K(t,s)=\mathbf{1}\{t>s\}\lambda^{t-s-1}\), then it is asymmetric;
therefore it is not itself a real Mercer kernel on time points. The paper
uses “kernel” for its temporal weighting profile and does not define a
positive-definite similarity on complete histories.

### Decision and record

TKRNN is recorded as component-level prior art for fixed-state exponential
temporal aggregation, not as complete-model equivalence to K0 or as a
Mercer-kernel sequence learner. K0's lag-response wording and similarity
record were clarified. Added `TKRNN_PRIOR_ART_SCREEN.md`, P107, and indexes in
the prior-art, design-space, phase, and provenance records. No candidate was
opened. K0–K14 remain rejected; no new algorithm or implementation was
created. The reported TKRNN experiment was not reproduced. Phase 1 remains in
progress, Phase 3 remains open, Phases 4–6 remain incomplete, and human review
remains pending.

Source: [Sutskever and Hinton, “Temporal-Kernel Recurrent Neural Networks”](https://doi.org/10.1016/j.neunet.2009.10.009).

## 2026-12-05 — HiPPO Functional Memory screen

### Research question

Does kernel-smoothed finite-rank history projection into a function space
already provide a distinct, keyless causal sequence-kernel mechanism?

### Primary-source inspection

Inspected Guo and Feng's official arXiv HTML for HiPPO Functional Memory
(arXiv:2611.28465, submitted 2026-11-21). Its shifted-Legendre coordinates
are smoothed by a positive-semidefinite kernel. Values on an observed
support are contracted with those features, transformed through a
regularized feature Gram solve, and read at requested time coordinates.
The authors identify the Gram matrix with \(\mathsf H^\ast\mathsf H\) and
place reads in an at-most-\(M\)-dimensional RKHS subspace. They relate this
write/read construction to interdomain sparse Gaussian processes and
HiPPO projections. Their pointwise bound separates finite-subspace coverage
error from learned-memory mismatch under an RKHS norm assumption; it is not
a next-token risk or streaming guarantee.

The complete encoder applies masked query-key self-attention before the
functional write. The FM component itself uses time coordinates for writing
and reading rather than retrieving an individual past token by content
address, so it is compatible with the operational Keyless criterion in
isolation and is direct mechanism-level prior art for a kernel-dependent
history operator. The complete encoder does not meet that criterion.

The coordinate normalization uses the observed support minimum and range.
Appending a point that changes the range changes the normalized coordinates
of existing observations, so the published feature contraction is not
updated exactly by merely adding the newest feature contribution. The
inspected method does not specify an exact append recurrence for that case.
This is a conditional algebraic observation, not a no-go theorem: another
coordinate system or state representation could change the result.

### OHSVGP recurrence comparison

The initial inference that this paper lacks an append recurrence must be
scoped to HiPPO-FM itself. Chen et al.'s OHSVGP (NeurIPS 2025) already
interprets time-varying HiPPO projections as GP inducing variables. Let
\(q_n^{(t)}=([K_{fu}^{(t)}]_{n,:})^\top\) be the column of cross-covariances
for observation \(x_n\). In dimensionally consistent column-vector
notation, its evolution is
\[
\frac{d}{dt}q_n^{(t)}=A(t)q_n^{(t)}+B(t)k(x_n,t).
\]
The article prints the indexed row \([K_{fu}]_{n,:}\) with left
multiplication in both Eq. 4 and Eq. 5, so its row/column convention is
ambiguous under standard matrix dimensions. This record uses the
dimensionally consistent column-vector interpretation and does not silently
copy the ambiguity.
After discretization this updates interdomain cross-covariances online.
OHSVGP also derives a matrix ODE for \(K_{uu}^{(t)}\), and a practical
random-Fourier-feature route that updates kernel integrals recurrently. The
authors report the direct covariance ODE as empirically less stable than the
RFF method. They attribute this to a Lyapunov operator with eigenvalues
\(\lambda_i+\lambda_j\), which yields a stiff and poorly conditioned ODE.
Their finding was not reproduced in this repository.

This is direct prior art for recurrent kernel-functional projection. By
equation-level inference, OHSVGP's temporal online setting also meets the
repository's broad operational Keyless, Sequence, Kernel-Based, and Learning
predicates. It does not use the term “Keyless,” and its model is a
probabilistic GP rather than the target neural architecture. That model-class
distinction is real but does not erase broad mechanism overlap or support a
first-of-category claim. Generic recurrence of the polynomial kernel
geometry is already occupied; any future candidate needs a specific
operator difference and task-level reason beyond transferring HiPPO updates
into another model class.

### OHSVGP variational state and transport audit

The official arXiv v4 full text and source archive were inspected for the
online objective and Appendix E Algorithm 2. The main text defines the
transported old-coordinate posterior as
\(\widetilde q_{t_2}(u_{t_1})=\int
p_{t_2}(u_{t_1}\mid u_{t_2})q_{t_2}(u_{t_2})du_{t_2}\). Eq. 3 combines the
expected log likelihood on the new batch with KL correction terms for this
transported posterior, the old posterior, and the current inducing prior.
This confirms an explicit online learning rule, not merely a covariance
feature update.

As an independent mathematical check, write the joint prior covariance at
\(t_2\) in blocks \(K_{ij}=\operatorname{Cov}(u_{t_i},u_{t_j})\), with
\(K_{21}=K_{12}^{\top}\) and nonsingular \(K_{22}\). Gaussian conditioning
gives
\[
\widetilde m=K_{12}K_{22}^{-1}m_2,\qquad
\widetilde S=K_{11}-K_{12}K_{22}^{-1}K_{21}
+K_{12}K_{22}^{-1}S_2K_{22}^{-1}K_{21}.
\]
However, the inspected Appendix E source prints the mean without
\(K_{22}^{-1}\), and its posterior-uncertainty covariance term omits the
corresponding inverse factors. The source archive confirms the printed
expressions; this appears inconsistent with the distribution definition and
standard Gaussian conditioning. It may be a typesetting error. The released
implementation was not inspected, and no claim is made that the full method
or code is invalid. The prior-art record therefore recognizes OHSVGP's
stated online GP learner while marking the literal Appendix E transport as
unverified.

For one GP output, the retained variational mean is \(M\)-dimensional and
the full variational and inducing covariance matrices are \(M\times M\), so
dense retained state is \(O(M^2)\), independent of total history length
when \(M\) is fixed. A batch of \(B\) observations additionally needs
\(B\times M\) cross-covariance working storage. This is a shape-based
accounting, not a reproduced resource measurement.

### Decision and record

No KSKBL candidate was opened: this screen identifies occupied
kernelized-function-memory components and broad OHSVGP category prior art,
but no specific unmet task with an independently derived mechanism distinct
from them. Added `HIPPO_FUNCTIONAL_MEMORY_PRIOR_ART_SCREEN.md`, P108, and
cross-references to the prior-art, similarity-audit, design-space,
phase-status, originality, AI-use, provenance, and whitepaper records. The
equation audit also added P109–P112 for recurrent-kernel overlap,
tensor-orientation checks, model-class dismissal, and Gaussian-transport
verification. K0–K14 remain rejected; Phase 3
remains open and Phases 4–6 remain incomplete. No code, test, benchmark,
training run, or experiment was created. The paper's reported results were
not reproduced. Human review remains pending; the search is targeted, not
exhaustive.

Primary sources: [Guo and Feng, HiPPO Functional Memory](https://arxiv.org/abs/2611.28465);
[Chen et al., OHSVGP arXiv full text](https://arxiv.org/abs/2502.08736) and
[NeurIPS 2025 proceedings record](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c402501846f9fe03e2cac015b3f0e6b1-Abstract-Conference.html).

## 2026-12-05 — K14 finite-horizon state-dimension audit

Revisited K14's finite-horizon storage claim to distinguish a raw feature
array size from the minimum dimension of a universal exact representation.
For an alphabet with q symbols and horizon m, all possible length-m future
laws form \(\Delta_{q^m-1}\). If an encoder into \(\mathbb{R}^H\) is
continuous and exact (or induces a characteristic kernel on that entire
simplex), then it is injective. Identify the simplex interior with the open
set \(V=\{x\in\mathbb{R}^{q^m-1}:x_i>0,\sum_i x_i<1\}\). If
\(H<q^m-1\), padding the encoder into \(\mathbb{R}^{q^m-1}\) gives a
continuous injection whose image must be open by invariance of domain, yet
lies in a proper subspace with empty interior. Therefore
\(H\geq q^m-1\).

The conclusion is scoped to representing every law at a fixed horizon. A
single process may reach a smaller family; the result does not cover
approximation, finite-precision bits, or recursive closure. K14's raw
coordinate count \(\sum_{n=1}^m q^n\) is not minimal because the shorter
prefix distributions are marginals of the length-m law. The induced finite
feature has affine dimension \(q^m-1\). The proof is a standard application
of Brouwer's invariance-of-domain theorem, and is methodologically close to
the existing fixed-state result and Alvarez (2026, Lemma 11); it is not new
mathematics or an algorithmic contribution. This strengthens K14's resource
boundary but does not change its Rejected disposition.

The same audit derived a uniform truncation bound for K14's scalar kernel.
For each n, prefix-probability vectors are probability vectors, so their
squared Euclidean difference is at most 2. The omitted direct-sum tail is
therefore at most \(2\sum_{n>m}2^{-n}=2^{1-m}\). Since
\(|(e^{-\gamma x})'|\leq\gamma\) for x >= 0,
\(0\leq K_{\gamma,m}-K_\gamma\leq\gamma2^{1-m}\). This is a kernel-value
approximation guarantee only; it is not a prediction-risk or recursive
state-update guarantee. The raw feature coordinate count still grows as
\(\sum_{n=1}^m q^n\), and the parity closure counterexample remains.

Updated `candidates/K14/DERIVATION.md`, `SIMILARITY_AUDIT.md`,
`FOUNDATIONS.md`, `ORIGINALITY.md`, `PHASE_STATUS.md`, `PITFALLS.md`
(P113–P114), `PROVENANCE.md`, and `AI_USAGE.md`. No code, test, benchmark,
training run, or experiment was added or executed. The dimension derivation
uses the primary theorem source already inspected in
`FIXED_STATE_CHARACTERISTICNESS.md` and the primary Alvarez text already
audited there; targeted web search also confirmed the existing HSE-PSR and
RPSP prior-art records on the official PMLR pages. Human review remains
pending.

## 2026-12-05 — KRA exact-read and associative-scan audit

Rechecked the primary arXiv HTML for *Kernel Ridge Attention* (arXiv:2611.23896v1)
and its equation-level implications for the KSKBL design boundary. The paper
uses learned finite Fourier features \(a_t=\phi(k_t)\) and
\(b_t=\phi(q_t)\), a positive content-dependent OU step \(\rho_t\), and a
recursive ridge state \((\Theta_t,P_t)\). For fixed realized features and
clocks, its prefix kernel is
\(C_{ij}=a_i^\top a_j e^{-|u_i-u_j|}\), with query cross-covariance
\(d_{t,i}=b_t^\top a_i e^{-(u_t-u_i)}\), and its paper states the exact
dual identity \(o_t^\top=d_t^\top(C+\lambda I)^{-1}V_{1:t}\). The product
Gram is positive semidefinite by the Schur product theorem, since both the
finite feature Gram and OU time Gram are positive semidefinite.

Independently checked this identity by modeling each value channel as noisy
linear observations \(v_i=a_i^\top g(u_i)+\epsilon_i\) of a stationary OU
state with covariance \(\lambda^{-1}e^{-|u_i-u_j|}I_D\). Gaussian
conditioning gives observation covariance \(I_t+\lambda^{-1}C\) and
query cross-covariance \(\lambda^{-1}d_t\); factoring out \(\lambda^{-1}\)
reduces the posterior mean to the displayed dual KRR equation. This verifies
the stated relation from its probabilistic assumptions. It is not a code
reproduction or an independent experimental result; see the step-by-step
derivation in `KERNEL_RIDGE_ATTENTION_PRIOR_ART_SCREEN.md`.

The primal state is fixed-size and has no explicit token-key table. The exact
dual read is still query-to-key regression over historical values, so it
fails the repository's full function-level Keyless criterion while passing
only the narrower explicit-storage test. This is a classification of the
represented function; it does not imply that inference materializes the
prefix Gram. The result records direct prior art for recurrent kernel ridge
memory, covariance-guided writes, content-dependent forgetting, and
recurrent/dual equivalence. It is not complete-model equivalence to an
unspecified KSKBL learner.

For block training, KRA's covariance recurrence is represented by Riccati
maps and its coefficient recurrence by affine maps. KRA explicitly cites
Särkkä and García-Fernández's associative Bayesian filtering formulation.
The primary 2019 preprint and the 2021 *IEEE Transactions on Automatic
Control* record confirm established associative filter/smoother operators
and prefix scans. Thus generic associativity and scanning are not an open
sequence-mechanism claim; KRA-specific block statistics and adjoints remain
scoped to that paper.

The KRA paper reports a single training seed, 100,007,936 prediction tokens,
and eight RTX 5090 GPUs. Its perplexity, recall, state-size, and throughput
figures were source-checked but not reproduced and are not KSKBL evidence.
No code, tests, benchmarks, training runs, or experiments were added or
executed. No K15 was opened; K0–K14 remain rejected. Updated the prior-art,
foundations, design-space, originality, similarity, phase-status, provenance,
AI-use, and pitfalls records. Human review remains pending.

Sources: [Chen, Wang, and Xu, *Kernel Ridge Attention*](https://arxiv.org/html/2611.23896);
[Särkkä and García-Fernández, *Temporal Parallelization of Bayesian
Smoothers*](https://doi.org/10.1109/TAC.2020.2976316).

## 2026-12-05 — Finite-bit copy baseline and KRA assumption correction

Defined a uniform binary word copy protocol with a public position clock,
teacher-forced previous copy bits, and a finite retained-state budget. Under
the explicitly stated no-leakage and random-tape assumptions, conditional
cross-entropy and entropy counting yield total copy loss at least
\(d\ln 2-\ln M\). For \(M=2^b\), storing the first \(b\) bits attains
\((d-b)\ln 2\), using deterministic predictions for those bits. This is an
elementary information-theoretic baseline for the stated protocol, not an
original theorem or a candidate kernel. The feedback bits are already part of
the autoregressive joint distribution; the state bound is not charged again
at every token. See `FINITE_BIT_COPY_RISK.md` for the proof, resource model,
and source-access limits. No experiment was run.

An independent review of the KRA screen found omitted assumptions in its
Gaussian proof: the observation noise must be independent standard Gaussian,
independent of the OU process, and the dual identity uses
\(\Theta_0=0\), \(P_0=\lambda^{-1}I\). The derivation now explicitly uses
a fixed-design auxiliary model and does not assert that the actual neural
network data conditional distribution is Gaussian. The screen also separates
the regression state from the convolution history and warns against treating
every dual kernel expansion as key retrieval. Added P117. This corrects the
audit's presentation without promoting a candidate or claiming a new result.
No implementation, benchmark, training run, or test was added or executed.
K0–K14 remain rejected and human review remains pending.

The targeted prior-art follow-up also located Li and Príncipe's 2016
KAARMA paper. Its authors' abstract describes recurrent kernel adaptive
filtering and recurrent stochastic gradient learning; their later Functional
Bayesian Filter paper discusses recurrent RKHS state and the growth of online
kernel dictionaries. The original KAARMA journal full text was not reviewed
in this pass, so it is a mechanism-family warning, not an equation-level
equivalence or a fixed-total-memory claim. The bibliographic record and
access limitation are in `PRIOR_ART.md`.

## 2026-12-05 — K15 circular-moment screen and general copy optimum

Defined a hidden-phase, binary-observation prediction task and derived its
Bayesian Fourier-moment transition. A finite positive-definite circular kernel
weights those moments, but its positive weights can be removed by invertible
coordinate scaling. For every retained order \(K\geq2\), two admissible
priors agree on all retained moments and produce different \(K\)-th moments
after the same observation. This counterexample uses arbitrary priors and
does not establish reachability from a single fixed initial law.

The primary Pfaff–Kurz–Hanebeck (2015) paper covers recursive circular
Fourier filtering and square-root-density coefficients that preserve
nonnegativity. Its full model is not claimed identical to K15. K15 supplies no
load-bearing kernel operator, closed finite state, or comparison advantage
and is rejected before core implementation. See `candidates/K15/DERIVATION.md`
and P118. No K15 model code, learning test, training, or benchmark was
produced; a standalone arithmetic witness is documented in the follow-up
below.

For the separate uniform-word copy protocol, a balanced-partition entropy
argument gives the exact optimum for all integer state counts; a modulo-state
encoder and conditional suffix-count decoder attain it. This is a scoped
application of established finite quantization and log-loss theory, not a
KSKBL algorithm or novelty claim. Its count arithmetic and clock are not
included in persistent-state bits. The standalone diagnostic
`research/diagnostics/finite_bit_copy_witness.py` enumerated 87,380 cases
for word lengths 1–8; exact rational checks passed and maximum average
log-loss discrepancy was 4.44e-16. Pyink check passed, Pylint scored 10/10,
and Mypy found no issues. This finite diagnostic does not prove the general
formula or verify a trained model. See `FINITE_BIT_COPY_RISK.md` for the
derivation and access-scoped sources. Phases 4–6 remain incomplete; human
review remains pending.

The existing repository suite was also run with
`.venv\Scripts\python.exe -m pytest -q`: 68 tests passed in 4.96 seconds.
It exercises the existing diagnostic code and does not test K15 or an
accepted KSKBL core. The standalone copy witness is not part of that suite.

### K15 counterexample verification follow-up

Added `research/diagnostics/circular_moment_witness.py`, an isolated NumPy
periodic-quadrature check of the analytic K15 prior pair. Orders 2–8 have
equal moments through the retained order before the observation and a
post-update order-K difference of \(\varepsilon a\); at K=2 the next-bit
probability difference is \(\varepsilon^2a/2\). The script reported a
maximum absolute error of 1.24e-16. This checks the displayed counterexample,
not reachability from one fixed initial distribution, finite-precision
filter quality, or model learning. A refactored run of both standalone
diagnostics produced the same copy result: 87,380 cases and maximum loss
error 4.44e-16. Pyink left both scripts unchanged and Pylint scored both
10.00/10, and Mypy reported no issues. The full suite reported 68 passed in
2.43 seconds, but does not exercise either diagnostic or an accepted KSKBL
core. K15 remains rejected;
Phases 4–6 remain incomplete and human review remains pending.

### K15 finite-feature coordinate-conjugacy proof

For the finite Fourier feature map, wrote the kernel mean as a diagonal map
\(\mu_K=T r_K\) of the raw real moment vector, with
\(T=\operatorname{diag}(1,\sqrt{2w_1},\sqrt{2w_1},\ldots)\). Since the
weights are strictly positive, any specified raw-moment update and decoder
transform by \(F_K=TFT^{-1}\) and \(g_K=gT^{-1}\), preserving their
input-output behavior. This does not create a missing finite update; the
unrestricted-prior counterexample still applies. It also does not equate the
weighted RKHS distance with the unweighted one or rule out future
metric-dependent learning objectives. K15 remains rejected. This was an
analytic derivation only; no additional test or implementation was needed.

### K15 restricted reachable-family control

To resolve the scope caveat without overstating the arbitrary-prior witness,
fixed \(\omega=0\) and one uniform prior over the initial phase. The posterior
is an exponential tilt determined by the positive/negative observation counts;
the next-symbol probability is a ratio of the corresponding normalizers.
This gives an exact reachable count filter for that restricted process. The
count coordinates have fixed number but require growing \(O(\log t)\) bits,
and the rule is ordinary Bayesian sufficient-statistic filtering without a
kernel-dependent learning objective. This is a control case, not a KSKBL
candidate. The existing NumPy witness was extended to enumerate the 511
binary histories of lengths 0–8 and compare count likelihoods and predictive
probabilities by periodic quadrature; its maximum discrepancy was
3.55e-15. This checks finite arithmetic only and is not a learning experiment.
The post-extension repository suite reported 68 passed in 3.38 seconds; it
does not exercise the standalone witnesses or an accepted core. Pyink left
both scripts unchanged, Pylint rated both 10/10, and Mypy reported no issues.

## Phase 2 — finite-feature Bayesian closure constraint, 2026-12-05

Starting from exact Bayesian multiplication by a fixed likelihood, derived
that any exact update of a finite vector of linear expectations for all
prior measures requires a finite-dimensional feature span invariant under
multiplication by the likelihood. This holds for a linear update of
unnormalized moments and, by differentiating posterior moments along
same-state probability perturbations, for any deterministic update of
normalized moments. On a compact metrizable domain, an infinite-image
continuous likelihood has linearly independent nonnegative integer powers;
connectedness is sufficient but unnecessary. This excludes that feature-state
class, not general nonlinear encoders. The K15 uniform-prior count control
remains a scope check.

A line-by-line proof review found that connectedness was stronger than
needed. On a compact metrizable domain, the exact condition used by the
polynomial argument is that the continuous likelihood have infinite image;
connectedness with a nonconstant likelihood is only a sufficient way to get
that condition. A full-support probability exists on every nonempty compact
metrizable space, so the normalized-moment proof has no additional existence
assumption. This narrows the premise without changing the conclusion class or
creating a novelty claim. No executable artifact was changed.

Added a finite-image boundary control. If a continuous likelihood takes only
\(m\) positive values, its clopen level sets yield an exact \(m\)-coordinate
normalized Bayes update on partition masses. This confirms why the theorem
requires infinite image; the control is elementary Bayesian bookkeeping, not
a KSKBL candidate or learning mechanism.

The adversarial literature review included Sawitzki (1981), whose publisher
abstract characterizes finite-dimensional discrete-time filter systems by
exponential families under regularity conditions; Ferrante and Runggaldier
(1990), whose abstract gives related necessary conditions; Hazewinkel,
Marcus, and Sussmann (1983); Brigo's selected exact exponential-family
filters; and Runggaldier and Spizzichino (2001), who construct filter-
conjugate families under selected model assumptions. The Sawitzki and
Ferrante full texts were unavailable; the 2001 article was inspected through
a non-publisher mirror. These works establish close historical context, not
equation-level identity with this scoped proposition. The argument is an
elementary operator-invariance application, not a novelty claim. No
candidate, source code, test, or experiment was added. Phases 4–6 remain
incomplete and human review remains pending.

### Barndorff-Nielsen–Pedersen finite-sufficiency comparison

Read the theorem scope in Barndorff-Nielsen and Pedersen (1968),
“Sufficient Data Reduction and Exponential Families,” *Mathematica
Scandinavica* 22, 197–202, DOI 10.7146/math.scand.a-10883. The article
proves Fisher–Darmois–Koopman–Pitman-type results for continuous
low-dimensional sufficient statistics of fixed-size IID samples under
specified density regularity. This is related to finite-dimensional
information reduction but is not the same object or quantifier as an exact
likelihood update of finite prior moments for every prior. The official
publisher PDF is scanned and not text-extractable in the current path; the
theorem scope was inspected in an OCR-indexed reproduction, and bibliographic
metadata was cross-checked against the journal record. This is recorded as
adjacent prior art with an explicit access limitation, not as equivalence or
novelty evidence. No code, candidate, test, or experiment was added.
An explicit Bernoulli latent-parameter example further distinguishes the
objects: the sample count is sufficient for the exponential-family likelihood,
while an arbitrary prior's moments update by `m_j_next = m_(j+1) / m_1` and
are not a fixed finite closed vector. A conjugate Beta restriction changes
the prior family and does not change the all-priors quantifier. This example
is a scope check, not a candidate or novelty claim.

### Finite observation-likelihood family closure — 2026-12-05

Extended the static-latent moment-closure analysis from one likelihood to a
finite observation alphabet. For each observation, exact normalized updates
of a nontrivial finite linear-moment state over all priors require invariance
under that likelihood's multiplication operator. If any likelihood has
infinite image, its powers rule out finite-dimensional closure. If the joint
likelihood-profile image is finite, polynomial interpolation shows that the
smallest common invariant function space is spanned by profile-cell
indicators; its normalized masses update by the corresponding likelihood
values. These masses preserve only targets constant on each cell. The
constant-only normalized state is vacuously closed and uninformative, so it
is explicitly excluded from the obstruction. This is a direct elementary
corollary of the existing proof, not a new theorem claim or KSKBL candidate.
Ferrante and Runggaldier (1990) remain close prior art; only the publisher
abstract was available for equation-level comparison. No code, tests, or
experiments were added.

### Orthogonal-polynomial and moment-filter direction screen — 2026-12-05

A prospective finite polynomial/orthogonal-moment causal state was screened
before candidate registration. Zhao and Sarmavuori (2023) already provide
recursive filtering over finite moment vectors with moment-derived quadrature
and likelihood reweighting. Rosić et al. (2012) provide a sampling-free
PCE-based linear Bayesian update, and Bordenkircher and Niu (2026) directly
recurse PCE coefficients by Galerkin prediction and projected innovation
updates. Nagel and Sudret (2016) expand likelihoods in orthogonal polynomial
bases for Bayesian statistics. This establishes component-level prior art,
not full-model equivalence to KSKBL. For a finite-degree polynomial kernel,
posterior feature expectations require products of stored features with the
likelihood; closure fails unless a justified invariant feature span or
restricted model family applies. No K16 was registered. Full-text access
limits and the next-step admission criterion are recorded in
`MOMENT_FILTER_PRIOR_ART_SCREEN.md`. No implementation or experiment was
added; Phases 4–6 remain incomplete.

### Canonical recurrent realization and pullback kernel — 2026-12-05

A targeted primary-text review found established continuation-equivalence
states for causal input-forgetting filters and reachable-state quotient
reduction for supplied recurrent systems. The same paper constructs a
positive-semidefinite history kernel from a pre-existing recurrent state map;
its RKHS is the reachable-state span and the representer theorem supports
readout fitting. This closes the generic “minimal predictive state plus
state-induced kernel” avenue at the component level. It does not provide a
finite state or cheap streaming guarantee in general and is not full-model
equivalence to KSKBL. No candidate was opened. Full comparison and access
scope are recorded in `CANONICAL_RECURRENT_REALIZATION_SCREEN.md`.

### Stable kernel sequence prediction and contraction — 2026-12-05

Reviewed Scandella, Bin, and Parisini's primary arXiv text for a finite-lag
kernel predictor, shift-register simulation, viable kernel hyperparameters,
and an RKHS norm constraint used to establish system stability properties.
Verified its 2026 IEEE TAC DOI through institutional publication metadata.
Also reviewed van Waarde and Sepulchre's primary full text for causal
operator-valued RKHS learning with nonexpansiveness and incremental
dissipativity constraints. These works overlap the generic combination of
kernel-based sequence prediction and stability regularization, but neither
is established as equivalent to a complete KSKBL core. Derived the scoped
bound \(L R q^k\) for a bounded state, uniform same-input contraction, and
Lipschitz readout; this excludes an unattenuated arbitrary-delay recall
margin under those joint assumptions only. The estimate is elementary and
not claimed as a new theorem. No K16, code, tests, datasets, or experiments
were added. Phases 4–6 remain incomplete. Details are in
STABLE_KERNEL_SEQUENCE_SCREEN.md.

### Kernel learning on fading-memory histories — 2026-12-05

A targeted follow-up found direct prior art for kernel-based learning over
causal sequence histories: Huo, Chaffey, and Sepulchre define a fading-
memory-weighted Hilbert space of past inputs, learn the causal memory
functional in an RKHS, use kernel sections over training histories, and
derive incremental small-gain conditions through regularization. This
matches the broad kernel-history readout mechanism family, though not a
fixed-size support-independent recurrent update. The screen also reviewed
Bainier et al.'s state-space fading-memory theorem and Boyd–Chua's finite-
window nonlinear moving-average approximation. No candidate was opened.
These results narrow the next search to a specifically derived streaming
state update and its bounded compute/approximation tradeoff; no novelty is
established for that remaining question. See
STABLE_KERNEL_SEQUENCE_SCREEN.md.

### Input-conditioned recursive temporal kernel — 2026-12-05

Inspected Wang's arXiv:2610.34430v1 primary text. Under its fixed-writer and
independent-Haar-reservoir assumptions, the paper derives a paired-history
positive-definite kernel recurrence with scalar update
\(\kappa_t=b_t+a_t\kappa_{t-1}\), \(O(L)\) operations per sequence pair, and
a fixed-length RMS finite-reservoir error of \(O(D^{-1})\) with constants
that may depend on length. This blocks novelty claims based only on
input-conditioned scalar sequence-kernel recurrence, retention/injection
terms, or recursively evaluated temporal kernels. Its quantum model and
kernel-ridge readout do not establish complete-model equivalence to an
unspecified KSKBL recurrent neural layer. No candidate or code was added;
the paper's experiment was not reproduced. See
STABLE_KERNEL_SEQUENCE_SCREEN.md.

### Kernel gamma filters and recursive RKHS filtering — 2026-12-05

Inspected the primary full text of Camps-Valls et al. (2009). Its gamma
filter has a fixed `P`-tap causal IIR state, and its kernel-SVM readout uses
support vectors over filtered histories. The paper develops summation,
tensor-product, and cross-information composite kernels across scales. Then
reviewed the author-posted full text of Tuia et al. (2011), which defines the
gamma-filter directly in an RKHS and gives recursive per-tap Gram kernels.
Reviewed the primary EURASIP full text and arXiv record of Van Vaerenbergh
et al. (2017): it corrects a missing summation in Tuia et al.'s 2014 journal
recurrence and adaptively combines the per-tap kernels in batch and online
learning. Independently unrolled the state recurrence and partitioned its
Gram double sum to verify the corrected equation, assuming zero prehistory.
Compared the 2011 Eq. (9) common-upper-limit form with the 2017 separate
limits. For the symmetric Gram function, ordering indices as `m >= n` and
using zero prehistory makes the second term vanish for `j >= n`; its
effective limit is therefore `n - 1`, matching the explicit 2017 bound.
Resolved the 2017 paper's reference [13] against its bibliography; it points
to the 2014 journal paper, correcting an earlier internal misattribution to
the 2011 conference precursor.
Also checked positive definiteness of each per-tap Gram matrix from its RKHS
feature-map norm; unconstrained stacking weights do not guarantee a single
positive-definite composite kernel.
This is equation-level prior art for those mechanisms, not proof of
complete-model equivalence to an unspecified KSKBL neural architecture. The
2014 journal follow-up remains abstract-level only; its claim of dot-product
recursion without a training dataset is a possible fixed-memory overlap, but
the available abstract leaves its learned state and readout unspecified. A
targeted follow-up checked the UPM and REDI records; REDI marks access as
restricted, and IEEE Xplore returned a JavaScript verification page. No full
text was retrieved. The 2017 proceedings
page number conflicts across records, so the research record omits it. The
reported experiments were not reproduced. No K16, code, test, dataset, or
experiment was created. See `KERNEL_GAMMA_FILTER_SCREEN.md`.

### Finite-rank prefix-state realization boundary — 2026-12-05

Derived the exact finite-alphabet implication for an affine row feature state
with symbol-specific append maps and a linear scalar readout. Adding a
constant coordinate converts the update to a weighted-automaton realization;
the resulting Hankel matrix factors through at most \(H+1\) coordinates.
Reviewed the Carlyle–Paz (1971) publisher record and abstract, Fliess (1974)
archived bibliographic record, and Lacroce et al. (2024) full-text statement
of the finite-rank/minimal-state theorem. This closes the generic finite-rank
linear prefix-state direction as an originality claim. It does not establish
kernel use, a learning rule, or equivalence for nonlinear or continuous-input
models. No candidate, implementation, test, or experiment was added.
Phase 3 remains open; Phases 4–6 remain gated. See
FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md.

### Arbitrary-token Hankel realization and LPV comparison — 2026-12-05

Tested whether the finite-alphabet restriction leaves an originality gap for
continuous-valued tokens. A direct residual-space proof shows that if
\(H_f(p,s)=f(ps)\) has finite algebraic rank over histories on any token
set, then prefix residuals form a finite-dimensional space invariant under
each token-prepending operator. Choosing a basis yields one linear transition
matrix per token and a fixed final linear functional; conversely, any such
representation bounds the Hankel rank. Homogenizing a width-\(H\) affine
append state gives rank at most \(H+1\). This is an elementary realization
argument, not a new theorem or candidate; it imposes no continuity or
efficient-parameterization guarantee on the token-indexed matrices.

Inspected Petreczky, Tóth, and Mercère (2017) for the LPV state-space model
with affine static scheduling dependence, its impulse-response assumptions,
Hankel-rank realization criterion, and minimality result. This is direct
prior art for affine dependence on continuous scheduling inputs, under its
control-system semantics. It does not define a Mercer kernel or establish
equivalence to a complete neural sequence learner. No candidate or code was
added; no tests were added or run for the proof. Phase 3 remains open and
Phases 4–6 remain gated. See
FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md.

### Kernelized LPV/bilinear subspace identification — 2026-12-05

Inspected Verdult and Verhaegen's 2005 Automatica article via the publisher
abstract and a hosted full-text copy. Equations 1–8 and the conclusion show
an affine-scheduled LPV/bilinear state-space model, kernel Gram computation
over sample-indexed expanded regressors, regularized least-squares recovery
of a state sequence, and subsequent estimation of state-space matrices.
The deployed inference equations are the identified LPV recurrence; the
screened kernel matrix is used during identification. This is adjacent prior
art for kernel-assisted identification and affine input-conditioned
recurrence, not a complete-model match to an inference-time kernel sequence
learner. Publisher access to the full text was restricted, and the article's
experiments were not reproduced. No numbered candidate was opened, and no
code or tests were added. Phase 3 remains open; Phases 4–6 remain gated. See
KERNEL_LPV_SUBSPACE_PRIOR_ART_SCREEN.md.

## Prefix-scan terminology audit — 2026-12-05

Re-opened Yau et al.'s primary ICLR 2026 full text at Definition 2.1. Their
term “state kernel” denotes the state-transition map from the prior state and
current token; it is not a symmetric positive-definite function with a
Mercer Gram condition. Confirmed that the paper's PSM abstraction does not
require an RKHS kernel, consistent with the KSKBL scope boundary. Added this
terminology distinction to the PSM screen, prior-art register, design space,
and P137. No candidate, code, test, experiment, or originality claim was
added. See `PREFIX_SCAN_SCREEN.md`.

## 2026-12-05 — RKHS-parameterized latent state-transition screen

Inspected the author-accepted full text of Tobar, Djurić, and Mandic (2015),
“Unsupervised State-Space Modelling Using Reproducing Kernels,” including the
offline kernel transition, posterior over mixing weights, online recursion,
and support-dictionary update. The paper directly establishes prior art for
causal latent transitions represented by Gaussian-kernel sections and
adapted online with particle filtering and pseudo-marginal MCMC. Its online
dictionary can grow when a new state estimate is added, so sparsification
does not establish a fixed-size state. Its inference and objective differ
from a general trainable neural sequence layer; no complete-model
equivalence to KSKBL is asserted. Added an equation-level screen,
prior-art/design/originality cross-references, and P138. No new candidate,
implementation, test, benchmark, or experiment was added; reported results
were not reproduced. Phase 1 remains non-exhaustive, Phase 3 remains open,
and Phases 4–6 remain incomplete. See
`KERNEL_TRANSITION_STATE_SPACE_PRIOR_ART_SCREEN.md`.

## Phase 2 — K2 worst-case log-loss conversion, 2026-12-05

For a finite fixed-horizon block law, derived the identity between expected
log-loss excess over the entropy baseline and KL divergence. If two histories
share one decoder state and each has excess at most epsilon nats, Pinsker's
inequality bounds each law's TV distance to the shared decoder by
`sqrt(epsilon / 2)`; the triangle inequality bounds their mutual distance by
`sqrt(2 epsilon)`. A packing above that radius therefore requires distinct
states and gives the corresponding finite-bit lower bound. This is a direct
standard-inequality corollary, not a new theorem or algorithm. It assumes a
per-history worst-case guarantee, a shared decoder, a finite block alphabet,
and a fixed horizon; it does not imply average-risk or recursive-generation
bounds. Updated K2's resource note, the prior-art record, originality and
similarity audits, provenance, Phase 2 status, and P139. No candidate, core
code, test, benchmark, or experiment was added. K2 remains rejected, Phase 3
remains open, and Phases 4–6 remain incomplete. See
`candidates/K2/RESOURCE_BOUND.md`.

## Phase 1 — LRKOL-MCC full-text equation screen, 2026-12-05

Located the full IEEE Access article by Wang et al. (2018) in the Hong Kong
Polytechnic University institutional repository. Inspected the Gaussian
sample Gram definition, the multiple-feedback model (Eqs. 20–22), and the
single-feedback LRKOL-MCC prediction and update (Eqs. 36–44), Algorithm 2,
and Table 1. The update evaluates a sample-indexed kernel expansion, feeds
back delayed outputs, and appends coordinates to the feedforward and feedback
coefficient vectors as samples arrive. The paper reports `O(i)` work for
LRKOL-MCC update terms at sample `i`; its support/state size is not constant
in time. This is an MCC extension and supports a family-level prior-art
finding, not full-model equivalence to an unspecified KSKBL layer or a
replacement for the unavailable 2014 LRKOL full text. The proof of
convergence and experiments were not independently reproduced. Updated
`PRIOR_ART.md`, `DESIGN_SPACE.md`, `SIMILARITY_AUDIT.md`, `ORIGINALITY.md`,
`PHASE_STATUS.md`, and P34. No candidate, implementation, test, benchmark, or
experiment was added. Phase 3 remains open and Phases 4–6 remain incomplete.

## Phase 2 — K2 diagnostic consistency rerun, 2026-12-05

Inspected `finite_state_capacity_witness.py` and
`tests/test_k2_state_capacity.py` against the point-mass minimax derivation.
The implementation uses exact rational arithmetic for
`(ceil(J / M) - 1) / ceil(J / M)` and returns zero when every law can receive
its own state. The exhaustive test enumerates assignments only through six
laws and independently checks the smallest possible largest cluster; it does
not optimize arbitrary decoder distributions or prove the TV radius formula.
The targeted command below passed all 15 tests in 0.04 seconds on Python
3.14.7:

```shell
.venv\Scripts\python.exe -m pytest -q tests/test_k2_state_capacity.py
```

The code matches the scoped diagnostic, not the general packing,
recursive-closure, finite-bit, or log-loss statements. No code or test was
changed. This does not close Phase 5 for KSKBL; K2 remains rejected and Phases
3–6 remain gated on an admitted candidate.

## Phase 1 follow-up — kernel recurrent systems and KRTRL, 2026-12-05

Inspected Appendix E of Pingping Zhu's 2013 University of Florida dissertation,
*Kalman Filtering in Reproducing Kernel Hilbert Spaces*, including Eqs.
E-1–E-23, Algorithm E-1, and the complexity statement. The KRS transition uses a
product RKHS over the current hidden state and input. Its representer form W_H =
Ψ_i C_i implies that each transition evaluates the current state-input pair
against all prior support pairs through the product kernel k_s(s_j, s_i)
k_u(u_j, u_i). KRTRL propagates sensitivities and grows support-indexed
coefficient dimensions. The numeric hidden vector has fixed width, but total
support and sensitivity storage do not; the reported per-step work is linear in
the sample index. Thus this is direct mechanism-family prior art for
kernel-dependent recurrent transitions and online recurrent learning, while not
establishing complete-model equivalence to a KSKBL core. The support lookup is
not a clear pass under the project's strict Keyless criterion; no Transformer
QKV equivalence is claimed. Updated prior-art, similarity, foundations,
design-space, originality, provenance, phase, AI-use, and pitfall records. No
candidate, implementation, test, benchmark, or experiment was added. The
source's reported experiments and stability claims were not reproduced. Phase 3
remains open and Phases 4–6 remain incomplete. See
research/KERNEL_RTRL_PRIOR_ART_SCREEN.md and P140.

## Phase 1 follow-up — KeRNL temporal eligibility learning, 2026-12-05

Inspected the primary KeRNL manuscript by Roth, Kanitscheider, and Fiete (ICLR
2019) and the independent equation-level treatment by Marschall, Cho, and Savin
(JMLR 2020). KeRNL approximates the RTRL influence tensor with a learned
sensitivity factor and an eligibility trace filtered by an exponential function
of lag. The filter is a training-time weighting and is not defined as a
symmetric positive-definite kernel over sequence histories; the forward RNN is
unchanged. The JMLR analysis reports O(n²) memory and computation for hidden
width n. This is adjacent prior art for online recurrent-gradient approximation,
not a KSKBL kernel-based inference operator. The primary paper reports poor Penn
Treebank next-word performance; results were not reproduced. Updated prior-art,
foundations, design-space, similarity, originality, phase, provenance, AI-use,
and pitfall records. No candidate, implementation, test, benchmark, or
experiment was added. Phase 3 remains open; Phases 4–6 remain incomplete. See
KERNL_PRIOR_ART_SCREEN.md and P141.

## Phase 1 follow-up — Lattice orthogonal state recurrence, 2026-12-05

Inspected the arXiv v2 full text of Karami, Pascanu, and Mirrokni's Lattice.
The method differentiates a normalized-column reconstruction loss and updates
each state slot along the projected error direction
\(P_i e_t\), where
\(P_i=I-s_i s_i^\top/\|s_i\|^2\); the actual per-column gradient also
contains the latent code coordinate and normalization factor. This projection
is tangent to the individual slot but is not generally orthogonal to the span
of all state slots, so it does not by itself prove globally nonredundant
memory. The overall method uses a learned key code and query/retrieval read;
the paper does not define a load-bearing Mercer sequence kernel. It is direct
prior art for orthogonal fixed-slot updates, not complete-model equivalence
to an admitted KSKBL core. No candidate, implementation, test, or experiment
was added. Phase 3 remains open and Phases 4–6 remain incomplete. See
`ORTHOGONAL_STATE_RECURRENCE_PRIOR_ART_SCREEN.md` and P142.

## Phase 1 follow-up — Dynamical Kernel Attention, 2026-12-05

Reviewed the official arXiv v2 full text for Racioppo's DKA. The method
derives attention scores from a stationary linear SDE, conditions transported
past-token measurements on the current state, applies robust Student-t
weights, and updates values through a null-slot information-form step. For a
stable isotropic head, bounded values, and at most one token per integer lag,
its proposition bounds cache-eviction change by
\(B\theta(3+\theta)e^{-\mu T}\). The full computation still uses Q/K/V
projections, query-to-key reads, and pairwise sequence interactions; its
paper describes two \(N\times N\) matrix products and a tiled attention
implementation. The attention score is not specified as a symmetric PSD
kernel on histories. This is component-level prior art for dynamical robust
attention and cache eviction, not a Keyless recurrent kernel mechanism or
complete-model equivalence to KSKBL. The preprint reports one training run
per model and does not report between-run variation; results were not
reproduced. No KSKBL candidate, code, tests, or experiments were added. Phase
3 remains open and Phases 4–6 remain incomplete. See
`DYNAMICAL_KERNEL_ATTENTION_PRIOR_ART_SCREEN.md` and P143.

## Phase 1 follow-up — Algebraically Periodic RNN Cells, 2026-12-05

Reviewed Yotov's publisher full text, published 2026-12-05. Its AP-D and
AP-Q models impose W^k = I through diagonal similarity and orthogonal
conjugation, respectively; AP-Q also preserves orthogonality and unit spectral
norm for an orthogonal base matrix. I compared the recurrent-cell equations
with the KSKBL definition. The source's “recurrent kernel” is the matrix
operator W, not a symmetric PSD Mercer sequence kernel. The architecture
is fixed-state and has no token-addressed retrieval, so it is keyless under
the project's operational criterion, but it does not pass the independent
Kernel-Based criterion. This is component prior art for finite-order
recurrence and conjugacy, not complete-model equivalence. No candidate, code,
test, or experiment was added; reported results were not reproduced. Phase 3
remains open and Phases 4–6 remain incomplete. See
`ALGEBRAICALLY_PERIODIC_RNN_PRIOR_ART_SCREEN.md` and P144.

## Phase 1/2 follow-up — Constant-memory linear attention, 2026-12-05

Reviewed the publisher text of Liu, Du, and Eriksson's 2026 article. The
feature state `S_t = gamma * S_(t-1) + phi(k_t) v_t^T` expands to a
query-to-historical-key weighted value sum, so fixed sequence-length storage
does not make the read Keyless under the repository criterion. The paper's
`LayerNorm(softplus(Wx))` map also fails to guarantee nonnegative final
coordinates under standard centered LayerNorm. For the two-dimensional
pre-softplus inputs (0, 1) and (1, 0), the feature vectors are opposites,
giving a negative inner product even though their Gram matrix is PSD.
Clamping the denominator to
epsilon does not restore convex normalized weights for that case. Reported
results were not reproduced. A Python 3.14 / NumPy 2.5.2 float64 sanity
check with epsilon 1e-5 returned cross-score -1.999792 and Gram eigenvalues
approximately 0 and 3.999584. No KSKBL candidate, core code, or learning
experiment was added. Phase 3 remains open; Phases 4–6 remain incomplete. See
`CONSTANT_MEMORY_LINEAR_ATTENTION_SCREEN.md` and P145.

## Phase 1 follow-up — Hit-and-run random-feature dynamical maps, 2026-12-05

Inspected Mandal and Gottwald's 2025 *Nature Communications* paper at the
one-step predictor, ridge objective, hit-and-run feature selection, tendency
skip, deep fitting, and localization equations. The finite tanh feature map
induces a PSD kernel on complete physical states, and the primal ridge
readout is exactly finite-feature kernel ridge regression by the standard
primal-dual identity. The task fits a Markov state-to-next-state map;
repeatedly applying it is not a separate learned memory update for arbitrary
input histories. This is close prior art for that restricted prediction task,
not evidence for a general history-state mechanism. Results and code were
not reproduced or used. No candidate or implementation was added. Phase 1
remains in progress; Phase 3 remains open;
Phases 4–6 remain incomplete. See
`HIT_AND_RUN_RANDOM_FEATURE_MAP_PRIOR_ART_SCREEN.md` and P146.

## Phase 1/2 follow-up — RNN NTK limit on ergodic data, 2026-12-05

Inspected the official arXiv abstract and version 4 full text for Lam,
Sirignano, and Spiliopoulos, including the simplified RNN recurrence, online
training setup, Theorem 3.3, and equation (3.12). The paper's
positive-semidefinite NTK bilinear form appears in the infinite-width
parameter-training limit, while inference-time sequence processing remains
an RNN state transition. Recorded this as partial mathematical component
prior art, not candidate-level equivalence, and added P147 to distinguish
training kernels from KSKBL inference operators. The paper's theorem was not
independently proved, and its results were not reproduced. No code, test,
benchmark, experiment, or KSKBL candidate was added. Phase 1 remains in
progress; Phase 3 remains open; Phases 4–6 remain incomplete. See
`RNN_NTK_ERGODIC_DATA_PRIOR_ART_SCREEN.md`.

## Phase 1/2 follow-up — Tensor-power recurrent models, 2026-12-05

Reviewed the AISTATS 2021 proceedings record and full paper, including
Equation 3 and Theorems 2–3. I derived the degree-two embedding of K3's
antisymmetric pair state and K13's order-two-signature state into the
symmetric quadratic tensor-power transition family by adding a constant
coordinate. This is a restricted recurrence-component relation; the source
does not define either candidate's feature kernel or learning system. I also
scoped Theorem 3 to its nonzero state-only block and unbounded-domain
Jacobian conclusion. No code, tests, experiments, or candidate were added;
no candidate status changed. Phase 1 remains in progress; Phase 3 remains
open; Phases 4–6 remain incomplete. See
`TENSOR_POWER_RNN_PRIOR_ART_SCREEN.md` and P148.

## Phase 1/2 follow-up — Withdrawn long-context recall bound, 2026-12-05

Inspected Yan Zhou's official arXiv v1 and v2 records for *The Impossibility
Triangle of Long-Context Modeling*. The v2 notice withdraws the paper and
identifies the omitted query-key conditioning in Equation 11 and an insufficient
positivity condition in the stated bound. I independently re-derived a
finite-state bound for the narrowly specified independent-uniform-value recall
task by conditioning on all value-independent task randomness and applying
conditional Fano. The bound is standard information theory; it does not define
a KSKBL operator or establish a new theorem contribution. I also noted that
Theorem 14's finite-precision interpretation requires a more explicit
quantization or noise model; this concern is separate from the stated withdrawal
reasons. No candidate, code, test, or experiment was added. Phase 1 remains in
progress, Phase 3 remains open, and Phases 4–6 remain incomplete. See
`LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md` and P149.

## Phase 1/2 follow-up — K9 power-law forecast-risk prior art, 2026-12-05

Rechecked Yuheng Song's official arXiv v2 full text for *The Cost of Long
Memory: State, Context, and Stability Complexity in Sequence Models*
(arXiv:2610.08816v2, revised 2026-11-25). Theorem 1 gives matching
root-exponential excess forecast-risk bounds and a
`Theta(log^2(1 / tau))` state-count law for a `j^(-alpha)` predictive-memory
target with `alpha > 1`, in a stable regular-spectrum stationary forecasting
model and a finite-context linear-state class that includes diagonal
exponential modes. K9's lag starts at zero, `w_l = (1 + l)^(-alpha)`; aligning
one-step forecast indexing gives `a_j = w_(j - 1) = j^(-alpha)`. This is
direct target-specific prior theory for the fixed linear-filter component.
It does not cover arbitrary input streams, K9's learned feature/kernel map,
or its cross-entropy objective, and it is not a K9-derived result.

Corrected the K9 derivation, originality register, similarity table, design
space assessment, and prior-art relationship to state this scope. Added P150
to prevent both overlooking this theorem and overextending it. The proof,
constants, and reported experiments were not independently reproduced; no
code, test, or new candidate was added. K9 remains rejected before core
implementation; Phases 4–6 remain incomplete. See
`candidates/K9/DERIVATION.md`, `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, and
`PITFALLS.md`.

## Phase 1 follow-up — VORT fractional mode-bank screen, 2026-12-05

Inspected Nabil Mlaiki's official arXiv v1 full text for *VORT: Adaptive
Power-Law Memory for NLP Transformers* (arXiv:2605.08966v1). Its positive
SOE mode recurrence is component prior art for K9 when a fixed bank's decay
and write coefficients are matched. VORT's GL weights differ from K9's
shifted algebraic weights at finite lags; only their tail exponent can match
under `beta = 1 - alpha`. Its full mechanism uses query-key associative
retrieval and does not satisfy KSKBL's Keyless criterion. No complete-model
equivalence is claimed.

An independent equation check found that the displayed Laplace density
integrates to `w_(j + 1)` rather than the defined `w_j`; the stated
`lambda_min = epsilon / (2 T)` lower-tail bound fails at
`alpha = 1/2`, `T = 2`, and `epsilon = 0.01`; the log-change quadrature
coefficient appears to omit its Jacobian; and Proposition 4.2's definition
of `R` conflicts with its later `C_f^2 R` factor. These findings are scoped
to the inspected v1 text and do not rule out a corrected SOE theorem. The
paper's proofs and experiments were not reproduced. Recorded the audit in
`VORT_PRIOR_ART_AUDIT.md`, added P151, and updated K9's prior-art records. No
candidate, code, test, or experiment was added. K9 remains rejected; Phases
4–6 remain incomplete.

## Phase 1/2 follow-up — FRACTAL fractional-measure SSM audit, 2026-12-05

Inspected the official arXiv v1 full HTML for Li et al.'s FRACTAL and its
PMLR record. FRACTAL defines a normalized endpoint-singular power-law measure,
Jacobi/HiPPO projection states, an LTV update, and an LTI diagonal-mode
architecture. This is direct prior art for fractional recurrent memory. The
unaugmented scalar LTI filter intersects K9's general fixed-readout
exponential-mode family under matched real rates and coefficients; it is not
equivalence of the full FRACTAL or K9 systems. FRACTAL's displayed mechanism
is operationally Keyless. The paper does not formulate a Mercer sequence-
history kernel as its learning mechanism. Its finite projection coefficients
can be interpreted as a feature map, but the source does not establish the
project's operative-kernel and learning-rule conditions; this screen leaves
formal Kernel-Based eligibility unresolved.

The v1 equations have an operator mismatch: main-text Eq. (8) omits the
fractional rational term that Appendix F Eq. (47) includes. If the latter is
used, the ordinary weighted inner products in Eq. (48) diverge at the right
endpoint for every positive singularity index. The stated degree-preserving
argument for this rational operator also does not establish triangularity.
The main-text zero-order-hold input coefficient has the opposite sign from
Appendix H Eq. (59) and the direct integral of the stated ODE; the
implementation was not inspected.
These are scoped issues in the displayed v1 derivation; a corrected,
regularized operator is not ruled out and the finding does not create a
novelty claim. Added `FRACTAL_PRIOR_ART_AUDIT.md` and P152, corrected the K9
source-access record, and updated the related design-space, originality,
similarity, prior-art, phase, and provenance entries. No candidate, code,
test, or experiment was added. K9 remains rejected; Phase 3 is open and
Phases 4–6 remain incomplete. No reported result was reproduced. Added and
ran the isolated standard-library diagnostic
`research/diagnostics/verify_fractal_v1_equations.py`. At alpha = 0.5, its
closed-form cutoff values rise from 17.2716 at epsilon = 1e-2 to 1997.1726
at epsilon = 1e-6. For A = 1, Delta = 0.1, B = 1, the direct ZOH integral is
0.09516258 while the main-text expression is -0.09516258. This corroborates
the arithmetic only; it does not test the authors' implementation or
reproduce the paper's reported results.

## Phase 1–3 follow-up — K16 renewal-age kernel hazard, 2026-12-05

Started from next-event prediction for an intermittent binary sequence under
an explicit iid-interarrival renewal assumption. Derived the discrete
hazard, scalar age transition, and Bernoulli likelihood factorization; then
screened a Mercer-kernel weighted conditional event-rate estimator against
Türkmen et al.'s discrete renewal and self-modulating renewal framework,
Gámiz and Lindqvist's kernel-smoothed trend-renewal estimation, and Chen's
kernel-weighted survival-hazard estimator. The exact age-feature
specialization is not asserted to appear verbatim in any source, but its
defining state and estimator components are established. The kernel is
operative in the hazard readout, but it yields no distinct estimator or age
transition; the task is limited to renewal events, and direct support reads
grow with the number of distinct ages. K16 is rejected before
implementation. Added and ran the standard-library diagnostic
`research/diagnostics/renewal_hazard_identity.py`; it verified interval
probabilities against the hazard product to maximum absolute error
5.551115123125783e-17 and matched the age trace for intervals (2, 4, 1).
This checks only the displayed arithmetic, not a learned model. Added
`candidates/K16/DERIVATION.md`, updated the prior-art and audit records, and
added P153. No model implementation, test suite, data, or learning experiment
was made. Phase 3 remains open, K0–K16 are rejected, and Phases 4–6 remain
incomplete. Literature review is non-exhaustive; human review is pending.

## Phase 1 follow-up — recursive and streaming hazard estimation, 2026-12-05

Screened whether a streaming or fixed-update rewrite could rescue K16's
kernel-smoothed renewal-age hazard. Douma, Mokkadem, and Pelletier (2018)
already introduce recursive kernel hazard estimation for censored IID
observations. Their publisher abstract and indexed introduction were
available, but the full paper equations were not, so this is method-family
prior art rather than an equation-level equivalence result. Aurouet and
Patilea (2025 preprint; 2026 journal paper) use recursive kernel smoothing
for conditional hazard estimation. Musta and Patilea (2026 preprint) study
time-uniform inference with one-pass kernel, series, and histogram learners.
Their sample-arrival index is not an autoregressive token index, and their
one-pass definition can use a growing number of scalar averages. Therefore,
streaming alone neither creates a novel hazard estimator nor proves a
fixed-size recurrent KSKBL state. K16 remains rejected; no K17 was opened.
Added `K16_STREAMING_HAZARD_PRIOR_ART_SCREEN.md`, updated the prior-art and
originality records, and added P154. No code, test, data, or learning
experiment was added. Phases 4–6 remain incomplete; literature review is
non-exhaustive and human review is pending.

## Phase 2 follow-up — K16 Gaussian age-kernel rank, 2026-12-05

Derived the strict positive definiteness and infinite feature-space rank of
the Gaussian kernel `k_gamma(a,b)=exp(-gamma(a-b)^2)` on distinct ages in
`N_0`, using its Fourier representation and a Vandermonde argument. This
excludes an exact finite-dimensional dot-product feature map on the
unbounded age domain. For a capped domain, the exact K16 empirical estimator
reduces to per-age event and exposure counts. After n observations, the table
uses 2(A_max+1) scalar counters and O(A_max log(n+1)) counter bits; updates
take constant word operations when each counter fits in one word of width at
least ceil(log2(n+1)), and predictions take O(A_max) kernel evaluations
under fixed-cost arithmetic. P156 records the distinction between counter
slots and bit storage. This is a standard sufficient-statistic
representation, not a new learning mechanism.

The result does not exclude nonlinear finite-state predictive systems,
approximation, or restricted process classes. It does not affect K16's
Rejected status, which follows from existing kernel hazard-estimation prior
art. Added `K16_GAUSSIAN_KERNEL_RANK_BOUNDARY.md`, P155–P156, and cross-references
to phase status, originality, similarity, prior-art, design-space, and K16
records. Inspected Micchelli's 1986 primary paper, DOI
10.1007/BF01893414. No candidate, model code, test, dataset, or learning
experiment was added. The existing suite had passed 68 tests earlier in this
turn; those tests do not validate the derivation or an accepted core. Phases
3–6 remain incomplete, and human originality review is pending.

## Phase 2 follow-up — associative kernel-state composition boundary, 2026-12-05

Reframed the scan question as an exact representation-closure requirement,
not a claimed novelty gap. For token maps `T_x`, chunk summaries must form a
monoid homomorphism and act on the state exactly; associativity of function
composition alone does not imply a compact summary. For the RKM-compatible
scalar polynomial kernel `k(u,v)=(uv)^2`, the transition
`T_x(c)=x+c^2` produces a monic composed polynomial of degree `2^n`.
This rules out a polynomial summary with a fixed maximum degree for that
family only. It does not rule out other encodings or all fixed-dimensional
summaries.

Adversarial prior-art comparison added EWS (causal weighted signatures with
finite truncation and a modified Chen scan identity), Volterra signatures
(kernel-weighted path features, Volterra–Chen composition and an induced path
kernel), RFSF (fixed-truncation streaming kernel features), and the existing
RKM recurrence. These occupy the broad mechanism intersection; no distinct
KSKBL contribution was identified. No candidate or model was created.
Executed `research/diagnostics/verify_quadratic_composition_degree.py` with
exact integer coefficients for 0–8 updates; it reported degrees
1, 2, 4, 8, 16, 32, 64, 128, 256 and leading coefficient 1 each time. This
finite diagnostic agrees with the induction proof but is not a model test,
learning experiment, or originality proof. No KSKBL core code was changed.
Phase 2 and 3 remain open; Phases 4–6 remain incomplete. See
`ASSOCIATIVE_KERNEL_STATE_BOUNDARY.md` and P157.

## Phase 1 follow-up — nonlinear parallel-training routes, 2026-12-05

Expanded the adversarial review beyond associative summaries. Lim et al.
introduced DEER for parallel nonlinear sequence evaluation; Gonzalez et al.
later analyzed scaling and stability and proposed quasi-Newton and stabilized
variants. The latter cast the complete nonlinear RNN trajectory as a system
of equations; Newton corrections have block-bidiagonal Jacobians and reduce
to linear recurrences solvable by associative scan. Their paper reports dense
per-iteration work `O(T D^3)` and memory `O(T D^2)`. ParaRNN (ICLR 2026)
applies Newton iterations and parallel reductions to nonlinear RNN cells.
GTF-DEER targets dynamical-system reconstruction. Parallel Recursive LSTM
uses a balanced gated tree, so it changes the left-fold recurrence semantics.
These methods establish parallelization routes, not a Mercer sequence kernel
or a KSKBL core. They also show that failure of a compact exact scan summary
is not a general sequential-training lower bound. Only the PR-LSTM abstract
was inspected; no experiments or code were reproduced. Added
`NONLINEAR_PARALLEL_TRAINING_PRIOR_ART_SCREEN.md` and P158. No candidate or
core code was added; Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — recurrent signature-RKHS representation, 2026-12-05

Screened Fermanian et al.'s official NeurIPS 2021 paper as a direct check on
the Kernel-Based part of KSKBL. It defines a PSD path kernel from the inner
product of time-augmented signatures and proves that, under assumptions
(A1)–(A2), outputs of a broad class of recurrent models are approximated by
linear functionals in that signature RKHS with an `O(1/T)` discretization
term. The PSD proof is the standard feature-map norm identity and adds no
new result. This is representation-level prior art, not a bounded-memory
online kernel-state implementation or a complete KSKBL equivalent. Added
`RNN_SIGNATURE_RKHS_PRIOR_ART_SCREEN.md` and P159; no candidate was opened and
no originality status changed. The search remains non-exhaustive; Phases
4–6 remain incomplete.

## Phase 2 follow-up — kernel operationality boundary, 2026-12-05

Derived a tautology check for the Kernel-Based part of KSKBL. For any scalar
prefix predictor `f`, the feature map `u -> f(u)` induces the PSD kernel
`k_f(u, v) = f(u) f(v)`; a vector output gives a rank-at-most-output-dimension
kernel, and a finite recurrent state gives its own state-inner-product
kernel. These constructions can be made after any predictor is already
specified, so kernel existence is not a discriminating architecture
property. This is a standard PSD identity, not a novel result. Added
`KERNEL_OPERATIONALITY_GATE.md` and P160 as a focused extension to the
existing `FOUNDATIONS.md` contract: candidates must define a non-circular
kernel/feature operator, prove its domain-specific PSD property, show it
enters the causal update or inference read before prediction, and inspect for
implicit query-to-token retrieval. No candidate, implementation, or
originality disposition changed. Phase 2/3 remain open and Phases 4–6 remain
incomplete.

## Phase 2 follow-up — finite affine prefix-kernel direction recheck, 2026-12-05

Rechecked a possible next direction: a finite-dimensional feature map of
prefixes with an affine per-token append rule and a linear readout. Adding a
constant coordinate converts each affine append map into a linear transition,
so the resulting scalar prefix function is a finite weighted-automaton
realization. Under the stated linear-realization assumptions, Hankel rank
characterizes its minimum state dimension. These arguments and their scope
are already recorded in `KERNEL_FEATURE_CLOSURE_CONSTRAINT.md` and
`FINITE_RANK_PREFIX_STATE_HANKEL_SCREEN.md`; reopening the same construction
would be duplication, not a new KSKBL candidate.

This boundary does not classify nonlinear updates, nonlinear readouts,
approximate realizations, or arbitrary infinite-rank feature maps. Those
require separate problem definitions and prior-art audits. A targeted web
search reconfirmed that kernel predictive states, recurrent kernel methods,
and kernel state-space models are already represented in the repository; it
supplied no new overlooked mechanism for this direction. No K17 was opened,
no originality status changed, and no code, test, training run, or experiment
was added. Phase 2/3 remain open; Phases 4–6 remain incomplete.

## Phase 2 follow-up — feature-coordinate conjugacy boundary, 2026-12-05

Strengthened the Kernel-Based admission check with a standard state-space
conjugacy argument. For any injective feature map on the reachable states of
a deterministic recurrence, defining the transformed update by conjugating
the original transition and transforming its readout preserves every finite
input-output sequence; the induced state Gram kernel is PSD but does not
change that function. For non-injective maps, exact quotienting requires
readout and successor-feature consistency on every fiber. The proposition
was proved by induction and explicitly does not classify support-dependent
kernel expansions, restricted RKHS readouts, Bayesian updates, or approximate
features. Added `STATE_FEATURE_CONJUGACY_BOUNDARY.md`, extended
`KERNEL_OPERATIONALITY_GATE.md`, and recorded P162. This is a standard
representation result and project screening constraint, not a new algorithm
or originality result. No candidate, code, test, training run, or experiment
was added; Phase 2/3 remain open and Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — sparse online Koopman operator learning — 2026-12-05

The focused search checked the current official arXiv v4 and the lead
author's publication page for “Nonparametric Sparse Online Learning of the
Koopman Operator.” The method applies stochastic operator gradient descent
to consecutive Markov-state pairs, represents its CME/Koopman estimate by a
double sum of RKHS sample features, and sparsifies this support expansion by
a Hilbert-Schmidt projection-error threshold. Because the kernel directly
determines the learned operator, this is genuine kernel-based online
operator-learning prior art. The model receives a Markov physical state; it
does not define a fixed-size summary of arbitrary token histories. Its
adaptive dictionary is not subject to a hard size cap and uses query-to-
support kernel evaluation in its native state domain. This is family-level
overlap, not exact equivalence to a KSKBL candidate. Added
`KOOPMAN_SPARSE_ONLINE_PRIOR_ART_SCREEN.md` and P163, and cross-referenced
`PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, `DESIGN_SPACE.md`, `PHASE_STATUS.md`,
`ORIGINALITY.md`, `PROVENANCE.md`, and `AI_USAGE.md`. No candidate, code,
test, training run, benchmark, or experiment was added. Phase 1 remains in
progress; Phase 3 remains open; Phases 4–6 remain incomplete.

## Phase 1 follow-up — history-space shift-append prior art — 2026-12-05

Screened Lennon J. Shikhman’s official arXiv v2 full text for HS-FNO. Its
state is a delay-PDE history segment; the update predicts the newly exposed
future slice and transports known slices exactly by shift-append. This is
direct prior art for explicit finite-window history evolution. HS-FNO does
not specify a positive-definite Mercer kernel on sequence prefixes or a
fixed-size state for arbitrary token histories, so it is not a
complete-model equivalent to an unspecified KSKBL candidate. Its output
dimension claim does not establish an end-to-end latency advantage, and its
experiments were not reproduced. Added
`HISTORY_SPACE_SHIFT_APPEND_PRIOR_ART_SCREEN.md` and P164, and cross-linked
the prior-art, similarity, design-space, originality, phase-status,
provenance, and AI-use records. No candidate, code, test, training run,
benchmark, or experiment was added. K0–K16 remain rejected; Phase 1 remains
in progress, Phase 3 remains open, and Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — recurrent state migration information limits — 2026-12-05

Screened Qureshi’s official arXiv v2 full text for “Information Limits of
Replay-Free Recurrent State Migration.” The paper studies the auxiliary
history information needed before an affine transition replacement is
revealed, and gives scoped continuous-coordinate and fixed-query
tolerance/bit results. Its task differs from KSKBL’s fixed-model causal
prediction; the real-input topological bounds do not automatically transfer
to finite-alphabet token histories. The paper supplies no Mercer sequence
kernel or KSKBL learning operator. Added
`REPLAY_FREE_STATE_MIGRATION_PRIOR_ART_SCREEN.md` and P165, and cross-linked
the prior-art, similarity, design-space, originality, phase-status,
provenance, and AI-use records. No candidate, code, tests, or experiment
were added. K0–K16 remain rejected, Phase 3 remains open, and Phases 4–6
remain incomplete.

## Phase 1–2 follow-up — fixed-matrix associative recall — 2026-12-05

Inspected Samuel Larson's official arXiv v1 full text for the fixed-matrix
associative-recall paper. Its DeltaNet variant writes key/value associations
to recurrent matrices and reads them using a query vector. It reports high
accuracy on a restricted 32-binding task, but this does not meet the strict
Keyless criterion or define an operative Mercer sequence kernel. The 32 KiB
figure covers only the two matrix states and excludes fixed token-specific
bias tables and other inference memory. The empirical average-case result
does not refute a worst-case predictive-law packing proposition; the
guarantees and quantifiers differ. Added
FIXED_MATRIX_ASSOCIATIVE_RECALL_PRIOR_ART_SCREEN.md and P166, and updated the
prior-art, similarity, design-space, originality, phase-status, provenance,
and AI-use records. No candidate, code, test, training run, benchmark, or
experiment was added. K0–K16 remain rejected; Phase 1 remains in progress,
Phase 3 remains open, and Phases 4–6 remain incomplete. Human review remains
pending.

## Phase 1 follow-up — weighted-automata sequence-kernel source access — 2026-12-05

Rechecked the repository's access-limited weighted-automata sequence-kernel
screen and searched for an author-hosted full text. Located Slimane
Bellaouar's 2018 doctoral thesis (HAL tel-01832502); indexed contents show a
GASWA chapter on gappy subsequence features and weighted-automaton
intersection, adding lineage evidence to the 2017 conference and 2021 journal
records. The direct HAL file was denied in the available reader, and the
public Academia copy has corrupted placeholder extraction. Search excerpts
were not treated as complete equation or proof inspection. Added the access
audit to WEIGHTED_AUTOMATA_SEQUENCE_KERNEL_SCREEN.md and recorded P167.
No K17 was opened, no implementation or experiment was added, and no
candidate disposition changed. Phase 1 remains in progress; Phase 3 remains
open; Phases 4–6 remain incomplete.

### 2026-12-05 — KAPS journal indexed-method access follow-up

Rechecked Li and Príncipe's 2026 Signal Processing KAPS article. The
official publisher search record exposes a PDF-indexed method preview beyond
the abstract: iSPEED is described as a rank-one Gram-eigensystem update with
filter-coefficient transfer across changing bases; siSPEED uses a novelty
criterion to limit the dictionary; the journal text also describes an exact
eigensystem update and an LMS well-posedness result for finite data without
an added solution-norm penalty. The PDF could not be opened in the available
reader. I therefore did not treat these excerpts as verified equations or
proofs, and did not infer that the final journal article uses exactly the
2025 arXiv equations. The 2025 arXiv full text remains the equation-level
source for the eigenmap and the coefficient-transfer counterexample.

Updated PRIOR_ART.md, SIMILARITY_AUDIT.md, and PHASE_STATUS.md with this
access distinction. Corrected the Phase 1 summary: the ICML 2026 finite-group
composition article was inspected in the official proceedings and the
authors' arXiv v2 full text; it should not be described as an access-limited
source. No candidate, code, test, training run, benchmark, or experiment was
added. K0–K16 remain rejected; Phase 1 remains in progress, Phase 3 remains
open, and Phases 4–6 remain incomplete.

## Phase 1–2 follow-up — recurrent process composition semantics — 2026-12-05

Inspected Shanfeng Hu's final TMLR/OpenReview paper “Proc-to-Spec: A
Functorial Map of Network Processes,” including its graph-state process
definition, recurrent update class, and identity/composition arguments.
Derived the path semantics explicitly: if each observation x induces a
transition T_x, then an observation word x_1...x_n maps to
T_(x_n) composed with ... composed with T_(x_1); the empty word maps to
identity, and concatenation maps to composition. Therefore deterministic
recurrent updates compose on their actual input paths. The paper compares a
multi-observation path with a one-update endpoint calculation in its
explicit state-pair category, where the direct endpoint arrow stands for
the composite path. This tests whether the model factors through that
endpoint-only category. It is a path-independence constraint induced by the
selected semantics, not a generic property of sequence learning. The
identity argument likewise equates a no-op with re-observing an unchanged
state.

Added FUNCTORIAL_PROCESS_SEQUENCE_AUDIT.md and P168, and updated the
prior-art, similarity, design-space, phase-status, originality, provenance,
and AI-use records. No candidate, code, test, training run, benchmark, or
experiment was added. No KSKBL originality claim follows. K0–K16 remain
rejected; Phase 1 remains in progress, Phase 3 remains open, and Phases 4–6
remain incomplete.

## Phase 1 prior-art screen — Mamba-3 — 2026-12-05

Inspected the full arXiv HTML for Lahoti et al., “Mamba-3: Improved
Sequence Modeling using State Space Principles” (arXiv:2603.15569; ICLR
2026), including the exponential-trapezoidal recurrence, complex-state
equivalences, SSD representation, MIMO equations, and chunked computation.
The paper supplies direct component prior art for a previous/current-input
write, data-dependent state rotations, matrix-valued MIMO recurrence, and
chunked scans. Its SSD view factors C and B as Q/K, and the exact SSD
expression weights historical values through those factors.
Under the repository's function-level operational rule, the Mamba-3 SSM
mixer fails the strict Keyless gate even though recurrent inference does not
materialize a token-indexed K cache. The paper does not define a Mercer
sequence kernel or make one the learning mechanism. No complete-model
equivalence to a KSKBL candidate was found; no candidate was opened and no
status changed. Added
`MAMBA3_PRIOR_ART_SCREEN.md`, updated the prior-art/originality/similarity and
design-space records, and added P169 to preserve the operational Keyless
audit lesson. No code, tests, training, or benchmark were run. K0–K16 remain
rejected; Phase 1 remains in progress and Phases 4–6 remain incomplete.

## Phase 1 source-coverage recheck — LRKOL/SRKOL — 2026-12-05

A targeted external search for recurrent kernel state feedback returned Fan
and Song's 2014 LRKOL paper and Fan et al.'s 2015 SRKOL paper. A repository
search then confirmed that both sources, their access limitations, and the
mechanism-family boundary were already recorded in `PRIOR_ART.md`, with
controls P34 and P38. The official PubMed record for LRKOL provides an
abstract and DOI but not its full equations in the available source; the
ScienceDirect SRKOL preview again exposed only partial indexed text. No
equation-level comparison, candidate classification, or Phase status
changed. This check exposed a process error: the repository index should be
searched before launching an external family-level search. Added P170 to
prevent duplicate literature work. No code, tests, or experiments were
added.
## Phase 1 prior-art screen — KMED-PrO — 2026-12-05

Inspected the full arXiv HTML for Wang, Nüsken, and Oates, “PrO Filtering
via Kernel Mean Embedding Dynamics” (arXiv:2611.34809v1), including the
filtering objective, PrO homotopy, kernel-gradient particle equations,
Algorithm 1, cost discussion, and limitations. The method uses a
positive-definite kernel on latent state values to transport an equally
weighted empirical posterior ensemble. It is adjacent prior art for
kernel-dependent online state evolution. Its latent-distribution filtering
task and supplied observation/transition models do not define a token-history
kernel or neural next-token learning rule. No equivalence to a KSKBL
candidate was established. Added the source screen and P171; no candidate,
code, tests, training, or experiment was added. K0–K16 remain rejected;
Phase 1 remains in progress and Phases 4–6 remain incomplete.

The source lineage was then checked against Wang and Nüsken's 2024 KME-
dynamics full HTML and Maurais and Marzouk's 2024 KFR-flow full HTML plus
official ICML record. The 2024 KME paper gives the kernelized continuity
equation and RKHS velocity ansatz, its quadratic-kernel Kalman-Bucy case,
and its stated reduction to KFR flow for specified parameters. The 2026
paper's narrower extension is the PrO path and its time- and law-dependent
potential. Updated the mechanism classification and admission gate to avoid
crediting KMED-PrO with originating particle KME transport. This changes no
KSKBL candidate status and creates no new candidate.

## Phase 1–2 problem screen — finite-state kernel prediction — 2026-12-05

Checked the repository's finite-state and predictive-state records before
external review, then inspected the full arXiv v1 HTML for Cifuentes,
Figueira, Bendersky, and Moroni's 2026 prediction-game paper. Its theorems
concern individual binary sequences and asymptotic 0–1 miss rate, not
stationary-source log loss or exact-real neural state. For the proposed
state-cardinality-only question, showed that any deterministic kernel
predictor with an S-bit complete recurrent state is contained in the
unrestricted finite-state predictor class with at most 2^S states. The
minimax ordering is elementary class inclusion and says nothing about
operation count, model description length, or sample efficiency. Rejected
the problem formulation before candidate generation; no K17, algorithm,
code, tests, or experiments were produced. See
`FINITE_STATE_KERNEL_PREDICTION_PROBLEM_SCREEN.md` and P172.

## Phase 1 prior-art screen — primitive-recursive superpredictor — 2026-12-05

External search followed the open constraint from the finite-state screen:
universal claims need a computational predictor-class boundary. Inspected
Leshem's full arXiv v1 HTML, including the expert/loss definitions,
Theorem IV.3 and its fixed-expert regret bound, the computable stationary-
ergodic Bayes result, and the finite-state separation. The work establishes
a computable but non-primitive-recursive growing-expert master under
individual-sequence conditional zero-one loss; it supplies neither a
Mercer kernel nor a fixed-width recurrent update. Its theoretical results
constrain universality claims but do not establish equivalence or a
resource-matched advantage for KSKBL. Added the prior-art screen and P173;
no K17, code, test, or experiment was produced. See
`PRIMITIVE_RECURSIVE_SUPERPREDICTOR_PRIOR_ART_SCREEN.md`.

## Phase 1 problem screen — predictive relevance and event surprisal — 2026-12-05

Started from a problem distinction: whether memory importance should track
one-step event surprisal or a token's effect on the conditional law of the
future. Defined the diagnostic squared MMD between the future-suffix laws
conditioned on a history and on that history plus the current token, with
characteristic-kernel and integrability qualifications. A rare Bernoulli
event independent of the suffix gives unbounded surprisal but zero
future-law discrepancy, so the quantities are not interchangeable. This
counterexample is elementary and is not an algorithmic contribution.

For the expected squared MMD score Jκ(h), proved directly that zero score is
equivalent to X being conditionally independent of the suffix F given h,
provided the future-suffix kernel is characteristic and the embeddings
exist. Compared it with I(X; F | H=h), the expected KL divergence from
P(F | h, X) to P(F | h); both have the same zero-dependence condition under
their assumptions but are not the same quantity. This is a diagnostic
identity, not a new theorem or learning rule.

Inspected Schmidhuber's official NIPS 1991 record and the full 1993
Schmidhuber–Mozer–Prelinger paper. Section 5 directly defines irrelevant
noise by equality of future laws conditioned on the past with and without
the current event, then proposes a reverse-time chunker and two predictors
of its future state to control an upper-level memory update. The paper says
small examples were implemented but notes that limitations were unclear;
those examples were not independently reviewed or reproduced. Also inspected
the full NeurIPS 2025 paper by Broadbent, Whiteley, Allison, and Lovett for
AMCMD and conditional distribution compression, and Fukumizu et al.'s full
NIPS 2007 paper on kernel conditional dependence. Cross-checked K4/K14 and
predictive-state screens. This is substantial overlap in problem and
design direction; the sources do not establish equivalence between the
complete models or the exact RKHS/MMD diagnostic. No distinct KSKBL
mechanism, causal bounded-state update, or learning contribution was found.
No K18 was opened; K0–K17 remain rejected. No code, tests,
training, benchmark, or experiment was added or run. Phase 1 remains in
progress; Phase 3 remains open; Phases 4–8 remain incomplete. Human review
remains pending.

- Artifact: `PREDICTIVE_RELEVANCE_COMPRESSION_SCREEN.md` and P176, with
  cross-references in `PRIOR_ART.md`, `DESIGN_SPACE.md`,
  `SIMILARITY_AUDIT.md`, and `PHASE_STATUS.md`.
- Sources: Schmidhuber (1991),
  <https://papers.neurips.cc/paper_files/paper/1991/hash/2bb232c0b13c774965ef8558f0fbd615-Abstract.html>;
  Schmidhuber, Mozer, and Prelinger (1993),
  <https://home.cs.colorado.edu/~mozer/Research/Selected%20Publications/reprints/SchmidhuberMozerPrelinger1993.pdf>;
  Broadbent et al. (2025),
  <https://proceedings.neurips.cc/paper_files/paper/2025/hash/7283957fa5aa3bd79870ac8753f2f742-Abstract-Conference.html>.
- Fukumizu et al. (2007),
  <https://papers.nips.cc/paper_files/paper/2007/hash/3a0772443a0739141292a5429b952fe6-Abstract.html>.
- Scope: targeted primary-source literature review and direct mathematical
  counterexample. No source code, data, figures, or reported experiments
  were copied or reproduced. No originality certification or performance
  claim was made.

## Phase 1–3 candidate review — K17 RKHS projection transition — 2026-12-05

Started from the question of an order-sensitive, norm-bounded state
transition without token-addressed value storage. Derived the rank-one
orthogonal projector onto the current token's normalized RKHS section,
proved one-step contraction from its two eigenspaces, and wrote its
reproducing-property form. The order effect follows from noncommuting
projectors; these are standard geometric facts. Equation-level search found
that the finite-feature update is a one-factor generalized Householder
recurrence in DeltaProduct and matches SRM's separate tracking-channel
update under matching maps. The explicit infinite-RKHS expansion may grow
with sequence length. No distinct task, fixed-size exact state, or
kernel-specific learning rule was found, so K17 was rejected before
implementation. No code, tests, training, or experiments were made.

Also screened Dynamic Compression in Recurrent Networks. Its active state is
fixed-size but it retains and revisits raw history, so total historical
memory grows. Added three source screens, the K17 derivation, cross-index
updates, and pitfalls P174–P175. Phase 3 remains open; Phases 4–6 remain
incomplete. No originality claim is made.

## Phase 1 source-coverage follow-up — surprise-weighted history compression — 2026-12-05

Expanded the primary-source screen after locating the author's 1993
Habilitation thesis and HTML Chapter 7. The chapter's Sections 7.2 and 7.6
describe prediction-error history compression and a continuous RAAM-based
sequence representation with a next-input predictor and an update strength
based on event information. This confirms that surprise-weighted recursive
history updates are established prior art. It does not establish a Mercer
kernel, a KSKBL core, or equivalence between the complete systems.

The author-hosted Habilitation HTML says the update strength is monotone in
\(-\log P_j\), but displays \(\tau=P_j\) as an example, which is
mathematically decreasing in surprisal. The 1993 *Continuous History
Compression* paper gives \(\tau=1-P_j\), consistent with the prose. The
Habilitation equation is recorded as a source inconsistency and was not
silently repaired or relied on. Its reported RAAM experiment (delay
\(m=20\), fewer than 600 sequences; failure beyond 1,000-step delays within
\(10^6\) sequences) is attributed to that source and was not independently
reproduced. The cited Prelinger diploma thesis was not located in accessible
full text.

Updated the problem screen, prior-art index, similarity audit, phase status,
provenance, AI-use disclosure, and pitfalls P177–P178. No K18 was opened;
K0–K17 remain rejected. No code, tests, candidate, or experiment was added
or run. Phase 1 remains targeted and non-exhaustive; Phase 3 remains open;
Phases 4–6 remain incomplete. No originality claim is made.

- Sources: Schmidhuber (1993), Habilitation thesis and Chapter 7,
  <https://sferics.idsia.ch/pub/juergen/habilitation.pdf>;
  <https://people.idsia.ch/~juergen/habilitation/node107.html>;
  Schmidhuber, Mozer, and Prelinger (1993),
  <https://home.cs.colorado.edu/~mozer/Research/Selected%20Publications/reprints/SchmidhuberMozerPrelinger1993.pdf>.
- Scope: primary-source inspection and consistency audit. No source code,
  data, figures, or historical result was copied or independently reproduced.

## Phase 1 definition audit — sequence-kernel admission boundary — 2026-12-05

Cross-checked the project's `Keyless`, `Sequence`, `Kernel-Based`,
`Learning`, and core-operator definitions against the supplemental kernel
operationality gate. The existing rules already reject key-projection
deletion as a sufficient contribution: they prohibit token-addressed reads
of historical values, require a kernel to alter inference-time computation,
and require a learning objective. The supplemental gate's first item,
however, listed token kernels as a possible domain without explicitly
requiring a sequence-level construction.

Clarified the contract. A KSKBL candidate must specify a positive-definite
kernel over ordered prefixes or an explicit causal history representation.
A token kernel can be a component, but the candidate must derive its
sequence-level lift or history feature map, prove the required PSD/order
properties, and show that the lifted kernel materially affects causal state
formation, update, or readout. An arbitrary recurrent state's post-hoc Gram
kernel remains insufficient. Query-addressed retrieval of token-indexed
history still fails the project-specific Keyless test, even if its similarity
is a valid kernel.

This narrows the admission wording; it does not create a candidate or prove
novelty. The definitions and gate now agree on sequence-level scope. K0–K17
remain rejected, no K18 was opened, and no code, tests, or experiments were
added or run. Phase 1 and Phase 3 remain open; Phases 4–6 remain incomplete.

- Artifacts: `FOUNDATIONS.md`, `KERNEL_OPERATIONALITY_GATE.md`, P179,
  `PHASE_STATUS.md`, `PROVENANCE.md`, and `AI_USAGE.md`.
- Scope: internal consistency review against the supplied repository
  requirements; no external literature or implementation was used.

## Phase 1 audit — OHSVGP classification under the kernel gate — 2026-12-05

Rechecked the tightened sequence-kernel operationality gate against the
official OHSVGP source. The paper defines its GP covariance over process
inputs (time in the scalar forecasting setup), and defines time-varying
HiPPO interdomain variables as functionals of the latent process history.
Kernel cross-covariances and inducing covariances are recurrently updated
and participate in online posterior prediction. These equations support the
existing broad operational classification as direct prior art for
kernel-dependent causal history memory. The source does not define a scalar
Mercer kernel between arbitrary observed complete histories or a general
observed-prefix feature lift. That distinction narrows the claim but does
not exclude OHSVGP from the broad prior-art category or prove equivalence to
a deterministic neural KSKBL architecture.

The gate was clarified to keep kernel domain, history representation,
operational role, and model class separate. Added P180 to prevent treating
an explicit complete-history kernel as the only eligible form of adjacent
kernel-sequence prior art. K0–K17 remain rejected; no K18 was opened. No
candidate passed originality review, so no core implementation, tests, or
learning experiment were started. Phase 1 remains targeted and
non-exhaustive; Phase 3 remains open; Phases 4–6 remain incomplete. No
originality claim is made.

- Sources: Chen et al., “Recurrent Memory for Online Interdomain Gaussian
  Processes,” official arXiv v4 full text
  <https://arxiv.org/html/2502.08736v4> and official NeurIPS 2025 record
  <https://proceedings.neurips.cc/paper_files/paper/2025/hash/c402501846f9fe03e2cac015b3f0e6b1-Abstract-Conference.html>.
- Scope: primary-source equation and definition consistency review. No code,
  data, or reported experiment was copied or reproduced.

## Phase 1 source screen — adaptive kernel dictionary centers — 2026-12-05

Inspected Saide et al.'s publisher record and author-hosted full paper,
including Sections 2–4 and Eqs. 5–9. The paper adapts selected kernel
dictionary centers using the gradient of instantaneous squared prediction
error, with a pairwise coherence constraint, and integrates the update with
KRLS, KAPA, and KNLMS. This is direct component-level prior art for moving
kernel support centers in online supervised filters. It does not define a
positive-definite kernel over arbitrary ordered prefixes or a recurrent
history-state transition. Its support read and memory requirements are
therefore adjacent KSKBL concerns, not evidence of complete-model
equivalence. The feasibility constraint ranges over all center pairs;
enumerating it directly uses \(m(m-1)/2\) comparisons for \(m\) centers.
This is a derived count, not a reported timing result.

The source constrains proposals based on adaptive support points and moving
kernel bases. It is not equation-level equivalent to K8's moving-subspace
coordinate transport or K17's RKHS projection update. Added a focused prior-
art screen, indexed the source, and recorded P181. K0–K17 remain rejected;
no K18 was opened. No code, tests, or experiments were added or run. Phase 1
remains targeted and non-exhaustive; Phase 3 remains open; Phases 4–6 remain
incomplete. No originality claim is made.

- Source: Saide et al. (2015), DOI <https://doi.org/10.1002/acs.2548>;
  publisher record and author-hosted full paper are linked in
  `KERNEL_DICTIONARY_ADAPTATION_PRIOR_ART_SCREEN.md`.
- Scope: equation-level prior-art screen. Historical results were not
  reproduced and no source code or figures were copied.

## Phase 1 follow-up — Functional Wiener Filter prior art — 2026-12-05

Inspected Colburn et al.'s 2026 primary arXiv v3 HTML derivation, including
its feature-time PSD operator, MMSE pseudoinverse solution, finite-lag
difference equation, error assumptions, and complexity table; checked the
publisher metadata and DOI. The FWF is direct prior art for broad keyless
finite-history nonlinear RKHS prediction. Its read is not query-addressed;
for fixed lag sizes it retains a bounded raw tap window rather than a learned
compressed recurrent state. Its operator domain is feature-time covariance,
not one standalone Mercer function over arbitrary complete prefixes. No
equation-level equivalence to K0–K17 is claimed. The 2023 FWF precursor was
inspected only at arXiv abstract/metadata level. Added a focused screen,
cross-index updates, and P182. No candidate, code, tests, or experiments were
added or run. K0–K17 remain rejected; Phase 1 remains targeted and
non-exhaustive, Phase 3 remains open, and Phases 4–6 remain incomplete.

## Phase 1–3 candidate review — K18 discounted finite-history kernel regression — 2026-12-05

Started from the bounded-memory adaptation question raised by the
Functional Wiener Filter's stationarity and finite-lag assumptions. Derived
an explicit causal history feature map and the exponentially weighted
least-squares objective. The normal equations and recurrences were checked
for both fixed ridge and discounted ridge; only the latter gives the usual
rank-one EW-RLS inverse update. Inspected primary sources for the KRLS
Tracker, DynaPOLK, and recursive regularized RKHS learning under
nonstationarity. These sources constrain the estimator family, but do not
establish complete-model equivalence to K18.

K18 passes the project's operational kernel and Keyless checks, but adds no
distinct sequence operator, learning property, or resource-constrained
guarantee beyond standard discounted least squares. It is rejected before
implementation. No code, tests, or experiments were added or run. K0–K18
remain rejected; Phase 1 remains targeted and non-exhaustive, Phase 3 remains
open, and Phases 4–6 remain incomplete. Added P183 and cross-indexed the
derivation and source screen. Human originality review remains pending. See
`candidates/K18/DERIVATION.md` and
`NONSTATIONARY_KERNEL_ADAPTATION_PRIOR_ART_SCREEN.md`.

## Phase 1–2 direction screen — finite-dimensional LTI lag filters — 2026-12-05

Defined a bounded-state design question for fixed linear time-invariant lag
responses and independently factored the Markov-parameter Hankel matrix
through the observability and controllability operators. The rank bound
follows directly; the equality of minimal state dimension with Hankel rank
and the rational-transfer characterization are established realization
theory. Checked the scope against Ho–Kalman metadata, De Schutter's
systems-theory survey, and Liang et al.'s NeurIPS recurrent-kernel paper.

This screens out opening a candidate whose only change is a kernel label,
state Gram matrix, or coordinates for a fixed linear lag filter. It does
not classify nonlinear or input-dependent recurrences. No K19 was opened;
no candidate, code, tests, or experiments were added or run. Added P184 and
a focused prior-art screen. K0–K18 remain rejected; Phase 1 remains targeted,
Phase 3 remains open, and Phases 4–6 remain incomplete. Human review is
pending. See `RATIONAL_LAG_FILTER_PRIOR_ART_SCREEN.md`.

## Phase 1–2 follow-up — ordinary Hankel rank and nonlinear state width — 2026-12-05

Followed the explicit limitation in P184 by testing whether ordinary
word-Hankel rank can be read as a state-dimension bound for a nonlinear
sequence recurrence. For the scalar exact-integer recurrence over binary
inputs \(s_t=2s_{t-1}+x_t\) with readout \(f(w)=\exp(s_T^2)\), I formed
the submatrix indexed by prefixes with binary value \(i\) and equal-length
suffixes with value \(j\). For suffix length \(r\), appending gives
\(s(p_iq_j)=2^r i+j\); after nonzero row/column scaling the submatrix is
\(M_{ij}=\exp(2^{r+1}ij)\), a Vandermonde matrix with nonzero determinant
at every finite size. The recurrence has one state coordinate but its
ordinary word-Hankel matrix has infinite rank. It is order-sensitive; its
exact integer state can require \(T\) bits after \(T\) inputs, so this is
not a fixed-bit memory result.

Checked this scope against Arbib and Manes' generalized Hankel framework
(the 1980 SIAM abstract and 1977 author technical report), Fliess' cited
bilinear-Hankel work, Sussmann's 1976 nonlinear minimal-realization abstract,
and Kotta et al.'s 2018 publisher abstract. These sources confirm that
realization/minimality notions depend on the system class; the ordinary-rank
counterexample does not contradict generalized Hankel theory. The full 1980
SIAM paper and full nonlinear-realization papers were not available in this
pass. Added `NONLINEAR_REALIZATION_HANKEL_BOUNDARY.md` and P185 and updated
the research indexes. No K19 was opened, no candidate passed the KSKBL gate,
and no code, tests, experiments, or performance measurements were added or
run. K0–K18 remain rejected; Phase 1 and Phase 3 remain open; Phases 4–6
remain incomplete. This is not a novelty claim; human review is pending.

## Phase 4–6 follow-up — fixed-feature associative recall — 2026-12-06

Built a four-key/four-value task with 24 bijective assignments, disjoint
18/6 train/test mapping splits, and all query keys and binding orders per
assignment. The first proposed depth-three witness,
\(\sum_k S^{(3)}_{k,c,k}\), was falsified before the main run: signature
coordinates aggregate time-ordered interactions and do not encode adjacent
key-value bindings. A label-changing counterexample and the failed claim are
retained in P224 and the diagnostic record. No result was produced by that
invalid witness.

The corrected fixed-one-hot linear-readout experiment ran three paired
mapping-split/initialization seeds. Depth-three signature reached test
accuracies 0.927, 0.880, and 0.807 (mean 0.872, population SD 0.049), with
1.0 training accuracy for each split. Mean test accuracy was 0.053 for
depth-two signature, 0.058 for depth-two log-signature, 0.053 for E2 R=64,
and 0.054 for E2 R=128, near the train-fitted count-only baseline mean 0.056.
The test-label count-only oracle was 0.417, 0.417, and 0.500; depth-three
signature exceeded that oracle on all three splits. Feature widths and
trainable parameter budgets were not matched; the 24-assignment task and
three splits give limited evidence only. The prior trainable-embedding task
has a different construction, so the difference does not isolate embedding
learning. The attempted first execution stopped before training because
inference-mode features cannot feed an autograd-tracked readout; P225 records
the correction to no-gradient feature extraction. Tests verify the failed
subsequence witness and readout autograd behavior. Results and metadata are
in results/associative_recall_one_hot.json; protocol and interpretation are
in ASSOCIATIVE_RECALL_CAPACITY_DIAGNOSTIC.md.

This is an attributed application of known signature, log-signature, and
TensorSketch features to a diagnostic task. It is not an algorithm novelty,
equal-budget, runtime, or broad capability claim. K0–K18 retain their
existing rejected status; E1/E2 remain attributed adaptations. Phase 6 has
this additional finite synthetic result; generalization and equal-budget
comparisons remain open.

## Phase 4–6 follow-up — third-level signature CountSketch readout — 2026-12-06

Defined an attributed readout projection for the established depth-three
signature baseline. For a fixed one-sparse CountSketch matrix \(P_\omega\),
the projected feature keeps levels zero through two unchanged and replaces
\(S^{(3)}\) by \(P_\omega S^{(3)}\). Its inner-product kernel is PSD for each
fixed map, and \(\mathbb{E}[P_\omega^\top P_\omega]=I\) gives an unbiased
kernel estimate. These are inherited linear-sketch properties, not new
theorems. CountSketch and projected signature features are direct prior art;
the experiment tests only a task-specific readout-width tradeoff.

On the same three mapping splits, test accuracy for \(R=64,128,256,512\)
was 0.376, 0.503, 0.693, and 0.802, compared with 0.872 for the exact
depth-three readout. At \(R=512\), readout parameters fell from 4,448 to
2,496 (43.9% fewer) with a 6.9-point mean accuracy decrease. At \(R=256\),
readout parameters fell by 66.9%, with lower mean accuracy 0.693. Only three
splits were run. The prototype computes the complete dense signature before
projection, so it does not reduce recurrent state, core arithmetic, total
activation memory, or measured latency. Added an exhaustive tiny-map
unbiasedness test, E3 prior-art and candidate records, and P227. See
candidates/E3_LEVEL3_COUNTSKETCH_READOUT.md,
SIGNATURE_LEVEL3_COUNTSKETCH_PRIOR_ART_SCREEN.md, and
results/signature_level3_countsketch.json. E3 remains Potential Overlap with
no originality claim; research and equal-budget validation continue.

## Phase 6 follow-up — paired embedding-trainability ablation — 2026-12-06

Implemented a paired ablation to address P230. For each of three fresh
compositional-recall seeds, exact depth-three signature and E4 R=32 were
each trained with an initially identical trainable model and frozen
embedding copy. All four conditions used the same train/test split and the
same initial embedding within a seed. The frozen copy disabled gradients
only on the embedding table. The protocol and limitations are recorded in
`E4_PAIRED_EMBEDDING_TRAINABILITY.md`.

Mean test accuracy was 0.3151 for exact trainable, 0.3174 for exact frozen,
0.3151 for E4 trainable, and 0.3063 for E4 frozen. Mean paired
trainable-minus-frozen differences were -0.23 percentage points for exact
depth three and +0.88 points for E4 R=32; each comparison had both positive
and negative per-seed changes. Frozen embeddings had zero recorded movement.
These weak, three-seed results do not establish a general embedding effect.
They resolve the data-seed confound for this random-initialization
intervention only.

The attributed signature and TensorSketch mechanisms are unchanged. No
originality or superiority claim is made. The complete metrics, environment,
Git revision, and verified source hashes are in
`results/e4_paired_embedding_trainability.json`.

## Phase 7–8 — CPU performance and fair comparison — 2026-12-06

Rechecked the E4 core-forward benchmark record and ran a new three-seed
comparison on variable-length order classification. The comparison evaluated
the exact depth-two signature, log-signature, E2 R=4 and R=8, a 52-parameter
GRU, and a 44-parameter causal Transformer. All conditions used the same
data splits, 201 full-batch Adam epochs, and similar parameter counts. The
Transformer used a fixed sinusoidal position table; its PyTorch implementation
and dimensions are recorded in `PHASE8_FAIR_COMPARISON.md`.

Mean test accuracy was 0.9893 for the exact signature, 1.0 for log-signature,
E2 R=4, and GRU, 0.9997 for E2 R=8, and 0.5065 for the tiny Transformer.
Mean CPU batch-one classifier latency ranged from 1.44 to 2.89 ms for the
signature feature models, 0.385 ms for GRU, and 0.206 ms for the
underfitting Transformer. At batch 128, the corresponding medians were
1.64–3.55 ms, 0.766 ms, and 0.947 ms. These are narrow eager CPU results on
one Intel system; they show no KSKBL speed advantage on this task.

Persistent parameter and buffer bytes were recorded separately. Peak
activation memory, FLOPs, energy, accelerators, and Mamba were not measured.
The task is simple, three seeds are limited, parameter counts are close but
not identical, and the baselines are small controls. No general ranking or
performance-superiority claim is made. All seven Phase 8 source hashes match
the completed raw record at `results/phase8_comparative_evaluation.json`.

## CUDA correctness validation — 2026-12-06

The system has an NVIDIA GeForce RTX 5080, but the project's primary
environment uses a CPU-only PyTorch wheel. Installed the official
`torch==2.15.0+cu132` build in an isolated CUDA environment and verified CUDA
initialization, device capability 12.0, matrix multiplication, and autograd.
Added CUDA regression coverage for
signature, log-signature, selective TensorSketch, and recursive TensorSketch
cores; the tests check CPU/CUDA parity, gradients, chunking, and finite
FP16/BF16 execution. Three classifier variants are also checked for logits
and parameter-gradient parity and finite CUDA autocast execution.

The CUDA test module reported 21 passed, and the full suite reported 167
passed. The unchanged CPU-only environment reported 145 passed and 22
expected CUDA-only skips. Pyink and Mypy passed, and Pylint rated the test
module 10.00/10. This validates functional correctness on one RTX 5080 for
small inputs; it does not measure CUDA performance, full training quality,
peak memory, or cross-platform behavior. See `CUDA_VALIDATION.md` and
`tests/test_cuda_execution.py`.

## Repository transparency and documentation audit — 2026-12-06

Added `docs/INDEX.md` as the inventory for all 154 Markdown files under
`docs/` and `research/`. Added `docs/TEST_DATA_INDEX.md` for the 24 test
modules, 20 stored result JSON files, 19 synthetic experiment scripts, and all
54 validation groups. Added `research/PITFALLS_INDEX.md` with line links to all
193 numbered entries. The source log has gaps at P1–P34, P38–P44, and P197;
the index records those gaps without reconstructing entries. The 50 unique
planned outputs in the test register do not exist and remain unrun.

A Markdown link audit checked 157 files and 473 local links. It found one
math-expression false positive: the E2 CountSketch indicator was written in a
form the simple link scanner read as a Markdown link. Rewrote the same
indicator as `\mathbf{1}_{\{h_i=h_j\}}`; the mathematical expression is
unchanged. The rerun found no broken local file links.

The source distribution contains the indexes and research records. Its
extracted test suite reported 148 passed and 31 accelerator-dependent skips
on CPU. The installed wheel passed a CPU forward/backward smoke check with
finite `[2, 3]` logits and gradients. Citation metadata validated against CFF
schema 1.2.0. These checks cover packaging and local consistency; they do not
establish algorithm originality or broad performance.

## Public-content privacy and Chinese documentation — 2026-12-06

Simplified the public project README and added `README.zh-CN.md`, using
**无键序列核学习** as the Chinese project name. Removed the internal
instruction file from the current public tree and source manifest, removed
workstation paths from public documents, and normalized two result-file
source-hash keys to relative paths. The measurement values and hash strings
were not changed. The repository's earlier public Git history was not
rewritten.

A targeted credential-pattern scan found no matches. The first local source
distribution still included the ignored internal file because the generated
setuptools source list was stale. After regenerating that file, the rebuilt
archive excluded the internal instructions and included the Chinese README.
This local packaging check is not a release artifact. No Python test suite or
experiment was run. See P237 in `PITFALLS.md`.

## TG-A02 fixed-readout audit and rerun plan — 2026-12-07

The first post-result fixed-readout repetition (seeds 20261281–20261283) completed with finite metrics, but review found that its 13-dimensional projection was a plain tensor attribute. It was not included in module buffers or `state_dict`, and the result recorded zero buffer bytes. The result remains classified `FAIL` while retaining its metrics and clean-start commit/source provenance. Protocol revision 1.3 added persistent-buffer, state-dict, shape/hash/byte, fixed-readout-width, and readout-parameter invariants. The corrected fresh-seed exploratory repetition (20261291–20261293) passed all 12 conditions from clean commit `7a68ca159e308fd6fa6421aec7e8cec96e4e5a30`. Mean test accuracy for embedding widths 2/3/4/6 was 0.9935/1.0000/0.9997/0.9993; the readout remained 13 inputs and 28 trainable parameters in every condition. This is a small synthetic CPU diagnostic after protocol correction, not a confirmatory or generalization result.

TG-A05's corrected revision 1.1 sweep (seeds 20261271–20261273) passed all 12 length/seed conditions from clean commit `d0bc5a8df5bd1c3434fda2651651f33afc41a4fc`. It used 21,504 training and 6,144 test valid tokens at each length, with the finite length-8 reversal-pair capacity checked before generation; the result stores all 24 split files and their hashes. Mean held-out accuracy at lengths 8/16/32/64 was 1.0000/0.9175/0.9115/0.9479; population SD was 0.0000/0.1166/0.1252/0.0595. Latency rose with padded length on this CPU setup, but accuracy was not monotone. This post-result corrected synthetic diagnostic has three seeds and is not confirmatory or a general scaling claim. The original impossible-capacity attempt remains a separate `FAIL` record.

## Current-main regression suite — 2026-12-07

After the registered ablation runner changes, `.venv\Scripts\python.exe -m pytest -q` ran from clean `main` commit `52b13cc5aa25ef13e863a15357189dd7ab74cd3f` under Python 3.14.7 and PyTorch 2.15.0+cpu. It reported 149 passed and 31 skipped in 2.98 seconds. All 30 CUDA tests and one XPU test skipped because those devices are unavailable in this environment; they are not passes. The result stores hashes for 24 test modules and nine project Python modules, exact environment metadata, raw output, and the absence of a suite-wide random seed. See `results/test_gaps/systematic/full-suite-main-52b13cc-cpu-py314.json`.

## Mixed-precision accumulation correction — 2026-12-07

The clean CUDA rerun at `7ba40257d564485464e8d4b3f139a0273ee15ec1` reproduced the frozen BF16 failure: seeds 20261209 and 20261211 exceeded the 0.05 maximum absolute logit tolerance; all gradients were within tolerance and all trained models reached 1.000 accuracy. The correction promotes FP16/BF16 embedding outputs to FP32 before feature recurrence and evaluates the linear readout in FP32, returning FP32 logits while gradients retain parameter dtype. A CPU regression test covers both parameter dtypes. On clean commit `917773579bd20866eadd598b529d112836eb33ab`, CUDA BF16 passed all three seeds with max logit error 0.03191 (tolerance 0.05); CUDA FP16 passed all three seeds with max error 0.00344 (tolerance 0.01). All gradient tolerances and final task checks passed. These are narrow RTX 5080 results, not a device-independent precision guarantee.

Post-fix XPU BF16 and FP16 attempts at clean commit `58c81f6d128a426e81f76eb3af789077b612ca43` each exceeded the existing 90-second bound without output or metrics. They are separately recorded as `BLOCKED`; no XPU precision support is inferred. TG-C05 is therefore `BLOCKED` overall until XPU acceptance can be measured. The latest clean full-suite records after the fix report CPU 150 passed/31 skipped, CUDA 183/1, and XPU 151/30; each has an independent commit, environment, source hashes, and raw output in the artifact manifest.
