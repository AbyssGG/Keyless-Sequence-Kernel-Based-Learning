# Keyless Sequence Kernel-Based Learning

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB)](https://www.python.org/) [![Concept DOI: 10.5281/zenodo.24899865](https://img.shields.io/badge/Concept_DOI-10.5281%2Fzenodo.24899865-blue)](https://doi.org/10.5281/zenodo.24899865) [![PyTorch 2.2+](https://img.shields.io/badge/PyTorch-2.2%2B-EE4C2C)](https://pytorch.org/)
[![ONNX deferred](https://img.shields.io/badge/ONNX-deferred-9CA3AF)](docs/TEST_DATA_INDEX.md) [![CUDA tested on one GPU](https://img.shields.io/badge/CUDA-tested%20on%201%20GPU-76B900)](docs/TEST_DATA_INDEX.md) [![Intel XPU PyTorch limited verification](https://img.shields.io/badge/Intel_XPU-PyTorch%20limited%20verification-0071C5)](docs/TEST_DATA_INDEX.md)

**中文名称：无键序列核学习** · [简体中文](README.zh-CN.md)

KSKBL is an experimental sequence-modeling research project developed by
Isvik-Team. It investigates causal sequence learning with compact history
representations.

> **Research status:** No candidate has been approved as a distinct KSKBL
> core. The runnable classifiers use attributed, established signature
> features and related variants. Current results do not establish general
> learning ability or a performance advantage.

> **Project contribution:** Isvik-Team treats KSKBL as a project-level
> innovation in research framing: it studies causal sequence learning under
> an explicit combination of kernel-based history organization and a
> no-query-addressed-retrieval constraint, with a documented process for
> mathematical screening, attribution, reproducibility, and negative results.
> This project-level contribution does not establish that the research
> question is globally unprecedented or that a distinct KSKBL core algorithm
> has passed originality review.

> **Release:** [v0.0.1 is a pre-release source snapshot](https://github.com/AbyssGG/Keyless-Sequence-Kernel-Based-Learning/releases/tag/v0.0.1),
> archived at [Zenodo DOI 10.5281/zenodo.24899866](https://doi.org/10.5281/zenodo.24899866).
> The Zenodo record contains source files only; no wheel or model weights are
> attached.

## What is in this repository

- PyTorch sequence-classification prototypes and synthetic experiments.
- Mathematical derivations, prior-art reviews, and rejected-candidate records.
- Test results from CPU, one NVIDIA CUDA device, and a limited Intel XPU path.

KSKBL is not a pretrained model or a general-purpose sequence-generation
system. No large model weights are included. No distinct core algorithm has
passed the project's originality review.

Internal development instructions are maintained separately in a private
repository and are not part of this public source repository.

## Quick start

The following commands create a CPU environment on Windows:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements-cpu.lock
.venv\Scripts\python -m pip install -e . --no-deps
```

On Linux or macOS, replace `.venv\Scripts\python` with `.venv/bin/python`.
The lock file installs the pinned CPU and development dependencies.

```python
import torch

from kskbl import KSKBLConfig, KSKBLSequenceClassifier

config = KSKBLConfig(
    vocab_size=16,
    embedding_dim=8,
    signature_depth=2,
    num_classes=3,
    padding_idx=0,
)
model = KSKBLSequenceClassifier(config)

token_ids = torch.tensor([[1, 2, 3, 0], [4, 5, 0, 0]])
lengths = torch.tensor([3, 2])
logits = model(token_ids, lengths)
```

`logits` has shape `[batch, num_classes]`. Pass sequence lengths for
right-padded inputs. See the [reproducibility guide](docs/REPRODUCIBILITY.md)
for test and experiment commands.

## Validation snapshot

Recorded full-suite results as of 2026-12-06:

| Environment | Result | Scope |
| --- | --- | --- |
| CPU, PyTorch 2.15.0+cpu | 148 passed, 31 skipped | Accelerator-only checks are skipped. |
| CUDA, PyTorch 2.15.0+cu132 | 181 passed, 1 skipped | One NVIDIA GeForce RTX 5080. |
| Intel XPU, PyTorch 2.15.0+xpu | 149 passed, 30 skipped | Core verification is limited to truncated signatures. |

These tests do not establish model quality or speed superiority. The measured
learning and performance experiments are small and synthetic. See
[test coverage](research/TEST_COVERAGE.md) for skipped paths and hardware
limits.

## Research and project records

- [Whitepaper](docs/WHITEPAPER.md): mathematical scope, evaluated prototypes,
  results, and limitations.
- [Documentation index](docs/INDEX.md): project, test, experiment, and
  research records.
- [Originality review](research/ORIGINALITY.md) and
  [prior-art register](research/PRIOR_ART.md): attribution and candidate
  decisions.
- [Similarity audit](research/SIMILARITY_AUDIT.md): mathematical overlap
  findings.
- [Pitfalls index](research/PITFALLS_INDEX.md): preserved failures and
  corrective notes.
- [Release readiness](research/RELEASE_READINESS.md): package checks and
  unresolved release limits.
- [Third-party notices](THIRD_PARTY_NOTICES.md): dependency and research
  attribution notes.

## License and citation

Unless a file states otherwise, Isvik-Team's first-party software,
documentation, and research records in the current public source tree are
dual-licensed under Apache-2.0 OR MIT. You may choose either license. See
[`LICENSE-APACHE`](LICENSE-APACHE) and [`LICENSE-MIT`](LICENSE-MIT) for the
license texts. Third-party materials retain their own terms; see
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). This statement applies to
the current public source tree and does not cover private internal materials
or earlier repository snapshots. Third-party works in repository history are
also outside this license grant.

Use the version-specific Zenodo DOI when citing the v0.0.1 software snapshot:
[10.5281/zenodo.24899866](https://doi.org/10.5281/zenodo.24899866). The
[concept DOI](https://doi.org/10.5281/zenodo.24899865) resolves to the latest
Zenodo version. Citation metadata is in [CITATION.cff](CITATION.cff).

GitHub-to-Zenodo automatic archiving failed to load citation metadata for
v0.0.1. The Zenodo record was created manually from the GitHub tag's source
archive. The archived record uses the MIT license; the public repository's
first-party materials remain dual-licensed under Apache-2.0 OR MIT.

Developed by Isvik-Team.
