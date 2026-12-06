# Contributing to KSKBL

KSKBL is an experimental research repository. No candidate has passed
originality review as a distinct KSKBL core. Contributions must preserve
research provenance and distinguish established methods from project-specific
work.

## Before contributing

The repository has not selected a software license or an inbound contribution
agreement. Do not assume that code or documentation can be redistributed
under terms that the repository has not adopted. Contact the project
maintainers before preparing a contribution intended for inclusion in a public
release.

Review the current research status and repository rules before proposing
algorithm changes:

- [`AGENTS.md`](AGENTS.md)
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
