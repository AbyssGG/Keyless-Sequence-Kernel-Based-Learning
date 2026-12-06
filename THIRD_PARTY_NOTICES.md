# Third-party notices

## Research and source code

The K0 diagnostic in kskbl/candidates/constant_decay.py was written for this
repository with AI assistance. It does not copy third-party source code. The
mathematical relationship to prior research is documented separately in
research/PRIOR_ART.md and research/SIMILARITY_AUDIT.md.

No third-party figures, experiment data, model weights, or baseline
implementations are included.

## Dependencies

The local environment used the following declared dependencies and optional
environment packages:

| Project | Version | License | Purpose | Source copied or modified |
| --- | --- | --- | --- | --- |
| [PyTorch](https://github.com/pytorch/pytorch) | 2.15.0+cpu | Compound license expression in wheel metadata; see inventory | Runtime tensor and autograd framework | No |
| [NumPy](https://numpy.org) | 2.5.5 | Compound license expression in wheel metadata; see inventory | Optional environment support for PyTorch NumPy interoperability; not imported by the KSKBL core | No |
| [mpmath](https://github.com/fredrik-johansson/mpmath) | 1.3.0 | BSD | Optional high-precision quadrature for isolated research diagnostics; not imported by the KSKBL core | No |
| [Pytest](https://github.com/pytest-dev/pytest) | 9.2.0 | MIT | Optional test tooling | No |
| [Pyink](https://github.com/google/pyink) | 26.5.1 | MIT | Optional Google-style formatter | No |
| [Pylint](https://github.com/pylint-dev/pylint) | 4.1.5 | GPL-2.0-or-later | Optional static analysis | No |
| [Mypy](https://github.com/python/mypy) | 2.4.1 | MIT | Optional type checking | No |
| [Setuptools](https://github.com/pypa/setuptools) | 78.1.0 | MIT classifier | Build backend | No |

The resolved environment also installed transitive packages. Their versions,
license metadata, project URLs, purposes, and source-copy status are recorded
in research/third_party_inventory.json. Package licenses apply to those
packages, not to KSKBL research results. No third-party package source is
vendored or modified here.

Before distributing an environment or binary, review and preserve the license
notices for PyTorch and its bundled components, plus any tools that are
actually redistributed. Pylint is an optional development dependency and is
not imported by the project. First-party software source remains licensed
under Apache-2.0 OR MIT. First-party documentation is additionally offered
under CC BY 4.0; first-party research data is dedicated under CC0 1.0. See
[`docs/LICENSE.md`](docs/LICENSE.md) and [`DATA_LICENSE.md`](DATA_LICENSE.md)
for scope. Third-party packages, datasets, research contributions, figures,
and excerpts retain their own license and attribution terms. These terms do
not cover private internal materials or earlier repository snapshots.
