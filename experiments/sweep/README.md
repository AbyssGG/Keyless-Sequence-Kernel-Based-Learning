# Order–Width Dataset Collection v1.0
Run: `python -m experiments.sweep.run --core-pilot`
Resume pilot: `python -m experiments.sweep.run --phase pilot --resume`
Resume confirmatory: `python -m experiments.sweep.run --phase confirmatory --resume`
Aggregate: `python -m experiments.sweep.aggregate`
Verify: `python -m experiments.sweep.verify`
| Field | Meaning |
|---|---|
| M / H / N | signature order / actual readout width / binding count |
| status | current candidate state |
| Status | Meaning |
| COMPLETED | measured and validated |
| SKIPPED | unsupported or width budget recorded |
| FAILED | execution started and failed |
| PENDING | nonterminal; reason and ETA logged |
