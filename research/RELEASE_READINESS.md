# Release readiness

## Decision

The Python package is usable as a small research prototype. It is not an
originality-approved KSKBL architecture, a general sequence-generation model,
or a stable public release. The current candidate gate admits no distinct
KSKBL core. The usable classifier applies established truncated-signature
features; log-signature and TensorSketch variants are attributed research
prototypes.

No public GitHub Release or package-index upload was made during this review.
The current branch is `codex/phase8-comparison` at commit `cc9be56`, and no
version tag exists.

## Package smoke result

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

## Public-release blockers and preparation

| Item | Current state | Action before public release |
| --- | --- | --- |
| Software license | No `LICENSE` file and no license field in package metadata | The project owner must select and authorize a license. Do not choose one on the owner's behalf. |
| Release authorization | No formal release has been issued | The project owner must authorize the specific public release action. |
| Release target | The package wheel builds locally; no public package upload exists | Choose GitHub source release, Python package index, or both. |
| Citation metadata | No `CITATION.cff` file | Add versioned citation metadata after the release identity and author information are confirmed. |
| Release notes | No `CHANGELOG.md` file | Prepare notes that list included prototypes, attribution, known limits, and the exact test status. |
| Contribution guidance | No `CONTRIBUTING.md` file | Add contribution and research-provenance guidance if external contributions are accepted. |
| Automated release build | No `.github` workflow is present | Add a build/check workflow only after the release channel and credential model are selected. |
| Research validation | Full available suites have recorded results; additional tests remain open | A clearly labeled experimental release can state the remaining backlog. Do not call it stable or publication-ready. |

The repository governance in `AGENTS.md` prohibits a formal Release without
project-lead authorization and prohibits selecting or changing the license
without confirmation. The current request prioritizes release preparation;
the missing license choice remains a decision for the project owner.

## Suggested release sequence

1. Confirm whether the intended target is a GitHub source release, a package
   index release, or both.
2. Select and authorize the software license. Add the license text and
   package metadata only after that decision.
3. Add citation and change records. Preserve the attribution and originality
   status above.
4. Build the wheel from a clean, recorded commit and verify its metadata,
   installed import, and smoke behavior.
5. Publish only the explicitly authorized artifact. Keep the release notes
   scoped to the tested prototype and link the validation backlog.
