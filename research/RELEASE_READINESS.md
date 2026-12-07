# Release readiness

## Current release status — 2026-12-07

GitHub published `v0.0.1` as a pre-release source snapshot from commit
`7ea3c5dafeeaf6cf90a141b269dec8e5baeabfab` on 2026-12-06. The matching
Zenodo software record is [10.5281/zenodo.24899866](https://doi.org/10.5281/zenodo.24899866);
the concept DOI is [10.5281/zenodo.24899865](https://doi.org/10.5281/zenodo.24899865).
The Zenodo record was created manually from the GitHub tag's source archive
after automatic archiving returned `Citation metadata load failed`. The
record is public, identifies Isvik-Team, and uses the MIT license. First-party
software source in the current repository remains licensed under Apache-2.0
OR MIT. First-party documentation is additionally offered under CC BY 4.0;
first-party research data is dedicated under CC0 1.0. See
[`docs/LICENSE.md`](../docs/LICENSE.md) and [`DATA_LICENSE.md`](../DATA_LICENSE.md).
These later terms do not change the v0.0.1 archive. The release contains
source archives only; no wheel, Python package-index upload, or model weights
were published.

Isvik-Team treats KSKBL as a project-level research-framing contribution: it
organizes a sustained investigation around causal sequence learning,
kernel-based history organization, and a no-query-addressed-retrieval
constraint, with explicit mathematical screening, attribution, reproducible
records, and retained negative results. This project-level contribution is
distinct from an algorithm-level novelty claim. No candidate has passed
review as a distinct KSKBL core, and the project does not claim global
priority for the framing.

The published tag and Zenodo archive are immutable source snapshots. This
branch updates the supporting publication records after that snapshot; the
`v0.0.1` archive itself is not rewritten.

## Systematic validation checkpoint — 2026-12-07

Four earlier suites were rerun at commit `402949da3cd1552812035939f8277b6157f8d644`
with a dirty worktree. After the FP32 mixed-precision accumulation fix, clean
main CPU/CUDA/XPU suites passed (150/31, 183/1, and 151/30 respectively); see
the per-commit records in [`TEST_DATA_INDEX.md`](../docs/TEST_DATA_INDEX.md).
TG-C04's 13/20 numerical-stress tolerance misses remain a failure. CUDA C05
FP16/BF16 now passes its three-seed parity criteria, while both XPU precision
attempts timed out at 90 seconds and remain blocked. XPU LogSignature/E2 and
several accelerator paths also remain blocked by bounded timeouts.

The latest local wheel/sdist build and installed-wheel forward/backward smoke
passed from clean commit `4cb87998061b1db91dd555a6ad1ec5fda9db3d4e`, with
hashes in
[`package-build-main-4cb8799.json`](../results/test_gaps/systematic/package-build-main-4cb8799.json).
Pyink, Mypy, Pylint, compileall, and `pip check` passed in the local static
quality record. The dependency/secret audit and development-environment SBOM
are detailed in [`SECURITY_AUDIT.md`](SECURITY_AUDIT.md).

This is a review checkpoint, not a clean release candidate. TG-C04 remains a
correctness failure, XPU acceptance paths remain blocked, and remote CI has
not run. Registered learning tasks and ablations completed with scoped
results, while public-dataset confirmation and release-grade provenance remain
open. No release was published from this worktree.

## Decision

The Python package is usable as a small research prototype. The GitHub
pre-release and Zenodo archive make the source snapshot citable; they do not
make the software a stable public release, a general sequence-generation
model, or an originality-approved KSKBL architecture. The usable classifier
applies established truncated-signature features; log-signature and
TensorSketch variants are attributed research prototypes.

The initial readiness review recorded below was conducted before the GitHub
release and tag were created. Its branch, tag, and publication status are
historical facts for that review point. The validation below remains a record
of the tested environments and does not imply that every check ran against
the exact archived tag.

## Pre-release validation — 2026-12-06

Validation used three separate Windows environments, all on Python 3.14.7:
CPU with PyTorch 2.15.0+cpu, CUDA with PyTorch 2.15.0+cu132 on an NVIDIA
GeForce RTX 5080, and Intel XPU with PyTorch 2.15.0+xpu on Intel Graphics.
The installed CUDA driver reports UMD 13.5; the local CUDA compiler is 13.3;
the PyTorch CUDA runtime is 13.2. MPS was unavailable.

| Check | Result |
| --- | --- |
| Full repository test suite, CPU | 148 passed, 31 skipped; accelerator-only tests require CUDA or XPU. |
| Full repository test suite, CUDA | 181 passed, 1 skipped; the skipped test requires Intel XPU. |
| Full repository test suite, Intel XPU | 149 passed, 30 skipped; skipped tests require CUDA. |
| Full suite from the built source distribution, CPU | 148 passed, 31 skipped. |
| Pyink | 56 files unchanged. |
| Mypy | Passed for all 8 `kskbl` source files. |
| Pylint on `kskbl`, `tests`, and `benchmarks` | 10.00/10, exit 0. |
| Pylint on the entire repository | 9.85/10, exit 8, with 62 `R0801` duplicate-code findings in synthetic experiment scripts. |
| Dependency consistency | `pip check` reported no broken requirements. |
| Wheel build and isolated install | Passed; installed imports resolved from the target directory outside the source tree. |
| Installed classifier smoke | Signature, log-signature, and selective TensorSketch classifiers produced finite `[2, 3]` logits and finite gradients. |
| Installed wheel on CUDA | All three classifiers passed finite forward/backward checks on the RTX 5080. |
| Installed wheel on Intel XPU | Focused source test passed. The wheel smoke created and moved the classifier and input to XPU, then stalled in forward for 60 seconds; an instrumented rerun confirmed no return within a further 30-second bound. It remains unverified. |
| Source distribution build, test, and wheel conversion | Passed; `MANIFEST.in` includes experiment, candidate-diagnostic, and test helper sources needed by the suite. The wheel rebuilt from the sdist also installed and passed all three classifier smokes. |

The artifacts from this full-suite validation are `kskbl_research-0.0.1-py3-none-any.whl`
(18,766 bytes, SHA-256
`4895cb54c124642684df502032817cc8a701e919b3df64561b877dbde1c0304b`) and
`kskbl_research-0.0.1.tar.gz` (95,127 bytes, SHA-256
`932f4bccfb5d3e8509e2922fc7670d590b4262331a7f228aae222e612e2f839d`). They
were generated under the ignored `build/release-validation/final-artifacts/`
directory before the release-documentation update below. The source
distribution test exposed missing helpers on its first attempt; `MANIFEST.in`
corrected the package contents, and the final source distribution test then
passed. The full-repository Pylint findings remain visible and were not
suppressed.

These results cover CPU, CUDA, Intel XPU source-tree tests, and packaging.
The installed-wheel XPU smoke remains unverified. The runs do not verify
Python 3.10, the minimum declared PyTorch version, MPS, a public
package-index upload, or broad model quality.

## Release-materials rebuild — 2026-12-06

After adding the changelog, contribution guide, and draft citation metadata,
the wheel and source distribution were rebuilt into the ignored
`build/release-validation/release-materials/` directory. These artifacts came
from the dirty, untagged worktree at the commit recorded above. They are
validation outputs, not release artifacts.

| Check | Result |
| --- | --- |
| Citation metadata | `cffconvert` 2.0.0 validated `CITATION.cff` against Citation File Format schema 1.2.0. |
| Source distribution contents | The historical local archive contains release files, project docs, research Markdown/JSON/CSV records, result JSON/CSV files, experiments, candidate sources, and the test package. |
| Full suite from rebuilt source distribution | 148 passed, 31 skipped on CPU. |
| Rebuilt wheel installed outside the source tree | CPU forward/backward smoke passed; output shape `[2, 3]`, with finite logits and gradients. |

That historical archive was built before internal instructions moved to a
private repository and must not be distributed. The source manifest now
excludes those instructions from future archives.

## Privacy packaging check — 2026-12-06

Rebuilt the source distribution after removing the explicit internal-file
entry from `MANIFEST.in` and regenerating the ignored setuptools source list.
The archive omits the internal instructions and includes `README.zh-CN.md`.
This was a local packaging check from an uncommitted worktree, not a release
artifact. The Python test suite was not run.

The rebuilt wheel was smoke-tested on CPU only. The CUDA installed-wheel
results above apply to the earlier wheel hash; the package Python source did
not change in this documentation update. The rebuilt XPU wheel path remains
unverified.

The rebuilt archives are local validation outputs in
`build/release-validation/release-materials/`. Their checksums must be
recomputed from the exact clean release commit; these dirty-worktree artifacts
are not suitable for publication.

## Earlier package smoke result

Built `kskbl-research` version `0.0.1` as a pure-Python wheel and installed
that wheel into a temporary target directory outside the repository. From a
working directory outside the source tree, the installed package imported and
ran a small CPU forward/backward step.

| Field | Result |
| --- | --- |
| Python | 3.14.7 |
| PyTorch | 2.15.0+cpu |
| Wheel | `kskbl_research-0.0.1-py3-none-any.whl` |
| Wheel size | 18,766 bytes |
| Wheel SHA-256 | `d42333d9688a1d8fd57c495659d62375b9bf14ae42e569f2ad279d1e68ddc751` |
| Import source | Installed wheel under a temporary target directory |
| Example output | Logits shape `[2, 3]` |
| Example model size | 404 trainable parameters |
| Loss and gradients | Finite |

The example used a batch of two padded token sequences, embedding width 8,
signature depth 2, and three output classes. This smoke result verifies basic
package use. It does not verify the declared minimum PyTorch version, other
Python versions, a public package-index installation, or broad model quality.
The wheel was built with `--no-deps`; PyTorch was already available in the
validation environment.

## Research and claim limits

- No candidate has passed originality review as a distinct KSKBL core.
- K0–K18 retain their recorded rejected status. K13 is an attributed
  truncated-signature baseline; E1–E4 remain attributed or experimental
  variants with their existing overlap statuses.
- The small classifier can run and learn the tested synthetic order task, but
  current results do not show a speed advantage over the small GRU.
- The 54-group open validation backlog is in `TEST_GAP_REGISTER.csv`.
- The README and any release notes must describe this package as an
  experimental, attributed research prototype. Do not claim a novel KSKBL
  core, broad capability, or performance leadership.

## Research, test, and data indexes

[`docs/INDEX.md`](../docs/INDEX.md) inventories all 154 Markdown documents
under `docs/` and `research/` and points readers to the main research records.
[`docs/TEST_DATA_INDEX.md`](../docs/TEST_DATA_INDEX.md) lists all 24 test
modules, 20 stored result JSON files, 19 synthetic experiment scripts, and all
54 validation groups with current status and planned output path.
[`research/PITFALLS_INDEX.md`](PITFALLS_INDEX.md) links all 195 unique numbered
entries in `PITFALLS.md`. The log's numbering gaps are listed without
reconstructing missing entries.

The test register names 50 distinct future output paths under
`results/test_gaps/`; none exists in the current repository. These are
unexecuted validation items, not missing measurements that can be inferred.
The checked-in `results/*.json` files are preserved experiment records; most
state that their source worktree was dirty. Inspect each record's metadata
before reusing its values.

## Documentation archive verification — 2026-12-06

Rebuilt the wheel and source distribution after adding these indexes. The
source archive contained 282 members, including `docs/INDEX.md`,
`docs/TEST_DATA_INDEX.md`, `research/PITFALLS_INDEX.md`, the full pitfalls
record, all research Markdown/JSON/CSV records, all 20 result JSON files, and
the test package. The full suite from the extracted archive reported 148
passed and 31 skipped on CPU. The rebuilt wheel installed outside the source
tree and passed a CPU forward/backward smoke check with finite logits and
gradients and output shape `[2, 3]`.

These are dirty-worktree validation artifacts under
`build/release-validation/public-records/`, not tagged release files. The
rebuilt wheel was not rerun on CUDA or XPU; the earlier CUDA wheel results do
not transfer automatically to this wheel artifact. The XPU installed-wheel
forward path remains unverified.

## Remaining gaps for a stable release or package distribution

| Area | Current state | Next action when required |
| --- | --- | --- |
| Algorithm status | The project-level research framing is documented. No candidate has passed review as a distinct core; K0–K18 retain their recorded dispositions, and E1–E4 remain attributed or experimental. | Continue prior-art research and mathematical review before making any core-algorithm novelty claim. |
| Python distribution | GitHub and Zenodo provide source archives only. No wheel or source distribution is attached to the GitHub release, and no package-index upload exists. Previously tested package artifacts came from dirty worktrees. | If a package release is wanted, build from a clean reviewed commit, inspect the archive, validate metadata, install it outside the source tree, and record fresh hashes and smoke results. |
| Citation and archive | `CITATION.cff`, README, and release notes now identify the version DOI. Zenodo's GitHub integration failed with `Citation metadata load failed`; the public record was created manually and uses MIT. | For later versions, verify the Zenodo record and file set directly; do not infer success from an enabled integration setting. |
| Minimum-version and device matrix | Python 3.14.7 and PyTorch 2.15.0 were tested. Python 3.10, PyTorch 2.2, and MPS remain untested. XPU verification is limited to the truncated-signature core. | Test the advertised support floor and intended devices, or keep the support statement limited to verified paths. |
| Installed-wheel XPU path | The classifier forward call did not return within bounded waits; no correctness result was produced. | Diagnose and rerun the isolated installed-wheel path before claiming XPU package support. |
| Automated build | No `.github` build workflow is recorded. | Add and verify a build/check workflow if repeatable package releases are planned. |
| Repository-wide lint | Targeted Pylint passed; the full-repository run exited 8 with 62 `R0801` duplicate-code findings in synthetic experiment scripts. | Review repeated experiment code or record a scoped, justified policy before advertising a clean repository-wide lint result. |
| Learning and comparison evidence | Evidence is limited to small synthetic tasks. The tested feature classifiers were slower than the compact GRU on the order task. No measured FLOPs, energy, `torch.compile` results, or Mamba-family comparison are recorded. | Run task-appropriate, compute-matched and fairly tuned comparisons before making broad capability or performance claims. |
| Open validation backlog | `TEST_GAP_REGISTER.csv` contains 54 open validation groups; 50 named future result paths are absent. These are unrun items. | Select and execute high-priority groups; preserve each result with environment, seed, commit, and source hashes. |

## Historical readiness checkpoint — 2026-12-06

At this checkpoint, no package upload, release tag, or DOI had yet been
issued. The project owner had selected Apache-2.0 OR MIT for first-party
material in the public source tree. The subsequent v0.0.1 publication is
recorded at the top of this document and in `research/PROVENANCE.md`.

## Suggested sequence for a future package release

1. Choose whether to publish a wheel, source distribution, or both.
2. Build from a clean, reviewed commit and verify that the archive excludes
   private instructions and unrelated third-party material.
3. Validate package metadata and test installation from outside the source
   tree on the advertised Python and PyTorch support floor.
4. Run the relevant CPU and accelerator checks; label incomplete device paths
   as unverified.
5. Review the new version's citation metadata, change record, artifact
   hashes, and release notes before publication.
