# Superseded baseline run attempt 2

This run completed the three-seed training loop and exited successfully, but
it did **not** satisfy the frozen acceptance criteria. The per-model process
working-set fields are null, so memory was not measured. The record's
`working_tree_dirty_after_output` field was also sampled before the final JSON
records were written. The records still show `PASS` because the first version
of the harness checked only the causal test; they are retained unchanged as
raw output and are reclassified here as an incomplete failed attempt.

The raw JSON records contain valid partial observations for task loss,
accuracy, finite gradients, suffix causality, throughput, parameter bytes,
and inference latency. They are not the final TG-P07–P09 records and must not
be used to claim full acceptance. Their pre-normalization SHA-256 values and
the reason for exclusion are in [`INVALID_ATTEMPT.json`](INVALID_ATTEMPT.json).

The raw `command` field contained local executable and temporary-checkout
paths. Those path strings were normalized to environment-variable and
project-relative forms before committing; experiment measurements and source
hashes were not changed. This avoids publishing a user-profile path while
retaining a reproducible invocation.
