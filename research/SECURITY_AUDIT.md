# Security and supply-chain audit

## Scope and result

This local audit was run on 2026-12-07 from the Windows Python 3.14.7 CPU
development/test environment with PyTorch 2.15.0. The latest source scan covered 481
tracked and non-ignored new files. It found no matches for the selected
high-confidence credential patterns. It does not scan historical Git objects,
unreachable commits, or private repositories and is not a general DLP scan.

The dependency audit retains one raw advisory for Black 26.5.1,
CVE-2026-114134, with a listed fix version of 26.10.1. The advisory concerns
Black's bundled GitHub Action when `use_pyproject=true`. The repository
workflow invokes Pyink and does not configure the `psf/black` action. Pyink
pins the Black package version, so the finding is documented as a narrow
contextual exception for this repository's current use. The finding remains
visible in the machine record; it was not deleted or presented as a clean
upstream audit. See the [GitHub advisory](https://github.com/advisories/GHSA-cg8m-r9f2-5wm2).

The earlier audit also identified vulnerable `filelock` and `setuptools`
versions in the local environment. The CPU lock and local environment now
use `filelock` 4.3.3 and `setuptools` 84.2.1. `pip check` reports no broken
requirements. The raw earlier failure and the remediation run are preserved
alongside the [latest audit record](../results/test_gaps/security-inventory-review-checkpoint.json).

## SBOM

The reproducible CycloneDX 1.6 inventory contains 81 components, including
the KSKBL root component; every component has declared license metadata. Its
SHA-256 is
`cc16c9130d4d5139b84f3680f7f69339e9cbcfc19bf825d70cea9005d94ede32`.
The SBOM describes the local Python 3.14 CPU development/test environment,
not a distributable wheel or release artifact:

- [SBOM](sbom/kskbl-python314-cpu-dev-test-checkpoint.cdx.json)
- [Latest audit JSON](../results/test_gaps/security-inventory-review-checkpoint.json)
- [Latest raw output](../results/test_gaps/security-inventory-review-checkpoint.txt)
- [Initial audit failure](../results/test_gaps/security-inventory-local.json)
- [Remediation audit](../results/test_gaps/security-inventory-remediation.json)

The earlier `sbom/requirements-cpu.cdx.json` is retained as an initial
diagnostic inventory; the checkpoint SBOM supersedes it because it includes
the full test environment and records license metadata for every component.

## Package and workflow checks

The latest clean-commit package check built a wheel and source archive, inspected
archive names, installed the wheel into a target directory outside the
checkout, and ran a finite forward/backward classifier smoke test. The record
is [`package-build-main-4cb8799.json`](../results/test_gaps/systematic/package-build-main-4cb8799.json);
it identifies clean commit `4cb87998061b1db91dd555a6ad1ec5fda9db3d4e` and
includes both artifact hashes. Earlier dirty builds and the first checker
failure are retained at
[`package-build-review.json`](../results/test_gaps/package-build-review.json).
This local build is not a signed or published release artifact.

The CI workflow uses read-only repository permissions and pins its two
third-party Actions to full commit SHAs. No GitHub Actions run has yet
validated the workflow remotely. No artifact attestation or signature has
been generated, no package was published, and no remote repository security
setting was changed.

## Reproduction

From the repository root in the documented Python environment:

```shell
python -m benchmarks.validate_security_inventory --output-prefix results/test_gaps/security-inventory-review-checkpoint --sbom research/sbom/kskbl-python314-cpu-dev-test-checkpoint.cdx.json
python -m benchmarks.validate_package_build --output-prefix results/test_gaps/reproducibility/package-build-clean-commit
```

The records contain the exact commands, commit, dirty-tree state, environment,
source hashes, raw outputs, artifact hashes, and scope limits.
