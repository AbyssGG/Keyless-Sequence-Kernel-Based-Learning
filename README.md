# Keyless Sequence Kernel-Based Learning

[![Concept DOI: 10.5281/zenodo.24899865](https://img.shields.io/badge/Concept_DOI-10.5281%2Fzenodo.24899865-blue)](https://doi.org/10.5281/zenodo.24899865) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB)](https://www.python.org/) [![PyTorch 2.2+](https://img.shields.io/badge/PyTorch-2.2%2B-EE4C2C)](https://pytorch.org/)
[![ONNX deferred](https://img.shields.io/badge/ONNX-deferred-9CA3AF)](docs/TEST_DATA_INDEX.md) [![CUDA tested on one GPU](https://img.shields.io/badge/CUDA-tested%20on%201%20GPU-76B900)](docs/TEST_DATA_INDEX.md) [![Intel XPU limited verification](https://img.shields.io/badge/Intel_XPU-limited%20verification-0071C5)](docs/TEST_DATA_INDEX.md)
[![Documentation: CC BY 4.0](https://img.shields.io/badge/Docs-CC_BY_4.0-efbf00)](docs/LICENSE.md) [![Research data: CC0 1.0](https://img.shields.io/badge/Data-CC0_1.0-lightgrey)](DATA_LICENSE.md)
[![Software license: Apache-2.0 OR MIT](https://img.shields.io/badge/Software_license-Apache--2.0_OR_MIT-3b82f6)](pyproject.toml)

KSKBL is a research project on causal sequence learning, with native PyTorch classifiers using attributed path-signature features.
Preprint, not peer reviewed.

## One-sentence conclusion

KSKBL records K0–K18 candidate reviews and 54 validation groups: 3 PASS, 2 FAIL, 16 SKIP, 20 BLOCKED, and 13 NOT_RUN ([whitepaper](docs/WHITEPAPER.md); [test and data index](docs/TEST_DATA_INDEX.md)).

## What runs

Install the package:

```sh
python -m pip install -e .
```

Given task-specific configuration and input tensors:

```python
from kskbl import KSKBLConfig, KSKBLSequenceClassifier
model = KSKBLSequenceClassifier(KSKBLConfig(**config_values))
logits = model(token_ids, lengths)
```

Browse [mathematical foundations](research/FOUNDATIONS.md), [originality](research/ORIGINALITY.md), [prior art](research/PRIOR_ART.md), [similarity audit](research/SIMILARITY_AUDIT.md), [pitfalls](research/PITFALLS_INDEX.md), [whitepaper](docs/WHITEPAPER.md), and [test, experiment, and data index](docs/TEST_DATA_INDEX.md).

## Results table

CPU variable-length order task; first recorded run, seed `20261232`; latency is the batch-size-`1` median complete-classifier forward time in milliseconds ([source JSON](results/phase8_comparative_evaluation.json)).

| Condition | Parameters | Accuracy | Latency (ms) | Source JSON path |
| --- | ---: | ---: | ---: | --- |
| Signature | 43 | 1.0 | 2.886300004320219 | [results/phase8_comparative_evaluation.json](results/phase8_comparative_evaluation.json) |
| Log-signature | 31 | 1.0 | 1.4307999954326078 | [results/phase8_comparative_evaluation.json](results/phase8_comparative_evaluation.json) |
| E2, R=4 | 39 | 1.0 | 2.79949999821838 | [results/phase8_comparative_evaluation.json](results/phase8_comparative_evaluation.json) |
| GRU | 52 | 1.0 | 0.38389999826904386 | [results/phase8_comparative_evaluation.json](results/phase8_comparative_evaluation.json) |
| Causal Transformer | 44 | 0.5 | 0.2046999870799482 | [results/phase8_comparative_evaluation.json](results/phase8_comparative_evaluation.json) |

## Limitations

- Task sample: the variable-length order study uses 3 seeds, 1,024 training
  pairs and 512 held-out pairs per seed, with sequence lengths from 8 through
  24 ([whitepaper](docs/WHITEPAPER.md)).
- Baseline scope: 6 conditions have trainable parameter counts of 43, 31, 39,
  47, 52, and 44; FLOPs are unmatched, and GRU and Transformer are small
  single-layer controls ([whitepaper](docs/WHITEPAPER.md); [result JSON](results/phase8_comparative_evaluation.json)).
- Hardware scope: CPU records 148 passed and 31 skipped; CUDA records 181
  passed and 1 skipped on an RTX 5080; Intel XPU records 149 passed and 30
  skipped, with core verification limited to truncated signatures ([test and
  data index](docs/TEST_DATA_INDEX.md); [whitepaper](docs/WHITEPAPER.md)).
- Core timing scope: the benchmark covers 24 conditions, 4 feature cores, 2
  batch sizes, and 3 sequence lengths, using 3 warmups and 15 synchronized
  samples for feature-core forward and forward/backward paths
  ([whitepaper](docs/WHITEPAPER.md); [performance JSON](results/sequence_core_device_performance.json)).
