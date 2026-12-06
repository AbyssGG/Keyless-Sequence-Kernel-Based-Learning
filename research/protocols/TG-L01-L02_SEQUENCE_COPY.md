# Protocol: TG-L01–L02 sequence and selective-copy diagnostics

## Purpose and interpretation

This exploratory protocol evaluates whether a fixed-feature sequence model
with a task-specific sequence-output readout can reconstruct short synthetic
streams. The readout is research-only and does not change the package's public
sequence-classification API. Protocol PASS means the frozen generators,
disjoint splits, reference rules, and finite-valued measurements completed; it
does not mean that a learned model solved the task or outperformed a baseline.

## Frozen tasks and data

- **TG-L01:** input is a stream of values from `{1, 2, 3, 4}` followed by an
  input EOS token. The target is the same values in the same order, followed
  by an output EOS token.
- **TG-L02:** input is a stream of `(value, selector)` pairs followed by input
  EOS. Values use `{1, 2, 3, 4}`; selectors are KEEP or DROP. The target is
  the subsequence of kept values in input order, followed by output EOS.
- Item counts are 4, 8, and 16. Each condition has 96 train, 48 validation,
  and 96 test examples. Exact input streams are disjoint across those splits.
- Three fixed seeds are 20261241, 20261242, and 20261243. Generation uses
  `random.Random`; each split's serialized examples receive SHA-256 hashes.
- A deterministic parser reads the input tokens and produces the expected
  output tokens as a reference rule. It does not read generated labels.

## Models and fixed budget

- The fixed-feature model embeds tokens to width 4, adds a clock channel,
  computes depth-two truncated-signature prefix features, selects the final
  valid prefix, and applies one linear head to produce 17 output-token slots
  in parallel. It predicts values, EOS, and padding; it is not autoregressive.
- The control uses a width-4 token embedding, a unidirectional GRU with hidden
  size 16, and the same parallel output-slot head.
- Parameter counts are reported and not matched. Neither model receives
  teacher forcing or a learned decoder state.
- Adam runs for 40 epochs, batch size 64, learning rate 0.03 for the
  signature model and 0.01 for the GRU. There is no scheduler, early stopping,
  checkpoint selection, or hyperparameter search.
- Report train/validation/test token loss, active-token accuracy, exact
  sequence accuracy, per-length results, parameter count, maximum gradient
  norm, update count, and wall time. Report mean and sample SD across seeds.
- A run is FAIL if a loss, output, gradient, parameter, or metric is
  non-finite or if the frozen split/reference checks fail. No accuracy
  threshold is imposed. No task-independent or external-data claim follows.

## Reproduction

```shell
python -m experiments.synthetic.registered_sequence_copy --output-prefix results/test_gaps/learning/registered-copy
```

The JSON record captures the command, commit, initial worktree state,
environment and CPU, source hashes, configuration, per-seed outcomes, raw
split paths, and split hashes. Raw data and text output are retained beside
the record.
