# KSKBL Systematic Build Tasks

## Goal and execution order

Complete the registered validation work in `docs/TEST_DATA_INDEX.md` and
`research/TEST_GAP_REGISTER.csv` first. Run every item that can be executed
with the authorized local environments and available devices; preserve exact
failure, timeout, skip, and unavailable conditions. Then implement and verify
the five project systems below. Do not call a task complete on the basis of
this plan or documentation alone.

The final acceptance record must link each completion claim to source code,
protocols, test output, raw experiment data, build artifacts, or policy files.
Results must state the commit, working-tree state, software/hardware, seeds,
configuration, command, measured output, and scope limits. No novelty,
performance, compatibility, or learning claim may exceed its evidence.

## Initial acceptance snapshot — 2026-12-07

This is a staged review checkpoint. The five systems are **partially
complete**, not accepted as finished. The test register has 54 groups:
10 PASS, 2 FAIL, 13 SKIP, 20 BLOCKED, and 9 NOT_RUN. The detailed evidence
and next actions are authoritative in
[`TEST_DATA_INDEX.md`](../docs/TEST_DATA_INDEX.md) and
[`TEST_GAP_REGISTER.csv`](TEST_GAP_REGISTER.csv).

| System | Current state | Evidence and remaining gate |
| --- | --- | --- |
| Algorithm and model | Partially complete | [`ALGORITHM_AND_MODEL_SYSTEM.md`](ALGORITHM_AND_MODEL_SYSTEM.md) defines admission, API, attribution, and evidence boundaries. No distinct KSKBL core is approved; TG-C04 numerical-stress and TG-C05 CUDA BF16 tolerance failures remain unresolved. |
| Testing and validation | Partially complete | Four environment suites, a clean Python 3.10 replay, and a clean current-main Python 3.14 suite (149 passed, 31 skipped) are recorded. XPU timeouts and the two correctness FAIL groups remain visible. |
| Research and experimentation | Partially complete | TG-L01–L06 and TG-A01/A03/A04 have scoped results. Initial A02 lacks a fixed readout and initial A05 exceeded finite sample capacity; both failures are retained with revised protocols pending. |
| Software engineering | Partially complete | CI, package validation, support-floor CPU suite, static checks, and docs/evidence tools exist. Wheel/sdist build and installed smoke passed from clean commit `0ad1256`; the remote workflow has not run. |
| Security and governance | Partially complete | Project policies, current-tree pattern scan, dependency audit, and an environment SBOM exist. The Black Action advisory remains disclosed with a narrow contextual exception; the SBOM is not for a release artifact and no signed provenance exists. |

Correctness-failure disposition and ablation protocols,
remote CI, and release-grade provenance are the next review gates. Hardware
that is absent from this host remains explicitly
blocked; no remote security settings or published package were changed.

## Baseline snapshot

- Project: Isvik-Team, Keyless Sequence Kernel-Based Learning.
- Baseline commit: `156ab7d` (`docs: add runtime and backend badges`).
- Active branch: `main`, per the user's direct-main instruction.
- Inventory date: 2026-12-07 (Asia/Shanghai).
- Local environment found: Python 3.14.7, PyTorch 2.15.0+cpu, pytest,
  Pyink, Mypy, and Pylint installed in `.venv`; CUDA and XPU are unavailable
  in that environment. The host may have additional device-capable
  environments, which must be discovered before marking device work blocked.
- Existing evidence: the index lists 24 test modules, 54 register groups, 19
  synthetic experiment scripts, and 20 raw result files. The previous
  2026-12-06 record reports separate CPU, CUDA, and limited XPU suites; those
  historical results do not substitute for tests against this branch.
- Initial gap-register counts: 34 Not started, 4 Unverified (timeout), 2
  Blocked, 6 Unavailable on current host, 3 Deferred, and 5 Not applicable.
- Existing mathematical and provenance records include `FOUNDATIONS.md`,
  `ORIGINALITY.md`, `PRIOR_ART.md`, `SIMILARITY_AUDIT.md`, and the candidate
  derivations. No candidate is approved as a distinct KSKBL core; K13 is an
  attributed baseline, and E1–E4 are attributed or experimental variants.
- A complete workflow currently has no `.github/workflows` configuration.
  `CONTRIBUTING.md` and `THIRD_PARTY_NOTICES.md` exist; dedicated
  `SECURITY.md`, `GOVERNANCE.md`, `CODE_OF_CONDUCT.md`, `AUTHORS.md`, and
  `RELEASE_POLICY.md` were not found at inventory time.

## Status vocabulary

Task status is `Not started`, `In progress`, `Partially complete`, `Complete`,
or `Blocked`. The test register's own status vocabulary remains authoritative
for test groups. A task is complete only when its listed acceptance evidence
exists and its scope is stated accurately.

## Phase 1 — registered tests and experiments (do first)

### P0 — correctness and reproducibility foundations

| ID | Task | Register scope | Acceptance evidence | Initial status |
| --- | --- | --- | --- | --- |
| TEST-01 | Re-run the repository suite on this branch; save raw command output, environment and Git state. Triage failures without erasing prior records. | All 24 modules; regression/integration checks | Full output; each failure is either fixed and rerun or retained with diagnosis. Accelerator skips are not passes. | Not started |
| TEST-02 | Exercise batch-size and hidden-width grids for supported cores and classifier configurations. | TG-C01, TG-C02 | Raw per-shape finite output/gradient, supported-path decision, latency and memory observations; protocol and source hashes. | Not started |
| TEST-03 | Run a bounded increasing sequence-length sweep with explicit resource limits. | TG-C03 | Per-length completion, finite output/state/gradient, runtime and memory; timeout/resource boundary preserved. | Not started |
| TEST-04 | Run predeclared magnitude, cancellation, dtype and long-horizon stress cases against an appropriate high-precision reference. | TG-C04 | Input scales and tolerances frozen before execution; errors and failing cases saved. | Not started |
| TEST-05 | Compare full-sequence and chunked outputs plus input/parameter gradients across supported cores, chunk partitions and nonzero initial states. | TG-C06 | Per-core comparisons with predeclared dtype tolerances and raw errors. | Not started |
| TEST-06 | Audit math-to-code consistency, causality, state transitions, kernel symmetry/PSD, gradients, masks, variable lengths, serialization, seeds, and exception behavior. Reconcile the index with actual tests. | Existing test modules and documented requirements | Requirement-to-test map, exact commands, actual suite results, documented uncovered paths. | In progress (existing coverage requires revalidation) |
| TEST-07 | Reconcile every test-register row with artifacts and actual environment; leave unexecuted/unavailable/deferred rows accurately labeled. | All TG-C, TG-R, TG-H, TG-P, TG-L, TG-A, TG-G, TG-D groups | Updated CSV, index, coverage and execution log with no unsupported `Verified` status. | Not started |

### P1 — device, precision, packaging and broad validation

| ID | Task | Register scope | Acceptance evidence | Initial status |
| --- | --- | --- | --- | --- |
| TEST-08 | Test mixed-precision output/gradient parity and task quality on supported CUDA/XPU paths. Test accelerator invalid inputs, masks and state validation. | TG-C05, TG-C07, TG-H05 | Device-specific protocols and raw outputs; unavailable devices remain unavailable. | Not started |
| TEST-09 | Revisit bounded XPU log-signature, E2, E4, classifier and long-sequence/mixed-precision checks; preserve earlier timeout records. | TG-H01–TG-H06 | Bounded probes with logs and device/software metadata; no timeout is called a pass or correctness failure. | Unverified (timeout) / Not started |
| TEST-10 | Measure profiler/FLOP estimates, compile behavior, fair baseline comparisons, throughput and memory. | TG-P01–TG-P15 | Frozen shapes/budgets, raw samples, synchronization and hardware metadata; distinguish blocked toolchain and unavailable baseline implementations. | Blocked / Not started |
| TEST-11 | Execute synthetic learning tasks and predeclared ablations with repeated seeds and honest uncertainty. | TG-L01–TG-L06, TG-A01–TG-A05 | Reproducible raw data, scripts, protocols, per-seed outcomes and suitable summary statistics. | Not started |
| TEST-12 | Run backend and operating-system matrix checks where the corresponding platform exists. | TG-H07–TG-H12 | Exact host/device and result; absent ROCm, MPS, Linux, macOS, discrete Intel GPU, or second NVIDIA GPU remain unavailable. | Unavailable on current host (recheck actual host inventory) |
| TEST-13 | Execute clean-commit replay after code changes and validate Python/PyTorch support-floor claims. | TG-R01; `requires-python` and dependency support | Replay artifacts identify clean commit and hashes; untested minimum versions are explicitly unverified. | Not started |
| TEST-14 | Confirm generation and deployment gaps against actual model interfaces; keep conditional items deferred/not applicable until prerequisites exist. | TG-G01–TG-G04, TG-D01–TG-D03 | Evidence-based applicability decision and prerequisite; no placeholder execution. | Deferred / Not applicable |

### P2/P3 — research backlog governed by the register

Do not expand the index indiscriminately. Complete registered baselines and
experiments only after correctness gates and protocol review. Real public-data
experiments require a named dataset, license, frozen split and fair model
budgets. Generation/deployment work remains conditional on an appropriate
model or deployment interface.

## Phase 2 — five systems (after Phase 1 evidence is reconciled)

### 1. Algorithm and Model System

| ID | Priority | Task | Acceptance evidence | Initial status |
| --- | --- | --- | --- | --- |
| ALG-01 | P0 | Maintain an explicit mathematical admission contract: causal ordered histories, operational kernel role, PSD domain, keyless constraint, learning objective, and falsifiable scope. Reconcile it with code and tests. | `FOUNDATIONS.md`, derivation links, and tests agree; no theorem is claimed without assumptions and proof/reference. | Partially complete |
| ALG-02 | P1 | Review Signature, Log-Signature, TensorSketch and other candidates by correctness, learning role, resource cost, capacity and device behavior; preserve rejected and attributed status. | Candidate decision table cites prior art and measured evidence; no inherited method is presented as original. | Partially complete |
| ALG-03 | P1 | Audit public configuration, tensor inputs/outputs, state lifecycle, streaming/chunking, masks, variable lengths, device/dtype and serialization for consistent documented contracts. | API contract tests pass; unsupported combinations raise documented errors. | Partially complete |
| ALG-04 | P1 | Publish per-mechanism time/space complexity and numerical limits based on derivation and TEST-02–TEST-05 measurements. | Complexity arguments and raw measurements are separated; scaling claims list tested shapes/devices. | Not started |
| ALG-05 | P2 | Label stable reference, attributed prototype, diagnostic and rejected candidate code and keep interfaces modular without erasing semantic differences. | Module and documentation map lists scope, attribution, limitations and maintenance status. | Partially complete |

### 2. Testing and Validation System

| ID | Priority | Task | Acceptance evidence | Initial status |
| --- | --- | --- | --- | --- |
| VAL-01 | P0 | Complete TEST-01–TEST-07 and maintain the test index, gap register and coverage record as one traceable system. | Every claim links to a test/result; each register status is justified. | In progress |
| VAL-02 | P1 | Add/repair focused tests only where the registered gaps show a real implementation defect or missing contract. | New tests enforce predeclared criteria and fail on a demonstrated regression. | Not started |
| VAL-03 | P1 | Add environment/backend/version checks without treating skips or absent devices as passes. | CI and local matrix show exact runtime versions, device availability and skip reasons. | Not started |
| VAL-04 | P1 | Standardize per-run metadata, raw output retention, source hashes and rerun linkage for tests and experiments. | Machine-readable result schema and human-readable execution report validate against actual runs. | Partially complete |

### 3. Research and Experimentation System

| ID | Priority | Task | Acceptance evidence | Initial status |
| --- | --- | --- | --- | --- |
| RES-01 | P0 | Require frozen protocols, hypotheses, metrics, stop conditions, seeds, splits and analysis before confirmatory runs. | Protocols exist before results and raw data has reproducible generators. | Partially complete |
| RES-02 | P1 | Complete TEST-11 task/ablation groups only with task-appropriate attributed baselines and comparable budgets. | Per-seed raw outcomes, uncertainty, parameter/compute budget and negative results. | Not started |
| RES-03 | P1 | Add an external public dataset only when licensing, split, preprocessing and baseline controls are documented. | Dataset provenance/license and rerunnable experiment artifacts; no synthetic result is generalized beyond scope. | Not started |
| RES-04 | P1 | Keep exploratory findings separate from confirmatory claims; preserve original and negative records. | Research log links protocols, scripts, raw data, commit and exact analysis. | Partially complete |
| RES-05 | P2 | Rebuild research reports and figures from committed raw results, then align README and whitepaper statements to measured evidence. | Re-generation command succeeds and each conclusion cites source evidence and limits. | Not started |

### 4. Software Engineering System

| ID | Priority | Task | Acceptance evidence | Initial status |
| --- | --- | --- | --- | --- |
| ENG-01 | P0 | Establish automated CI for supported CPU test, formatting, typing, scoped lint, package build and docs checks. | GitHub Actions workflow runs on pull requests with least-privilege permissions and actionable logs. | Not started |
| ENG-02 | P1 | Verify the declared Python and PyTorch support floor plus current supported versions on Windows/Linux CPU. | Matrix results from clean environments; unsupported combinations explicitly excluded or corrected. | Not started |
| ENG-03 | P1 | Build wheel and sdist from a clean commit; install outside the checkout; test archive contents and import/runtime smoke. | Reproducible build logs, hashes and installed-package test output. | Partially complete (historical dirty-tree evidence only) |
| ENG-04 | P1 | Review public API, type annotations, error messages, examples and API docs against actual implementation. | Examples execute in a clean install; static checks pass on declared source scope. | Partially complete |
| ENG-05 | P1 | Reconcile development/runtime dependencies, lock files, package metadata and supported-version claims. | Lock/build consistency and dependency audit evidence; no unnecessary runtime dependency. | Partially complete |
| ENG-06 | P2 | Define compatibility, changelog, release artifact hash and clean-source release procedures. | Maintainer procedure can be followed from a clean commit and matches package contents. | Not started |

### 5. Security and Governance System

| ID | Priority | Task | Acceptance evidence | Initial status |
| --- | --- | --- | --- | --- |
| GOV-01 | P1 | Add or update SECURITY, GOVERNANCE, CODE_OF_CONDUCT, AUTHORS, RELEASE_POLICY and existing CONTRIBUTING/notice records without duplicating established guidance. | Policies identify Isvik-Team maintainer responsibility, reporting/review routes, decision process and scope. | Not started (some source records already exist) |
| GOV-02 | P1 | Scan dependencies, secrets and licenses; generate an SBOM for distributable artifacts. | Tool/version/command and raw scan outputs; findings reviewed; third-party attributions stay intact. | Not started |
| GOV-03 | P1 | Harden CI supply-chain settings: minimal token permissions, pinned third-party Actions and auditable build inputs. | Workflow review documents exact action revisions, permissions, artifact hashes and provenance limits. | Not started |
| GOV-04 | P1 | Maintain source, research and AI-use provenance; distinguish project contribution, inherited theory and candidate originality status. | Notices and research ledger agree; no unsupported authorship, novelty or license assertion. | Partially complete |
| GOV-05 | P0 | Check repository and package contents for sensitive/private material before any public artifact workflow. | Secret scan and archive inspection; private materials excluded and no credentials emitted. | Partially complete |
| GOV-06 | P2 | Define review, release and repository-protection recommendations that do not silently change remote settings. | Local policy is explicit; any remote protection change is separately authorized and recorded. | Not started |

## Dependencies and order

1. Freeze the work branch and environment inventory; discover every installed
   CPU/CUDA/XPU environment before deciding a test is unavailable.
2. Run the existing suite and P0 correctness gaps. Fix only demonstrated
   defects, preserving failure evidence and rerunning the affected tests.
3. Run the available device, precision, platform and registered synthetic
   experiment items in priority order. Use bounded timeouts for known stalls.
4. Reconcile the CSV, test index and coverage report with the evidence.
5. Implement the five system tasks, with P0 mathematical, correctness,
   provenance and privacy gates before broader claims or release work.
6. Run CI/package/security verification on the resulting changes. Report
   every item that remains blocked, unavailable, deferred or unrun with its
   concrete dependency and next verification command.


## Progress checkpoint — 2026-12-07

The registered baseline run TG-P07–P09 is complete with scoped CPU evidence;
its three JSON records, protocol, failed-attempt retention, coverage and
provenance are linked in `docs/TEST_DATA_INDEX.md`. The initial status tables
above remain the inventory-time snapshot; current statuses are governed by
the test register and dated research log. TG-P12 and TG-A01–A04 have completed
with scoped records; TG-A02 retains two failed attempts and one passing,
post-result exploratory rerun. TG-A05 retains its infeasible first attempt and
has a passing capacity-bounded exploratory run. Both corrected ablations have
complete split/result provenance; broader host-only, blocked-device, and
non-test portions of the five systems remain under review.

TEST-01 was rerun after the registered-ablation code changes from clean
`main` commit `52b13cc5aa25ef13e863a15357189dd7ab74cd3f`: 149 passed, 31
accelerator-only skips. Its raw output and per-source/environment record are
in `results/test_gaps/systematic/full-suite-main-52b13cc-cpu-py314.*`.

After the FP32 low-precision accumulation fix, full suites passed on the
current CPU/CUDA/XPU environments (150/31, 183/1, and 151/30). CUDA FP16 and
BF16 parity each passed 3/3 seeds. TG-C05 remains BLOCKED overall because both
XPU precision runs timed out at 90 seconds; TG-C04 remains the single
registered correctness FAIL.

### Ablation evidence correction — 2026-12-07

TG-A02's first fixed-readout attempt is `FAIL`: its projection was not a registered persistent buffer, so buffer accounting was zero and serialization omitted the projection. Protocol revision 1.3 added explicit invariants; the fresh post-result exploratory run passed with fixed readout width and persistent buffer evidence. TG-A05's infeasible initial attempt remains `FAIL`; the revision 1.1 capacity-bounded run passed all registered execution checks. Both historical attempts remain in the manifest.

## Current acceptance checkpoint — 2026-12-07

All 54 registered test groups now have an evidence-backed disposition:
19 PASS, 1 FAIL, 13 SKIP and 21 BLOCKED; none is marked NOT_RUN. The four
latest full-suite records cover Python 3.10.11/PyTorch 2.2.2 CPU, Python
3.14.7/PyTorch 2.15.0 CPU, CUDA on RTX 5080 and Intel XPU. The Python 3.10
suite after the precision fix passed 150 tests and skipped 31 device-only
tests. PASS/SKIP/BLOCKED counts are scoped to each registered acceptance
criterion; this is not an all-green validation claim. See the
[`test index`](../docs/TEST_DATA_INDEX.md) and
[`coverage report`](TEST_COVERAGE.md).

| System | Current status | Evidence completed in this checkpoint | Remaining acceptance gate |
| --- | --- | --- | --- |
| Algorithm and model | Partially complete | Mathematical admission and attribution map; mechanism-specific interfaces, serialization and chunk tests; CUDA FP16/BF16 correction with regression; declared Python floor exercised. | TG-C04 remains FAIL (13/20 numerical-stress cases miss frozen tolerances). No candidate is approved as a distinct KSKBL core; XPU LogSignature/E2 and mixed-precision paths remain blocked. |
| Testing and validation | Partially complete | 54/54 groups reconciled; full suites recorded on CPU/Python 3.10, CPU/Python 3.14, CUDA and XPU; artifact manifest, evidence checker and docs checker maintained. | Resolve the correctness failure and hardware/timeouts; remote CI and untested platform/version combinations remain unverified. |
| Research and experimentation | Partially complete | Registered synthetic learning tasks, attributed baselines and A01–A05 ablations have protocols and scoped records; failed attempts and negative outcomes retained. | No public-dataset confirmation, broad generalization claim, or confirmatory KSKBL-core comparison is established. |
| Software engineering | Partially complete | Python 3.10 floor suite; static quality; clean wheel/sdist build, isolated install smoke; CI and package/docs checks are present. | GitHub Actions has not run remotely; Linux/macOS and other version/backend matrix points are unverified; no published wheel or signed build provenance. |
| Security and governance | Partially complete | Security/governance policies, notices, dependency and secret review, workflow permission/action pin review, and a local development-environment SBOM are documented. | SBOM is not for a release artifact; no signed provenance/attestation; remote branch-protection settings were not inspected or changed. |

The most important open P0 issue is TG-C04. The 13 failing stress cases
remain visible; no tolerance was relaxed. TG-C05's CUDA FP16/BF16 criteria
pass after the FP32 accumulation correction, but aggregate status stays
BLOCKED because each XPU precision attempt exceeded the 90-second bound
without metrics. TG-C01, C03, C06 and C07 also remain blocked for specific
XPU paths; their CPU/CUDA passes do not clear those gaps. The remaining
registered blocked, skipped and deferred scope is detailed row by row in the
test register.

The package check passed from clean commit
`4cb87998061b1db91dd555a6ad1ec5fda9db3d4e`; the Python 3.10.11 CPU suite
passed from clean commit `66d0c06a25777f574d15af892325becf99a32bd4`. The
latest static-quality run passed from the same source commit and records that
test evidence files made the worktree dirty at its start. These results do
not imply a remote CI run or a release build/signature.
