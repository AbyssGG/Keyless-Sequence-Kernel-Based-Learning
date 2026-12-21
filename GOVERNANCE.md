# Project governance

## Maintainer and decision authority

Isvik-Team maintains the KSKBL public repository. The project lead and
repository administrators make final decisions about scope, releases,
security response, and repository settings. A Git commit author or an AI tool
does not by itself establish project authority or authorship.

Changes are proposed through GitHub pull requests. A maintainer reviews code,
tests, provenance, documentation, and scientific claims before merge. For a
small project with one available maintainer, review may be self-review; the
commit and evidence remain public so future contributors can audit it. No
remote branch-protection or repository setting is asserted by this file.

## Research decisions

Algorithm admission, originality, prior-art similarity, implementation
correctness, learning evidence, and release readiness are separate decisions.
Research claims must link to derivations, cited sources, raw experiments, or
tests and state their assumptions. Established algorithms may be adapted and
used with attribution; they must not be represented as original. Failures,
rejected candidates, and negative results are retained. Changes to a
candidate's status require new evidence and an updated review record.

Confirmatory experiments require a dated protocol containing the hypothesis,
primary metrics, data split, seed plan, training/search budget, stopping rule,
and analysis before test outcomes are inspected. Exploratory results are
labelled as such. Data, source code, third-party software, and AI assistance
retain their respective provenance and license records.

## Contributions and conduct

Contributors follow [`CONTRIBUTING.md`](CONTRIBUTING.md) and
[`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md). Maintainers may request tests,
citations, provenance changes, or a narrower claim before accepting work.
Disagreements should be resolved in the pull request or an issue with a
written rationale. A maintainer's decision may be revisited when new evidence
is supplied.

## Changes to this policy

Policy changes should be submitted as reviewed pull requests. Any release or
repository-protection setting that needs GitHub owner privileges is an
operational follow-up; this document does not change remote settings.
