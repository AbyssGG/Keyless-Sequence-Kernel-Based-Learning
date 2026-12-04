# Keyless Sequence Kernel-Based Learning

KSKBL is an experimental sequence-modeling research project developed by
Isvik-Team. Phase 0 has established the research audit and environment
records. No KSKBL core mechanism has passed originality review.

The first mathematical diagnostic, K0 (constant-decay accumulation), is
recorded as a rejected candidate. Its recurrence is a diagonal linear
time-invariant state-space model. The implementation is retained only for
mathematical and software checks; it is not presented as a KSKBL architecture.

## Research status

- Accepted KSKBL core: none.
- K0 originality status: Rejected.
- K1 predictive-state hypotheses: Rejected as core proposals; see
  research/candidates/K1/DERIVATION.md.
- Working mathematical definition: research/FOUNDATIONS.md.
- Human originality review: Pending.
- PyTorch reference checks: recorded in docs/REPRODUCIBILITY.md.
- Intel XPU and GPU execution: Not Tested.
- License: no repository license was present; none was added or selected.

## Run the diagnostic

Install the pinned CPU and development dependencies, then the project:

    python -m venv .venv
    python -m pip install -r requirements-cpu.lock
    python -m pip install -e . --no-deps
    .venv\Scripts\python -m pytest
    .venv\Scripts\python -m experiments.synthetic.lag_one

The experiment writes its measured result and environment metadata to
results/lag_one_cpu.json. It is a small synthetic sanity check, not a benchmark
or evidence of architectural advantage.

See research/ for the independent derivation, prior-art notes, provenance,
similarity audit, research log, and AI-use disclosure.

The current evidence and limitations are summarized in
docs/WHITEPAPER.md.
