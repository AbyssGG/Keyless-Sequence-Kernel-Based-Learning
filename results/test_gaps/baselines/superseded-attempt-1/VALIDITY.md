# Superseded baseline run attempt 1

This failed attempt is retained and excluded from TG-P07–P09. It ran from
clean source commit `e3520678c9692e1608ecf4926a6394411c17e486`, then exited
while assembling the final JSON because a relative output path was compared
with an absolute project path. The per-condition metrics existed only in
process memory and were not written; no quality, timing, or memory result may
be inferred from this attempt.

The three input split files were preserved under
[`../paired-sequence-order-splits/`](../paired-sequence-order-splits/). The
exception and path-redacted process output are in
[`INVALID_ATTEMPT.json`](INVALID_ATTEMPT.json) and [`RAW_OUTPUT.txt`](RAW_OUTPUT.txt).
The output SHA-256 is recorded; local installation paths were replaced with
portable labels. The script now resolves the output
directory before computing its project-relative path. This failed record is
not deleted or counted as a pass.
