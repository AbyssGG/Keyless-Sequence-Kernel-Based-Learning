# Security policy

## Supported scope

The current `0.0.1` package is an experimental research snapshot. Security
reports about the current source branch, package build scripts, or workflows
are in scope. Third-party dependency vulnerabilities should identify the
affected package and version where possible.

## Reporting a vulnerability

Use GitHub's private vulnerability reporting for this repository when it is
available: [Report a vulnerability](https://github.com/AbyssGG/Keyless-Sequence-Kernel-Based-Learning/security/advisories/new).
Do not publish exploit details, credentials, personal data, or a weaponized
proof of concept in a public issue. If private reporting is disabled, open a
public issue asking Isvik-Team for a private reporting route without including
sensitive details.

Include the affected commit or release, environment, reproduction steps,
impact, and any suggested mitigation that can safely be shared. The maintainer
will acknowledge a report and coordinate validation, remediation, and
disclosure timing. Acknowledgement and remediation times are targets based on
maintainer availability, not a guaranteed service-level agreement. Do not
access, modify, or disclose another person's data while investigating.

## Handling

Isvik-Team is responsible for triage. The maintainer will preserve the report,
reproduce it in a bounded environment, assess affected versions and severity,
prepare a fix or mitigation, and coordinate a public advisory after users have
a reasonable opportunity to update. A report that is not reproducible or is
outside this repository's control will be documented with its disposition.

Dependency, license, and secret scans are part of maintenance. CI uses
read-only repository permissions and pinned Actions; it does not publish
packages or access release credentials. See [`RELEASE_POLICY.md`](RELEASE_POLICY.md)
for package and source-integrity handling.
