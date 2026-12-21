# Order–Width Dataset Collection v1.0 — Audit Summary

- Final status: **COMPLETE**
- Planned: 4576
- Completed: 390
- Skipped: 4186
- Failed: 0
- Pending: 0
- Unaccounted: 0
- Invalid runs: 0
- Pending without reason: 0
- Pending without ETA: 0
- Valid data coverage: 390/390 eligible candidates (100.00%); all planned candidates remain in the ledger.
- Data integrity status: **PASS**
- Repository integrity status: **PASS**
- Remote verification status: **PASS**

## Repository audit

- Repository URL: https://github.com/AbyssGG/Keyless-Sequence-Kernel-Based-Learning.git
- Research branch: main (remote default: main)
- Initial SHA: d9cbbc06618533a228d63f2ba3f3b5eb48267429
- Final data delivery SHA: 930f7a89b497c795d0df3d03b9d22988030f1c75
- Final verified repository SHA at audit: 930f7a89b497c795d0df3d03b9d22988030f1c75
- Local HEAD SHA: 930f7a89b497c795d0df3d03b9d22988030f1c75
- Remote default-branch SHA: 930f7a89b497c795d0df3d03b9d22988030f1c75
- Remote verification: MATCH (local HEAD compared with live origin default branch).
- Added files since initial SHA: 4586
- Modified files since initial SHA: 7
- Deleted files since initial SHA: 0
- Unauthorized changes: 0
- Unauthorized deleted files: 0
- Other researcher commits since initial SHA: 2
- Commits on remote after local HEAD: 0
- Experiment execution SHAs: 89b471d5f6927a9eeee65904299bb23e874abb43, ada453045b5a83b252d112242f5041a1326f14e3, f04be1b88e947de265a69b200f4bb307a78c36b5
- Verified pushed SHAs: 4dfcb29d00e0e7d1e524fccb7f1998c6a1099590, 89b471d5f6927a9eeee65904299bb23e874abb43, 930f7a89b497c795d0df3d03b9d22988030f1c75, ada453045b5a83b252d112242f5041a1326f14e3, f04be1b88e947de265a69b200f4bb307a78c36b5, f4dae63dc9373bceebaf525c1aad2bb76ab0804d

## Skip reason distribution

| Reason | Count |
|---|---:|
| DIM_GT_H | 65 |
| METHOD_UNSUPPORTED | 689 |
| OTHER | 3432 |

## Data audit findings

- None

## Repository audit findings

- None

## Other researcher commits

- `41519c9a3bd1ebd98794e419047e34c7a70a6882` — Pension_qe — Fix math rendering in audit Markdown (M research/LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md)
- `050b741ffe77358d533ad0c2cd32468702b727ec` — Pension_qe — Fix block math delimiters in audit Markdown (M research/LONG_CONTEXT_IMPOSSIBILITY_TRIANGLE_AUDIT.md)

## Remote commits after local HEAD

- None

## Failure reason distribution

| Reason | Count |
|---|---:|
| none | 0 |

## Missing measurement reasons

| Metric | Reason | Count |
|---|---|---:|
| peak_memory_bytes | OSError: [WinError 6] 句柄无效。 | 90 |
| validation_accuracy | The audited source task defines train/test only; validation metrics are null because no validation split exists. | 390 |
| validation_sample_count | The audited source task defines train/test only; validation metrics are null because no validation split exists. | 390 |

## Configuration statistics

Pilot and confirmatory samples are summarized separately. SD is sample standard deviation; 95% CI uses a two-sided t interval (normal approximation for df > 29). Per-seed measurements and matched order deltas are in `results.csv`.

| Phase | Method | M | H | N | Completed | Failed | Skipped | Pending | Mean accuracy | SD | 95% CI | Mean runtime (s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| confirmatory | exact | 1 | 11 | 4 | 10 | 0 | 0 | 0 | 0.091667 | 0.038289 | [0.064278, 0.119055] | 0.359983 |
| confirmatory | exact | 1 | 11 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | exact | 1 | 11 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | exact | 1 | 11 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | exact | 2 | 111 | 4 | 10 | 0 | 0 | 0 | 0.091319 | 0.046218 | [0.058259, 0.124380] | 0.303158 |
| confirmatory | exact | 2 | 111 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | exact | 2 | 111 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | exact | 2 | 111 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | exact | 3 | 1111 | 4 | 10 | 0 | 0 | 0 | 0.880382 | 0.086973 | [0.818170, 0.942594] | 0.776358 |
| confirmatory | exact | 3 | 1111 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | exact | 3 | 1111 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | exact | 3 | 1111 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | exact | 4 | 11111 | 4 | 10 | 0 | 0 | 0 | 0.968229 | 0.046950 | [0.934645, 1.001813] | 7.160434 |
| confirmatory | exact | 4 | 11111 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | exact | 4 | 11111 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | exact | 4 | 11111 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 16 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 16 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 16 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 16 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 32 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 32 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 32 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 32 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 64 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 64 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 64 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 64 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 128 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 128 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 128 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 128 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 256 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 256 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 256 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 256 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 512 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 512 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 512 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 512 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 1024 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 1024 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 1024 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 1 | 1024 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 16 | 4 | 10 | 0 | 0 | 0 | 0.100868 | 0.050513 | [0.064736, 0.137000] | 0.287971 |
| confirmatory | gaussian | 2 | 16 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 16 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 16 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 32 | 4 | 10 | 0 | 0 | 0 | 0.101389 | 0.041354 | [0.071808, 0.130969] | 0.305331 |
| confirmatory | gaussian | 2 | 32 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 32 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 32 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 64 | 4 | 10 | 0 | 0 | 0 | 0.093924 | 0.035818 | [0.068302, 0.119545] | 0.339803 |
| confirmatory | gaussian | 2 | 64 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 64 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 64 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 128 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 128 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 128 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 128 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 256 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 256 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 256 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 256 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 512 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 512 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 512 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 512 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 1024 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 1024 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 1024 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 2 | 1024 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 16 | 4 | 10 | 0 | 0 | 0 | 0.159896 | 0.046732 | [0.126468, 0.193323] | 0.594341 |
| confirmatory | gaussian | 3 | 16 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 16 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 16 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 32 | 4 | 10 | 0 | 0 | 0 | 0.215278 | 0.033032 | [0.191650, 0.238906] | 0.738412 |
| confirmatory | gaussian | 3 | 32 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 32 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 32 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 64 | 4 | 10 | 0 | 0 | 0 | 0.307812 | 0.058032 | [0.266301, 0.349324] | 1.022043 |
| confirmatory | gaussian | 3 | 64 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 64 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 64 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 128 | 4 | 10 | 0 | 0 | 0 | 0.450694 | 0.059261 | [0.408305, 0.493084] | 1.591341 |
| confirmatory | gaussian | 3 | 128 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 128 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 128 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 256 | 4 | 10 | 0 | 0 | 0 | 0.684028 | 0.083634 | [0.624204, 0.743852] | 2.735268 |
| confirmatory | gaussian | 3 | 256 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 256 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 256 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 512 | 4 | 10 | 0 | 0 | 0 | 0.833681 | 0.090373 | [0.769036, 0.898325] | 5.034882 |
| confirmatory | gaussian | 3 | 512 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 512 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 512 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 1024 | 4 | 10 | 0 | 0 | 0 | 0.902431 | 0.059659 | [0.859756, 0.945105] | 9.650288 |
| confirmatory | gaussian | 3 | 1024 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 1024 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 3 | 1024 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 16 | 4 | 10 | 0 | 0 | 0 | 0.222569 | 0.032959 | [0.198994, 0.246145] | 3.247227 |
| confirmatory | gaussian | 4 | 16 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 16 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 16 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 32 | 4 | 10 | 0 | 0 | 0 | 0.237500 | 0.033573 | [0.213485, 0.261515] | 4.769778 |
| confirmatory | gaussian | 4 | 32 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 32 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 32 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 64 | 4 | 10 | 0 | 0 | 0 | 0.310937 | 0.037230 | [0.284306, 0.337569] | 7.618585 |
| confirmatory | gaussian | 4 | 64 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 64 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 64 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 128 | 4 | 10 | 0 | 0 | 0 | 0.419444 | 0.036639 | [0.393236, 0.445652] | 13.397740 |
| confirmatory | gaussian | 4 | 128 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 128 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 128 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 256 | 4 | 10 | 0 | 0 | 0 | 0.593229 | 0.076861 | [0.538250, 0.648208] | 24.749246 |
| confirmatory | gaussian | 4 | 256 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 256 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 256 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 512 | 4 | 10 | 0 | 0 | 0 | 0.789062 | 0.089981 | [0.724698, 0.853427] | 48.061130 |
| confirmatory | gaussian | 4 | 512 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 512 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 512 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 1024 | 4 | 10 | 0 | 0 | 0 | 0.896528 | 0.066237 | [0.849148, 0.943907] | 93.969961 |
| confirmatory | gaussian | 4 | 1024 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 1024 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | gaussian | 4 | 1024 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 16 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 16 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 16 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 16 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 32 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 32 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 32 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 32 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 64 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 64 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 64 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 64 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 128 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 128 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 128 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 128 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 256 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 256 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 256 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 256 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 512 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 512 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 512 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 512 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 1024 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 1024 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 1024 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 1 | 1024 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 16 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 16 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 16 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 16 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 32 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 32 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 32 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 32 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 64 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 64 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 64 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 64 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 128 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 128 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 128 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 128 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 256 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 256 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 256 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 256 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 512 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 512 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 512 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 512 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 1024 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 1024 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 1024 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 2 | 1024 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 16 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 16 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 16 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 16 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 32 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 32 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 32 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 32 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 64 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 64 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 64 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 64 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 128 | 4 | 10 | 0 | 0 | 0 | 0.188542 | 0.038623 | [0.160914, 0.216169] | 0.380109 |
| confirmatory | recursive_ts | 3 | 128 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 128 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 128 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 256 | 4 | 10 | 0 | 0 | 0 | 0.555903 | 0.083773 | [0.495979, 0.615827] | 0.556741 |
| confirmatory | recursive_ts | 3 | 256 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 256 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 256 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 512 | 4 | 10 | 0 | 0 | 0 | 0.771701 | 0.108948 | [0.693770, 0.849633] | 1.066060 |
| confirmatory | recursive_ts | 3 | 512 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 512 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 512 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 1024 | 4 | 10 | 0 | 0 | 0 | 0.827257 | 0.094267 | [0.759827, 0.894687] | 2.068466 |
| confirmatory | recursive_ts | 3 | 1024 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 1024 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 3 | 1024 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 16 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 16 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 16 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 16 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 32 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 32 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 32 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 32 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 64 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 64 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 64 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 64 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 128 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 128 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 128 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 128 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 256 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 256 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 256 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 256 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 512 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 512 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 512 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 512 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 1024 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 1024 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 1024 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | recursive_ts | 4 | 1024 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 16 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 16 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 16 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 16 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 32 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 32 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 32 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 32 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 64 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 64 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 64 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 64 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 128 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 128 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 128 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 128 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 256 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 256 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 256 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 256 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 512 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 512 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 512 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 512 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 1024 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 1024 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 1024 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 1 | 1024 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 16 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 16 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 16 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 16 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 32 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 32 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 32 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 32 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 64 | 4 | 10 | 0 | 0 | 0 | 0.086111 | 0.042314 | [0.055843, 0.116379] | 0.271335 |
| confirmatory | ts | 2 | 64 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 64 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 64 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 128 | 4 | 10 | 0 | 0 | 0 | 0.073785 | 0.048901 | [0.038805, 0.108764] | 0.295932 |
| confirmatory | ts | 2 | 128 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 128 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 128 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 256 | 4 | 10 | 0 | 0 | 0 | 0.074479 | 0.039245 | [0.046407, 0.102551] | 0.340613 |
| confirmatory | ts | 2 | 256 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 256 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 256 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 512 | 4 | 10 | 0 | 0 | 0 | 0.072049 | 0.047420 | [0.038129, 0.105969] | 0.450541 |
| confirmatory | ts | 2 | 512 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 512 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 512 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 1024 | 4 | 10 | 0 | 0 | 0 | 0.077257 | 0.044196 | [0.045643, 0.108871] | 0.715036 |
| confirmatory | ts | 2 | 1024 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 1024 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 2 | 1024 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 16 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 16 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 16 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 16 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 32 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 32 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 32 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 32 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 64 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 64 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 64 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 64 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 128 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 128 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 128 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 128 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 256 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 256 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 256 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 256 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 512 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 512 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 512 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 512 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 1024 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 1024 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 1024 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 3 | 1024 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 16 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 16 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 16 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 16 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 32 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 32 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 32 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 32 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 64 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 64 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 64 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 64 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 128 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 128 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 128 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 128 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 256 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 256 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 256 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 256 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 512 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 512 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 512 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 512 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 1024 | 4 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 1024 | 8 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 1024 | 16 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| confirmatory | ts | 4 | 1024 | 32 | 0 | 0 | 10 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | exact | 1 | 11 | 4 | 3 | 0 | 0 | 0 | 0.055556 | 0.048113 | [-0.063972, 0.175083] | 0.497594 |
| pilot | exact | 1 | 11 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | exact | 1 | 11 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | exact | 1 | 11 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | exact | 2 | 111 | 4 | 3 | 0 | 0 | 0 | 0.055556 | 0.048113 | [-0.063972, 0.175083] | 0.595798 |
| pilot | exact | 2 | 111 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | exact | 2 | 111 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | exact | 2 | 111 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | exact | 3 | 1111 | 4 | 3 | 0 | 0 | 0 | 0.880787 | 0.066208 | [0.716304, 1.045270] | 0.816819 |
| pilot | exact | 3 | 1111 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | exact | 3 | 1111 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | exact | 3 | 1111 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | exact | 4 | 11111 | 4 | 3 | 0 | 0 | 0 | 0.992477 | 0.002652 | [0.985889, 0.999065] | 7.343096 |
| pilot | exact | 4 | 11111 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | exact | 4 | 11111 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | exact | 4 | 11111 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 16 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 16 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 16 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 16 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 32 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 32 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 32 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 32 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 64 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 64 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 64 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 64 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 128 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 128 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 128 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 128 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 256 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 256 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 256 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 256 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 512 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 512 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 512 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 512 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 1024 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 1024 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 1024 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 1 | 1024 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 16 | 4 | 3 | 0 | 0 | 0 | 0.074074 | 0.053941 | [-0.059933, 0.208081] | 0.291501 |
| pilot | gaussian | 2 | 16 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 16 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 16 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 32 | 4 | 3 | 0 | 0 | 0 | 0.059028 | 0.052973 | [-0.072574, 0.190630] | 0.301820 |
| pilot | gaussian | 2 | 32 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 32 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 32 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 64 | 4 | 3 | 0 | 0 | 0 | 0.058449 | 0.051218 | [-0.068793, 0.185691] | 0.338352 |
| pilot | gaussian | 2 | 64 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 64 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 64 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 128 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 128 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 128 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 128 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 256 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 256 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 256 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 256 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 512 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 512 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 512 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 512 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 1024 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 1024 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 1024 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 2 | 1024 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 16 | 4 | 3 | 0 | 0 | 0 | 0.137153 | 0.016561 | [0.096009, 0.178297] | 0.604692 |
| pilot | gaussian | 3 | 16 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 16 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 16 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 32 | 4 | 3 | 0 | 0 | 0 | 0.196759 | 0.053238 | [0.064499, 0.329019] | 0.740537 |
| pilot | gaussian | 3 | 32 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 32 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 32 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 64 | 4 | 3 | 0 | 0 | 0 | 0.258681 | 0.042134 | [0.154005, 0.363356] | 1.045860 |
| pilot | gaussian | 3 | 64 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 64 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 64 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 128 | 4 | 3 | 0 | 0 | 0 | 0.424769 | 0.089107 | [0.203396, 0.646141] | 1.639476 |
| pilot | gaussian | 3 | 128 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 128 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 128 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 256 | 4 | 3 | 0 | 0 | 0 | 0.725694 | 0.058412 | [0.580580, 0.870809] | 2.906615 |
| pilot | gaussian | 3 | 256 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 256 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 256 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 512 | 4 | 3 | 0 | 0 | 0 | 0.873264 | 0.057160 | [0.731259, 1.015269] | 6.004216 |
| pilot | gaussian | 3 | 512 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 512 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 512 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 1024 | 4 | 3 | 0 | 0 | 0 | 0.904514 | 0.039091 | [0.807398, 1.001630] | 11.134058 |
| pilot | gaussian | 3 | 1024 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 1024 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 3 | 1024 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 16 | 4 | 3 | 0 | 0 | 0 | 0.241319 | 0.051237 | [0.114029, 0.368610] | 3.247010 |
| pilot | gaussian | 4 | 16 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 16 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 16 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 32 | 4 | 3 | 0 | 0 | 0 | 0.221644 | 0.042608 | [0.115790, 0.327497] | 4.764451 |
| pilot | gaussian | 4 | 32 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 32 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 32 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 64 | 4 | 3 | 0 | 0 | 0 | 0.288773 | 0.029785 | [0.214777, 0.362769] | 7.571306 |
| pilot | gaussian | 4 | 64 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 64 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 64 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 128 | 4 | 3 | 0 | 0 | 0 | 0.398727 | 0.049237 | [0.276404, 0.521049] | 13.193473 |
| pilot | gaussian | 4 | 128 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 128 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 128 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 256 | 4 | 3 | 0 | 0 | 0 | 0.638889 | 0.067664 | [0.470789, 0.806989] | 24.570293 |
| pilot | gaussian | 4 | 256 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 256 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 256 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 512 | 4 | 3 | 0 | 0 | 0 | 0.801505 | 0.041243 | [0.699044, 0.903965] | 46.961412 |
| pilot | gaussian | 4 | 512 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 512 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 512 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 1024 | 4 | 3 | 0 | 0 | 0 | 0.898727 | 0.015168 | [0.861044, 0.936410] | 92.459495 |
| pilot | gaussian | 4 | 1024 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 1024 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | gaussian | 4 | 1024 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 16 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 16 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 16 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 16 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 32 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 32 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 32 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 32 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 64 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 64 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 64 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 64 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 128 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 128 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 128 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 128 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 256 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 256 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 256 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 256 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 512 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 512 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 512 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 512 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 1024 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 1024 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 1024 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 1 | 1024 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 16 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 16 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 16 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 16 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 32 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 32 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 32 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 32 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 64 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 64 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 64 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 64 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 128 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 128 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 128 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 128 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 256 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 256 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 256 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 256 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 512 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 512 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 512 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 512 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 1024 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 1024 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 1024 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 2 | 1024 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 16 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 16 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 16 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 16 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 32 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 32 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 32 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 32 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 64 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 64 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 64 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 64 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 128 | 4 | 3 | 0 | 0 | 0 | 0.179398 | 0.031073 | [0.102203, 0.256593] | 0.454027 |
| pilot | recursive_ts | 3 | 128 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 128 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 128 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 256 | 4 | 3 | 0 | 0 | 0 | 0.542245 | 0.027469 | [0.474004, 0.610487] | 0.567794 |
| pilot | recursive_ts | 3 | 256 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 256 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 256 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 512 | 4 | 3 | 0 | 0 | 0 | 0.760417 | 0.121862 | [0.457670, 1.063163] | 1.374220 |
| pilot | recursive_ts | 3 | 512 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 512 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 512 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 1024 | 4 | 3 | 0 | 0 | 0 | 0.816551 | 0.065705 | [0.653317, 0.979785] | 2.485954 |
| pilot | recursive_ts | 3 | 1024 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 1024 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 3 | 1024 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 16 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 16 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 16 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 16 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 32 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 32 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 32 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 32 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 64 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 64 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 64 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 64 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 128 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 128 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 128 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 128 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 256 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 256 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 256 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 256 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 512 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 512 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 512 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 512 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 1024 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 1024 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 1024 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | recursive_ts | 4 | 1024 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 16 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 16 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 16 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 16 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 32 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 32 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 32 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 32 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 64 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 64 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 64 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 64 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 128 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 128 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 128 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 128 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 256 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 256 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 256 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 256 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 512 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 512 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 512 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 512 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 1024 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 1024 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 1024 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 1 | 1024 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 16 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 16 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 16 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 16 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 32 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 32 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 32 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 32 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 64 | 4 | 3 | 0 | 0 | 0 | 0.052662 | 0.045813 | [-0.061152, 0.166476] | 0.266369 |
| pilot | ts | 2 | 64 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 64 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 64 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 128 | 4 | 3 | 0 | 0 | 0 | 0.060185 | 0.052582 | [-0.070447, 0.190818] | 0.294202 |
| pilot | ts | 2 | 128 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 128 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 128 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 256 | 4 | 3 | 0 | 0 | 0 | 0.048611 | 0.042134 | [-0.056065, 0.153287] | 0.355014 |
| pilot | ts | 2 | 256 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 256 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 256 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 512 | 4 | 3 | 0 | 0 | 0 | 0.058449 | 0.051218 | [-0.068793, 0.185691] | 0.449401 |
| pilot | ts | 2 | 512 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 512 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 512 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 1024 | 4 | 3 | 0 | 0 | 0 | 0.059606 | 0.051803 | [-0.069089, 0.188302] | 0.799671 |
| pilot | ts | 2 | 1024 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 1024 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 2 | 1024 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 16 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 16 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 16 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 16 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 32 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 32 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 32 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 32 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 64 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 64 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 64 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 64 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 128 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 128 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 128 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 128 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 256 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 256 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 256 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 256 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 512 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 512 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 512 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 512 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 1024 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 1024 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 1024 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 3 | 1024 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 16 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 16 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 16 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 16 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 32 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 32 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 32 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 32 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 64 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 64 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 64 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 64 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 128 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 128 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 128 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 128 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 256 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 256 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 256 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 256 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 512 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 512 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 512 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 512 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 1024 | 4 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 1024 | 8 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 1024 | 16 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |
| pilot | ts | 4 | 1024 | 32 | 0 | 0 | 3 | 0 | null | null | null (n=0 insufficient) | null |

## Matched order deltas

For each seed, G(M,H)=A(M+1,H)-A(M,H) is emitted only where phase, method, H, N, seed, data seed, and initialization seed match.

| Phase | Method | M→M+1 | H | N | matched n | Mean delta | SD | 95% CI |
|---|---|---:|---:|---:|---:|---:|---:|---|
| confirmatory | gaussian | 2→3 | 16 | 4 | 10 | 0.059028 | 0.042863 | [0.028367, 0.089688] |
| confirmatory | gaussian | 2→3 | 32 | 4 | 10 | 0.113889 | 0.037506 | [0.087061, 0.140717] |
| confirmatory | gaussian | 2→3 | 64 | 4 | 10 | 0.213889 | 0.047972 | [0.179574, 0.248203] |
| confirmatory | gaussian | 3→4 | 16 | 4 | 10 | 0.062674 | 0.041339 | [0.033103, 0.092244] |
| confirmatory | gaussian | 3→4 | 32 | 4 | 10 | 0.022222 | 0.021338 | [0.006959, 0.037486] |
| confirmatory | gaussian | 3→4 | 64 | 4 | 10 | 0.003125 | 0.040350 | [-0.025738, 0.031988] |
| confirmatory | gaussian | 3→4 | 128 | 4 | 10 | -0.031250 | 0.055187 | [-0.070725, 0.008225] |
| confirmatory | gaussian | 3→4 | 256 | 4 | 10 | -0.090799 | 0.037851 | [-0.117874, -0.063723] |
| confirmatory | gaussian | 3→4 | 512 | 4 | 10 | -0.044618 | 0.057894 | [-0.086030, -0.003206] |
| confirmatory | gaussian | 3→4 | 1024 | 4 | 10 | -0.005903 | 0.030471 | [-0.027699, 0.015893] |
| pilot | gaussian | 2→3 | 16 | 4 | 3 | 0.063079 | 0.053011 | [-0.068618, 0.194775] |
| pilot | gaussian | 2→3 | 32 | 4 | 3 | 0.137731 | 0.035678 | [0.049094, 0.226369] |
| pilot | gaussian | 2→3 | 64 | 4 | 3 | 0.200231 | 0.063012 | [0.043688, 0.356775] |
| pilot | gaussian | 3→4 | 16 | 4 | 3 | 0.104167 | 0.062596 | [-0.051344, 0.259677] |
| pilot | gaussian | 3→4 | 32 | 4 | 3 | 0.024884 | 0.013146 | [-0.007774, 0.057542] |
| pilot | gaussian | 3→4 | 64 | 4 | 3 | 0.030093 | 0.034080 | [-0.054573, 0.114758] |
| pilot | gaussian | 3→4 | 128 | 4 | 3 | -0.026042 | 0.093621 | [-0.258629, 0.206545] |
| pilot | gaussian | 3→4 | 256 | 4 | 3 | -0.086806 | 0.013559 | [-0.120492, -0.053119] |
| pilot | gaussian | 3→4 | 512 | 4 | 3 | -0.071759 | 0.016862 | [-0.113650, -0.029868] |
| pilot | gaussian | 3→4 | 1024 | 4 | 3 | -0.005787 | 0.031266 | [-0.083463, 0.071888] |

## Remaining blockers

- Skipped candidates remain in the matrix ledger with explicit reasons; see the skip distribution and run JSON files.
- The existing associative-recall generators define exactly four bindings. N=8,16,32 would require a new task definition and new dataset parameters, which are outside this collection's authorization.
- Method order/width limits are recorded from the current Gaussian, TS, and recursive TS implementations.
- Some compressed methods cannot fit their exact retained components within the requested H without padding.
- The audited source task has no validation split; validation metrics remain null with this reason in each run record.

## Reproduction commands

```powershell
python -m experiments.sweep.run --core-pilot
python -m experiments.sweep.run --phase pilot --resume
python -m experiments.sweep.run --phase confirmatory --resume
python -m experiments.sweep.aggregate
python -m experiments.sweep.verify
```
