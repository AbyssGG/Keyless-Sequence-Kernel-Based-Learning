# Changelog

This file records user-facing changes to the KSKBL research software. The
repository has no tagged or published release. Version `0.0.1` is the current
package metadata version, not a statement that a public release has occurred.

## 0.0.1 (unreleased)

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
- Python 3.10, the minimum declared PyTorch version, MPS, and public package
  installation were not verified in the recorded release validation.
- No package distribution channel has been selected. No package release
  authorization, release tag, or research DOI has been issued.
