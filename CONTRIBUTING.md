# Contributing to KSKBL

KSKBL is an experimental research repository. No candidate has passed
originality review as a distinct KSKBL core. Contributions must preserve
research provenance and distinguish established methods from project-specific
work.

## Before contributing

First-party software source contributions are distributed under Apache-2.0 OR
MIT. First-party documentation contributions follow
[`docs/LICENSE.md`](docs/LICENSE.md), including CC BY 4.0. First-party research
data contributions follow [`DATA_LICENSE.md`](DATA_LICENSE.md) and may be
dedicated under CC0 1.0. By submitting data, you confirm that you have the
authority to make that dedication. CC0 cannot be withdrawn for released data.
No separate contributor license agreement is currently used. Third-party
material must retain its own license and attribution; see
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

Review the current research status and public contribution requirements
before proposing algorithm changes:

- [`research/ORIGINALITY.md`](research/ORIGINALITY.md)
- [`research/PRIOR_ART.md`](research/PRIOR_ART.md)
- [`research/SIMILARITY_AUDIT.md`](research/SIMILARITY_AUDIT.md)
- [`research/PITFALLS.md`](research/PITFALLS.md)
- [`research/RELEASE_READINESS.md`](research/RELEASE_READINESS.md)

## Research contributions

For a new algorithm candidate or a change to a candidate, include:

1. The sequence-learning problem and the limitation being addressed.
2. Assumptions, definitions, input and output relations, and the derivation
   from those assumptions to the proposed computation.
3. The closest prior work, with stable bibliographic details and the equations
   or implementation behavior inspected.
4. An adversarial equivalence analysis, including special cases, parameter
   maps, state transformations, recurrence expansions, and computational
   graph comparisons where applicable.
5. Explicit candidate status, unresolved overlap, known limitations, and
   falsifiable predictions.
6. Reproducible code and experiment metadata for any claimed numerical result.

Do not remove rejected candidates, failed proofs, negative experiments, or
known overlap records. Do not describe a candidate as original, faster, or
more capable without evidence appropriate to that claim. Keep third-party
baselines separate from the KSKBL implementation and preserve their licenses
and attribution.

## Code and documentation

- Use native PyTorch for core implementations and keep the mathematical
  reference path hardware-agnostic.
- Follow the repository's Google Python style configuration and use English
  for source comments, docstrings, and public API documentation.
- Document tensor shapes, state semantics, boundary behavior, and numerical
  assumptions for public interfaces.
- Keep documentation consistent with observed implementation and test status.
- Avoid adding runtime dependencies unless the change requires them and the
  reason is documented.

## Local checks

Install the package and development tools in an isolated environment:

```shell
python -m pip install -e ".[dev]"
```

Run the relevant checks before proposing a change:

```shell
python -m pytest
python -m pyink --check kskbl tests benchmarks experiments
python -m mypy kskbl
python -m pylint kskbl tests benchmarks
```

Record the command, environment, hardware, commit, and complete result for
research experiments. Mark unavailable or stalled device paths as unverified;
do not report them as passing. The current known platform coverage and open
validation work are maintained in
[`research/RELEASE_READINESS.md`](research/RELEASE_READINESS.md) and
[`research/TEST_COVERAGE.md`](research/TEST_COVERAGE.md).
