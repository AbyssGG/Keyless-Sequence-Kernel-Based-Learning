# Project style guide

This project applies the Google Python Style Guide to source code and the
Google Developer Documentation Style Guide to technical documentation.
Research reports use concise, evidence-based scientific writing. These
references guide style only; they do not imply any Google affiliation.

## Python

- Use four spaces, descriptive English names, and type annotations on public
  APIs.
- Keep lines at or below 80 characters where practical.
- Use Google-style docstrings for public modules, classes, and functions.
- Keep comments focused on mathematical constraints, design reasons, and
  non-obvious behavior.
- Avoid wildcard imports, unnecessary abstractions, and broad exception
  handling.
- Keep the PyTorch reference implementation hardware-independent.

Pyink formats Python with an 80-character line length. Pylint and Mypy settings
are in pyproject.toml; Pytest discovers tests under tests/.

## Technical documentation

- Write primarily in English with sentence-case headings.
- State the problem and evidence before conclusions.
- Define symbols before using them and keep terminology consistent.
- Distinguish implemented, tested, experimental, and planned behavior.
- Include commands, environment details, and limitations needed to reproduce
  results.
- Use active voice and concise, direct sentences.
- Cite original research for mechanisms and claims.
- Do not use promotional claims or describe plans as completed work.

## Research reports

Use a problem-first structure. Define assumptions and symbols before equations.
Separate mathematical derivation from prior-art comparison. Report methods,
results, and limitations without extrapolating beyond observed evidence.
Mark automated originality assessments as provisional and require human review.

## Technical white papers

Organize a white paper around the research question: motivation, problem
statement, prior work, mathematical formulation, architecture, implementation,
complexity, experimental method, results, limitations, and references. Define
symbols before using them, connect every conclusion to evidence, and identify
planned work as planned. Use neutral language and do not imply affiliation with
Google or another institution.

## References

- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [Google Developer Documentation Style Guide](https://developers.google.com/style)
- [Google Style Guides repository](https://github.com/google/styleguide)
