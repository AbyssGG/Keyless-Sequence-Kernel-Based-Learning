# Release readiness

## Decision

The Python package is usable as a small research prototype. It is not an
originality-approved KSKBL architecture, a general sequence-generation model,
or a stable public release. The current candidate gate admits no distinct
KSKBL core. The usable classifier applies established truncated-signature
features; log-signature and TensorSketch variants are attributed research
prototypes.

No public GitHub Release or package-index upload was made during this review.
The current branch is `codex/phase8-comparison` at commit
`7bd677ba6ac1ae58751ee391ba19bc01bb43f1a6`; no version tag exists. The
validation below used a dirty worktree and is not a release build from a
clean tagged commit.

## Latest release validation — 2026-12-06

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
[`research/PITFALLS_INDEX.md`](PITFALLS_INDEX.md) links all 193 unique numbered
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

## Public-release blockers and preparation

| Item | Current state | Action before public release |
| --- | --- | --- |
| Software license | The source archive and wheel built locally with Python 3.14.7 and setuptools 78.1.0 include both license texts; the wheel declares `Apache-2.0 OR MIT`. The source archive includes the whitepaper, and neither artifact contains `AGENTS.md`. `CITATION.cff` lists both SPDX identifiers. | Rebuild and verify the exact source archive and wheel from the clean, reviewed release commit. Third-party, private, and earlier-snapshot materials remain outside this grant. |
| Release authorization | No formal release has been issued | The project owner must authorize the specific public release action. |
| Release target | The package wheel builds locally; no public package upload exists | Choose GitHub source release, Python package index, or both. |
| Citation metadata | A draft `CITATION.cff` now records the project entity, repository, and package metadata version `0.0.1`; it has no release date or DOI. | The project owner must confirm the author list and final version before creating a tag or public release. |
| Release notes | `CHANGELOG.md` records the unpublished package state, attributed prototypes, the 2026-12-06 validation snapshot, and known limits. | Review the notes against the exact clean commit and artifact before any release. |
| Contribution guidance | `CONTRIBUTING.md` documents research provenance, code standards, local checks, and contribution terms under Apache-2.0 OR MIT. No separate contributor license agreement is used. | Review the contribution terms as part of the exact release commit. |
| Clean release artifact | All recorded artifacts were built from a dirty, untagged worktree. | Build and verify the exact wheel and source archive from the clean, reviewed release commit. |
| Minimum-version and device matrix | Python 3.14.7 and PyTorch 2.15.0 were tested; the rebuilt wheel had a CPU smoke test. Python 3.10, PyTorch 2.2, MPS, and the rebuilt wheel on XPU remain untested. | Test the advertised support floor and intended release devices, or document those limits in the release announcement. |
| Automated release build | No `.github` workflow is present | Add a build/check workflow only after the release channel and credential model are selected. |
| Research validation | Full available suites have recorded results; additional tests remain open | A clearly labeled experimental release can state the remaining backlog. Do not call it stable or publication-ready. |

The project owner selected Apache-2.0 OR MIT for first-party material in the
current public source tree. This license selection does not authorize a package
upload, tagged release, or research DOI; each remains pending.

## Suggested release sequence

1. Confirm whether the intended target is a GitHub source release, a package
   index release, or both.
2. Verify the two license texts and their inclusion in the clean source archive
   and wheel.
3. Confirm the author list, review the citation and change records, and
   preserve the attribution and originality status above.
4. Build the wheel from a clean, recorded commit and verify its metadata,
   installed import, and smoke behavior.
5. Publish only the explicitly authorized artifact. Keep the release notes
   scoped to the tested prototype and link the validation backlog.
