# Phase 0–6 status

## Summary

The project has not completed Phase 6 for a KSKBL algorithm. The Phase 3
originality gate remains open: K0–K7 have all been rejected as core
candidates, and no human originality review has occurred. The later phases
depend on admitting a candidate, so diagnostic code and tests do not count as
completion of Phases 4–6.

## Phase status

| Phase | Status | Evidence and remaining condition |
| --- | --- | --- |
| 0. Research integrity and environment inspection | Completed | Repository policy, provenance and audit records, dependency and hardware inventory, style configuration, and reproducibility notes are present. |
| 1. Prior art investigation | In progress | Targeted screens cover K0–K7 and related sequence, kernel, predictive-state, automata, trace-metric, signature-kernel, quantized-filter, recurrent kernel-state, finite-budget kernel, stable kernel state-space, Volterra reservoir-kernel, kernelized NG-RC, temporal reservoir-kernel, recurrent GP-kernel, and online recurrent kernel-adaptive filtering work. The 2024 RFF multiple-feedback filter and a 2026-indexed/2027-issue multi-state recurrent kernel learner add relevant prior-art boundaries; both remain short of full-paper equation review. The search is non-exhaustive and human review is required. |
| 2. Independent mathematical research | In progress | K0–K7 have dated derivation records. Each was stopped or retained as a diagnostic after its mathematical relation or missing learning mechanism was identified. No candidate has survived. |
| 3. Originality review | In progress | The candidate register and similarity audit classify K0–K7 as Rejected as KSKBL cores. The automated research review is not a human originality certification. A qualifying candidate is still required. |
| 4. Reference implementation | Not complete | K0 and K3 code are diagnostic implementations of rejected mechanisms. No Phase 3 candidate is admitted for a KSKBL reference implementation. |
| 5. Correctness verification | Not complete | The 67 passing tests exercise diagnostic mechanisms and prior-art regressions. They do not verify an accepted KSKBL core. |
| 6. Learning verification | Not complete | The one-seed K0 lag-one probe is a rejected-candidate sanity check. No learning experiment has tested an accepted KSKBL mechanism. |

## Recorded test evidence

On 2026-12-05, a follow-up run of `.venv\Scripts\python.exe -m pytest -q`
reported 67 passed in 1.56 seconds with Python 3.14.7 and PyTorch 2.15.0+cpu.
The run followed the K6 documentation update but exercised no K6 code. The
subsequent K7 review added documentation only and also added no code. The
suite is limited to diagnostic implementations and regression checks; it
does not pass the Phase 5 or Phase 6 gate for KSKBL. No new test run was made
for the K7 documentation change.

During the 2026-12-05 recurrent-kernel source recheck, the same command
reported 67 passed in 1.66 seconds with Python 3.14.7, PyTorch 2.15.0+cpu,
Windows 11, and CPU execution (24 PyTorch CPU threads; CUDA and XPU were
unavailable). This rerun exercises existing diagnostic code and audit
regressions only. It does not test an admitted KSKBL core and does not close
the Phase 5 gate.

## Gate to continue

Do not implement a rejected candidate as the formal core to make the phase
table appear complete. Continue Phase 1–3 research until a candidate has a
specific sequence-learning problem, a derived update and kernel, a
falsifiable capability, and a scoped distinction from the closest prior art.
Only then begin the Phase 4 reference implementation, Phase 5 correctness
checks, and Phase 6 learning experiment. If no candidate meets that bar, keep
Phases 4–6 marked incomplete and record the evidence.

## Phase 1 follow-up — 2026-12-05

A targeted screen now includes recursive Volterra reservoir kernels and
kernelized next-generation reservoir computing. It narrows claims around
ordered high-order history interaction and recursive sequence-kernel
evaluation. The search remains non-exhaustive. No Phase 3 candidate is
admitted; Phases 4–6 remain incomplete for the reasons above.

## Phase 2 follow-up — 2026-12-05

The Phase 2 follow-up derived a finite-rank universality constraint from
standard functional analysis and the Volterra kernel's prior theorem. It is
a scoped design constraint, not a new KSKBL theorem or candidate. It rules
out exact finite-feature/linear-RKHS equivalence on the full infinite
history domain; it does not rule out task-specific approximation or
nonlinear readouts.

The finite-rank scope was adversarially checked against the JMLR 2018
reservoir-family universality result. That result varies state dimension
across the approximating family and includes nonlinear readouts, so it does
not contradict the scoped kernel claim.


## Phase 1 follow-up — 2026-12-05

The prior-art screen now includes recurrent-state temporal kernels, learned
recurrent Gaussian-process sequence kernels, and recurrent kernel online
learning with output/state feedback and adaptive updates. This prevents using
generic state-induced kernels, learned recurrent sequence kernels, or
recurrent kernel feedback alone as novelty claims. Fan et al.'s exact update
equations remain unavailable in the inspected sources. The screen remains
targeted; no candidate passed the Phase 3 gate.

## Phase 1 follow-up — 2026-12-05

A publisher-indexed screen of Zhao et al. (2024) exposed the RFF feature map
and normalized LMS update for nonlinear recurrent kernel filtering with
multiple delayed outputs. This rules out that generic combination as a
novelty claim, while not establishing equivalence to a general KSKBL neural
architecture. The publisher page and full experimental record were not
reviewed. No candidate passed the Phase 3 gate.

## Phase 1 follow-up — 2026-12-05

The ScienceDirect record for Zhao, Chen, and Li's MSRKGMC describes
multi-state kernel-hidden-state feedback, generalized maximum correntropy,
joint recurrent/kernel weight adaptation, and a Lyapunov convergence
analysis. This blocks novelty claims based only on those components or their
generic combination. The publisher record is indexed as of this search, while
its issue is dated February 2027; the explicit online date and full equations
remain unverified. We record mechanism-level prior art, not exact equivalence
with a complete KSKBL architecture. Added the source to `PRIOR_ART.md`, the
scope analysis to `SIMILARITY_AUDIT.md`, and P40 to `PITFALLS.md`. No candidate
or code was created. Phases 4–6 remain incomplete because no candidate passed
the Phase 3 gate.
