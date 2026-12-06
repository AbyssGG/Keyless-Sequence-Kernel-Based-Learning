# TG-P07–P09 external baseline protocol

Status: preregistered before running the three external baseline comparisons.

## Question and scope

Measure whether small, attributed RWKV, RetNet, and Average Attention Network
(AAN) classifiers learn the already registered variable-length A-before-B task
under the same data splits and optimizer-update budget as the KSKBL signature
reference. This is a compact capability and resource diagnostic. It does not
test large-model quality, establish SOTA, or establish that one family is
generally superior.

## Frozen task and training budget

- Reuse `experiments/synthetic/variable_length_order.py::make_dataset` with
  seeds `20261211`, `20261212`, and `20261213`. This creates disjoint
  reversal-pair splits, 2,048 training sequences and 1,024 test sequences per
  seed, with unpadded lengths 8–24 and labels defined by whether token 1 occurs
  before token 2. Save canonical split JSON and SHA-256 hashes before model
  training.
- Run the KSKBL signature reference and each external condition on the exact
  same split. Use one CPU thread, full-batch Adam, learning rate `0.03`, and
  exactly 201 optimizer updates per seed. Do not use test results for tuning.
- Fix the KSKBL reference to embedding dimension 3, depth 2, and no appended
  clock. Fix the adapted AAN and RetNet width to 2. Fix the RWKV-4-style port
  to width 2, one block, and the reference 4x channel-mixing width. Record
  achieved trainable parameter counts; these are not an equal-parameter study
  and do not satisfy TG-P10.
- Report per-seed initial/final train loss, held-out loss/accuracy, update and
  training time, train-sequences/s, valid-tokens/s, parameter bytes, process
  working-set measurements, and wall-clock CPU inference latency samples
  for batch 128 / padded length 24. Report mean and population standard
  deviation over the three seeds. No hyperparameter search is performed.
- Sample the Windows process working set at training start and after every
  optimizer update using the typed Win32 process-memory API. A missing sample
  fails the run's evidence check; report process-wide scope and allocator
  retention rather than attributing the total to one model.
- Check finite forward values and gradients and test that changing a suffix
  after a declared valid length does not change the corresponding final
  sequence output. A failed check is reported as FAIL and is not excluded.

## Implementations and attribution

- RWKV: adapt the RWKV-4 time-mix / channel-mix equations and reference
  initial time schedules from `BlinkDL/RWKV-LM`, pinned to commit
  `2eebb381a6160837ac45896c60d6963ef3cda929`. The checked source is
  `RWKV-v4/src/model.py`; the stable log-sum-exp recurrence is a local CPU
  PyTorch reference port, not the upstream CUDA kernel or a claimed exact
  upstream training run. License: Apache-2.0.
- RetNet: use Microsoft TorchScale's `RetNetDecoder` directly, pinned to
  `4d1e0e82e5adf86dd424f1463192635b73fc8efc`, with the classifier as a local
  task adapter. License: MIT. Use the dependency versions declared by its
  setup file (`fairscale==0.4.0`, `timm==0.6.13`, `einops`; PyTorch is the
  measured environment version).
- AAN: adapt the author's causal cumulative-average and two-gate equations
  from `bzhangGo/transformer-aan`, pinned to
  `d838d559c2e92de336a8fbb53bbf1dbf122cf772`. The source repository depends
  on Python 2.7 and TensorFlow 1.4.1, so this is a local PyTorch equation port
  of the AAN sublayer for sequence classification, not an execution of that
  legacy translation package. The FFN is disabled as the author repository
  recommends for reimplementation; translation cross-attention is not
  applicable to this classifier task. License: BSD-3-Clause.

The run record must contain upstream commit IDs, license identifiers, SHA-256
hashes of the examined upstream source files, local source hashes, exact
commands, Git revision, clean/dirty state, software and hardware, split hashes,
seeds, configurations, raw metrics, and per-baseline interpretation limits.
The external checkouts are not copied into the project.

## Reproduction command

From a clean project commit with the declared development dependencies and
TorchScale checkout at the pinned commit:

```powershell
$env:PYTHONPATH = "<torchscale-checkout>"
.\.venv\Scripts\python.exe -m experiments.synthetic.attributed_baseline_comparison `
  --torchscale-path "<torchscale-checkout>" `
  --output-dir results/test_gaps/baselines
```

The output directory contains one detailed JSON record per TG identifier and
the frozen raw splits. PASS means the frozen protocol completed and all
required evidence was recorded; it does not mean the baseline achieved a
quality threshold or outperformed another condition.
