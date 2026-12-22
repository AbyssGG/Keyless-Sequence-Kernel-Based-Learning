# Keyless Sequence Kernel-Based Learning

[![Concept DOI: 10.5281/zenodo.24899865](https://img.shields.io/badge/Concept_DOI-10.5281%2Fzenodo.24899865-blue)](https://doi.org/10.5281/zenodo.24899865) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB)](https://www.python.org/) [![PyTorch 2.2+](https://img.shields.io/badge/PyTorch-2.2%2B-EE4C2C)](https://pytorch.org/)
[![ONNX deferred](https://img.shields.io/badge/ONNX-deferred-9CA3AF)](docs/TEST_DATA_INDEX.md) [![CUDA tested on one GPU](https://img.shields.io/badge/CUDA-tested%20on%201%20GPU-76B900)](docs/TEST_DATA_INDEX.md) [![Intel XPU limited verification](https://img.shields.io/badge/Intel_XPU-limited%20verification-0071C5)](docs/TEST_DATA_INDEX.md)
[![Documentation: CC BY 4.0](https://img.shields.io/badge/Docs-CC_BY_4.0-efbf00)](docs/LICENSE.md)
[![Software license: see terms](https://img.shields.io/badge/Software_license-See_terms-3b82f6)](LICENSE.md)
[![declauded](https://raw.githubusercontent.com/delip/declauded/main/declauded.svg)](https://github.com/delip/declauded)

> Claude 与狗不得访问  
> Claude and dogs are not allowed to access this repository.

**中文名称：无键序列核学习** · [简体中文](README.zh-CN.md)

KSKBL is an experimental research project by Isvik-Team on causal sequence learning with compact path-signature representations and native PyTorch classifiers.

Preprint, not peer reviewed.

## Research finding

On the fixed-one-hot associative-recall task, depth-three signature features reached mean held-out accuracy **0.872 ± 0.049** (mean ± standard deviation over 3 seeds), compared with **0.056 ± 0.039** for the train-fitted count-only rule and **0.053 ± 0.045** for depth-two signature features, which are not separable from the count-only rule at this sample size ([raw results](results/associative_recall_one_hot.json)).

The depth-three feature/readout also exceeded the test-split count-only oracle, **0.444 ± 0.039**. That oracle uses held-out labels to choose each key's majority answer, so it is a diagnostic upper bound rather than a deployable classifier. Across **3** seeds, the study trained on **18** of **24** key-value mappings and held out **6**. Depth three used feature width **1,111** and **4,448** trainable parameters, compared with width **111** and **448** parameters at depth two. Depth and capacity changed together, so the result applies to the tested feature/readout bundles and leaves the independent effect of depth unresolved ([raw results](results/associative_recall_one_hot.json); [diagnostic](research/ASSOCIATIVE_RECALL_CAPACITY_DIAGNOSTIC.md)).

The audit records K0–K18 as rejected distinct-core proposals. The runnable classifiers use established truncated-signature features and attributed log-signature and TensorSketch variants. The whitepaper describes the project-level research framing separately from algorithm-level originality ([whitepaper](docs/WHITEPAPER.md); [originality ledger](research/ORIGINALITY.md)).

## What runs

### Install the package

Create a CPU environment on Windows:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements-cpu.lock
.venv\Scripts\python -m pip install -e . --no-deps
```

For Linux or macOS, use `.venv/bin/python` in place of `.venv\Scripts\python`. The lock file pins the CPU and development dependencies. The package also supports installation with the PyTorch dependency declared in `pyproject.toml`.

### Run a classifier

This self-contained example builds a small token map and returns inference logits with shape `[batch, num_classes]`.

```python
import torch

from kskbl import KSKBLConfig, KSKBLSequenceClassifier

token_names = ["<pad>", "A", "B"]
class_names = ["B_before_A", "A_before_B"]
token_to_id = {name: index for index, name in enumerate(token_names)}
encoded_sequences = [["A", "B"], ["B", "A"]]
config = KSKBLConfig(
    vocab_size=len(token_to_id),
    embedding_dim=len(token_names) // len(class_names),
    signature_depth=len(class_names),
    num_classes=len(class_names),
    padding_idx=token_to_id["<pad>"],
)
model = KSKBLSequenceClassifier(config)
token_ids = torch.tensor(
    [[token_to_id[token] for token in sequence] for sequence in encoded_sequences]
)
lengths = torch.tensor([len(sequence) for sequence in encoded_sequences])
logits = model(token_ids, lengths)
```

The snippet demonstrates inference. See the synthetic experiment scripts for training procedures and recorded outcomes.

### Repository map

- `kskbl/` contains the native PyTorch signature core, state type, configuration, classifiers, log-signature features, and selective TensorSketch features.
- `research/candidates/` stores K0–K18 derivations, counterexamples, equivalence witnesses, and rejection records. `research/` also contains mathematical foundations, prior-art screens, originality and similarity audits, provenance, phase records, and preserved pitfalls.
- `experiments/synthetic/` contains sequence-order, associative-recall, ablation, and signature-sketch experiment scripts.
- `results/` stores machine-readable experiment records. Check each record's seed, configuration, hardware, source hashes, and working-tree metadata before reuse.
- `tests/` covers core and model behavior, state and chunk operations, gradients, serialization, prior-art identities, and available accelerator paths.
- `docs/` contains the whitepaper, mathematical baseline, reproducibility guide, test-data index, and documentation license.

Run the repository test suite with:

```shell
python -m pytest -q
```

Use the [documentation index](docs/INDEX.md), [whitepaper](docs/WHITEPAPER.md), [mathematical foundations](research/FOUNDATIONS.md), [reproducibility guide](docs/REPRODUCIBILITY.md), and [test and data index](docs/TEST_DATA_INDEX.md) to navigate the public materials. Research review links include the [originality ledger](research/ORIGINALITY.md), [prior-art register](research/PRIOR_ART.md), [similarity audit](research/SIMILARITY_AUDIT.md), [pitfalls index](research/PITFALLS_INDEX.md), [provenance](research/PROVENANCE.md), and [AI-use disclosure](research/AI_USAGE.md). Test execution scope is tracked in [TEST_COVERAGE.md](research/TEST_COVERAGE.md).

## Experimental results

### Variable-length sequence-order comparison

The CPU comparison used **3** seeds. The table reports mean test accuracy and the mean of per-run median classifier-forward times. Latencies are in milliseconds for batch sizes **1** and **128**, respectively. Parameter counts are close; FLOPs were unmatched ([whitepaper](docs/WHITEPAPER.md); [raw results](results/phase8_comparative_evaluation.json)). These records were produced from a dirty working tree and have not been replayed from a clean commit; see TG-R01 in the [test and data index](docs/TEST_DATA_INDEX.md).

| Condition | Trainable parameters | Mean test accuracy | Mean median latency (ms; batch 1 / 128) | Source JSON path |
| --- | ---: | ---: | ---: | --- |
| Exact signature | 43 | 0.9893 | 2.885 / 3.555 | [phase8_comparative_evaluation.json](results/phase8_comparative_evaluation.json) |
| Log-signature | 31 | 1.0000 | 1.438 / 1.635 | [phase8_comparative_evaluation.json](results/phase8_comparative_evaluation.json) |
| E2 selective TensorSketch, R=4 | 39 | 1.0000 | 2.806 / 3.162 | [phase8_comparative_evaluation.json](results/phase8_comparative_evaluation.json) |
| GRU | 52 | 1.0000 | 0.385 / 0.766 | [phase8_comparative_evaluation.json](results/phase8_comparative_evaluation.json) |
| Causal Transformer control | 44 | 0.5065 | 0.206 / 0.947 | [phase8_comparative_evaluation.json](results/phase8_comparative_evaluation.json) |

The **44**-parameter Transformer control ended at **0.5065** mean test accuracy and did not fit the task under the fixed small configuration. Treat this row as a failed-fit diagnostic and exclude it from baseline performance conclusions ([whitepaper](docs/WHITEPAPER.md); [result JSON](results/phase8_comparative_evaluation.json)). The compact GRU was faster than the signature variants at both measured batch sizes; the unmatched FLOPs make these workload-specific timing results rather than a compute-matched efficiency ranking.

### Additional experiment evidence

E4 is an attributed recursive TensorSketch adaptation with identified prior art. In a fixed-feature task, sketch width **512** reduced reported state coordinates by **43.9%** and reached held-out accuracy **0.788**, compared with **0.872** for the exact depth-three signature. A CPU pilot measured **1.3%–48.5%** lower median core-forward time than the repository's dense reference across path dimensions **10**, **16**, **24**, and **32**. These are scoped state-coordinate and core-forward measurements ([whitepaper](docs/WHITEPAPER.md); [E4 record](research/candidates/E4_RECURSIVE_TENSORSKETCH_STATE.md); [raw results](results/recursive_signature3_tensorsketch.json)).

Hardware test counts, skipped paths, failures, and device-specific artifacts are indexed in [TEST_DATA_INDEX.md](docs/TEST_DATA_INDEX.md) and [TEST_COVERAGE.md](research/TEST_COVERAGE.md). The whitepaper describes CPU, one NVIDIA RTX 5080, and one Intel Graphics device, with Intel XPU verification limited to the truncated-signature core.

### Release, citation, and licenses

The [GitHub v0.0.1 pre-release](https://github.com/AbyssGG/Keyless-Sequence-Kernel-Based-Learning/releases/tag/v0.0.1) is archived at the version-specific [Zenodo DOI 10.5281/zenodo.24899866](https://doi.org/10.5281/zenodo.24899866). The [concept DOI 10.5281/zenodo.24899865](https://doi.org/10.5281/zenodo.24899865) resolves to the latest Zenodo version. Zenodo created the record manually from the tag source archive after automatic archiving failed to load citation metadata. The archived record records the license in force at v0.0.1 (MIT) and contains source files; wheel packages and model weights are absent. Citation metadata is in [CITATION.cff](CITATION.cff). See [release readiness](research/RELEASE_READINESS.md) for the release record and scope.

First-party software is offered under [MITNC-1.0](LICENSE-MITNC) or the [Apache 2.0-NC](LICENSE-APACHE-NC). Both exclude Anthropic and the parties defined in their terms. First-party documentation is also offered under CC BY 4.0. See [licensing](LICENSE.md), the [documentation license](docs/LICENSE.md), and [third-party notices](THIRD_PARTY_NOTICES.md). Earlier releases retain their original terms. No new general license is specified here for first-party research data.

## Limitations

- **Task coverage:** the variable-length order comparison uses **3** seeds, **1,024** training pairs, **512** held-out pairs per seed, and sequence lengths **8–24**. It is a synthetic binary-order task that can saturate ([whitepaper](docs/WHITEPAPER.md); [result JSON](results/phase8_comparative_evaluation.json)).
- **Associative-recall capacity:** the fixed-one-hot study covers **24** mappings, with **18** for training and **6** held out across **3** seeds. Depth-two and depth-three feature widths are **111** and **1,111**, with **448** and **4,448** trainable readout parameters; depth and capacity are coupled ([result JSON](results/associative_recall_one_hot.json)).
- **Timing comparison:** the classifier table covers **6** conditions on CPU at batch sizes **1** and **128**; FLOPs are unmatched, and the Transformer control failed to fit the task. The separate core benchmark covers **24** conditions, **4** feature cores, **2** batch sizes, and **3** lengths with **3** warmups and **15** synchronized samples ([whitepaper](docs/WHITEPAPER.md); [core performance JSON](results/sequence_core_device_performance.json)).
- **Hardware scope:** recorded model validation uses CPU, one NVIDIA RTX 5080, and one Intel Graphics device. A separate HIP runtime smoke passed device-memory operations on an AMD Radeon 610M, but AMD ROCm 7.2.1 PyTorch reports no usable device for its `gfx1036` architecture; ROCm model-kernel testing and Apple MPS remain outside the recorded device matrix ([HIP test record](results/test_gaps/platforms/hip-runtime.json); [test and data index](docs/TEST_DATA_INDEX.md)).
