# Changelog

This file records user-facing changes to the KSKBL software and research
repository.

## Unreleased

- Offer first-party software under MITNC-1.0 or the Isvik-Team No Claude
  License 1.0. Preserve prior license texts and the separate CC BY 4.0
  documentation option.

- Added CC BY 4.0 for first-party documentation. Removed the separate
  research-data dedication and its notices from the current tree. Previously
  released data remains subject to the terms in effect at release.
  First-party software source at that point remained Apache-2.0 OR MIT. The v0.0.1 Zenodo
  archive is unchanged.

## 0.0.1 (2026-12-06)

Published as a GitHub pre-release source snapshot. The version-specific Zenodo
record is [10.5281/zenodo.24899866](https://doi.org/10.5281/zenodo.24899866).
The Zenodo record was created manually after GitHub's automatic archival
failed to load citation metadata.

### Included research software

- Experimental sequence-classification prototypes based on established
  truncated-signature features, with attributed log-signature and selective
  TensorSketch variants.
- Research records for rejected K0–K18 candidates and attributed or
  experimental E1–E4 variants. No candidate has passed originality review as
  a distinct KSKBL core.
- Searchable indexes for research documents, test modules, experiment records,
  the 54-group open-test register, and all numbered pitfalls.
- Public research whitepaper with the current mathematical scope, attributed
  prototype architecture, measured results, hardware coverage, limitations,
  and links to the underlying research records.
- First-party material in the current public source tree is dual-licensed
  under Apache-2.0 OR MIT; package and citation metadata list both options.
- CPU, CUDA, and Intel XPU validation records, with the tested device and
  unresolved-path boundaries documented in
  [`research/RELEASE_READINESS.md`](research/RELEASE_READINESS.md).
- A project-level research-framing contribution that defines the KSKBL
  investigation and its audit process. This does not claim a globally first
  research question or an originality-approved core algorithm.

### Validation snapshot

The 2026-12-06 validation used Windows, Python 3.14.7, and PyTorch 2.15.0.
The full suite reported 148 passed and 31 skipped on CPU, 181 passed and 1
skipped on CUDA, and 149 passed and 30 skipped on Intel XPU. The installed
wheel classifier smoke passed on CPU and CUDA. The installed-wheel XPU forward
path stalled and remains unverified. The repository-wide Pylint run reported
62 duplicate-code findings in synthetic experiment scripts; targeted checks
for `kskbl`, `tests`, and `benchmarks` passed. See the release-readiness record
for full conditions, artifact hashes, and limitations.

### Release limitations

- The package is an experimental, attributed research prototype, not a stable
  release or an originality-approved KSKBL architecture.
- The GitHub pre-release and Zenodo record contain source files; no wheel,
  source distribution, or model weights are attached to the GitHub release.
- Python 3.10, the minimum declared PyTorch version, MPS, and public package
  installation were not verified in the recorded release validation.
- No Python package-index distribution has been made.
