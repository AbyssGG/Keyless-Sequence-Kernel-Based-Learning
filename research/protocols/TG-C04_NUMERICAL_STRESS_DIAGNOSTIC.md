# Exploratory diagnostic: TG-C04 error growth

This post-test exploratory probe was added after the frozen TG-C04 suite
reported float32/float64 tolerance misses. It does not replace or alter the
TG-C04 acceptance criteria. It records error growth at shorter horizons and
compares E4's float64 recurrence with a direct TensorSketch projection of
the dense float64 signature state. Seeds, path dimension, scales and
horizons are fixed in the corresponding benchmark script.

The results are diagnostic only. They cannot change a failed TG-C04 condition
to PASS and do not establish a general precision guarantee.
