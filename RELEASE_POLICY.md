# Release policy

## Release scope

The existing `v0.0.1` tag and Zenodo record are immutable historical source
snapshots. This policy governs future releases. The project is currently an
experimental research package; no release may describe an unadmitted
candidate as an originality-approved core or claim broad learning,
performance, device, or compatibility properties beyond their evidence.

## Candidate release gates

Before creating a versioned source or binary release, the maintainer records:

1. The exact clean Git commit and version, with the worktree clean.
2. Full CPU suite and applicable support-floor checks, plus any device tests
   advertised for that release. Skips, failures, blocked items, and unrun
   paths remain visible.
3. Wheel and source-distribution build logs, archive-content review, and
   SHA-256 hashes. The wheel must install and pass a smoke test outside the
   checkout.
4. Dependency audit output, license review, and a CycloneDX SBOM tied to the
   exact build environment or release dependency lock. The SBOM must state
   which environment it describes.
5. Source and research attribution review, changelog, documentation, and
   citation metadata.
6. A provenance record identifying the source commit and build command. A
   cryptographic attestation or signature is claimed only if actually
   generated and verifiable.

## Versioning and compatibility

Before `1.0.0`, minor releases may include API changes; such changes must be
called out in the changelog. After `1.0.0`, use semantic versioning for the
public Python API: breaking changes increment the major version, compatible
features increment the minor version, and compatible fixes increment the
patch version. Experimental research modules may change more freely than the
documented `kskbl` package API, but the release notes must say so.

The project does not promise stable serialization of live stream state,
cross-device bitwise identity, or support for untested Python/PyTorch
combinations. The declared package metadata is not a substitute for the
validation matrix. Current verified floor evidence is linked from the test
index.

## Build and publication controls

Build from a clean checkout at an immutable commit. Keep the exact artifact
hashes and SBOM with the release record. Review the wheel and source archive
for private files and unexpected dependencies before publication. Release
credentials, PyPI publishing, GitHub release creation, tag movement, and
remote protection settings are outside the test CI workflow. No package is
published by CI. A maintainer must perform any future publication explicitly
and record the resulting URLs and hashes.

If a published artifact is withdrawn or corrected, retain the old tag and
record, publish a corrected version rather than rewriting history, and link
the security or release advisory where applicable.
