# Experiment register

This register separates completed evidence from planned or blocked experiments.

## Completed

| ID | Experiment | Result | Interpretation |
|---|---|---|---|
| IOS-BASE-01 | Pinned 26-stage baseline, run 1 | 24 PASS, 1 FAIL, 1 INFO | Queue, runner pin, sanitization, and local workflow completed once. |
| IOS-BASE-02 | Same baseline, run 2 | 24 PASS, 1 FAIL, 1 INFO | Repeated behavior; no new profile or workload. |
| IOS-BASE-03 | Same baseline, run 3 | 24 PASS, 1 FAIL, 1 INFO | Node worker harness failure recurred; local Git workflow passed again. |
| IOS-GIT-01 | Local Git init, stage, commit, log | PASS in three baseline runs | Confirms this local workflow only. No remote transport tested. |
| IOS-NODE-WT-01 | `node -e` worker smoke test through audit harness | FAIL in all three runs | Separate operator interactive check passed once; sanitized reports omit raw failure output. Cause unknown. |
| IOS-API-01 | GitHub issue worker API lifecycle | PASS for three baseline jobs | Confirms fixed repository API calls using configured local worker credentials; says nothing about other destinations. |
| IOS-ADV-01 | Advanced FIR, FFT, JSON, SQLite, file/hash pilot | 18/18 PASS in job #4 | Correctness checks passed; per-sample medians and spreads are descriptive for one run. See advanced pilot report. |

## Prepared or queued

| ID | Experiment | Scope / guardrail | State |
|---|---|---|---|
| IOS-ADV-02 | Independent repeat of the exact advanced profile | Same pinned runner, deterministic input and task order; one worker at a time | Queued as job #5. |
| IOS-NODE-WT-02 | Worker message + exit + timeout + status diagnosis | Small allowlisted script, bounded timeout, no arbitrary issue payload | Not implemented. Requires reviewed pinned profile revision. |
| IOS-DEP-01 | Python/Node dependency compatibility | Exact pinned package and offline fixture first; no implicit install from issue | Not run. |
| IOS-NET-01 | Fixed-host DNS/TLS/HTTP behavior | Explicit host allowlist and synthetic payloads; exclude credentials | Not run. |
| IOS-MEM-01 | Peak process/app memory | Validate measurement source before collecting | Not run. |
| IOS-BG-01 | Foreground and interruption recovery | Short supervised test with disposable checkpoint data | Not run. |
| REF-LINUX-01 | Native Linux comparison | Same script/input/validation, separate native target | No reference data available. |
| REF-ANDROID-01 | Android comparison | Same script/input/validation, record runtime/OS/device | No reference data available. |

## Data quality notes

The three baseline jobs use fixed runtime order, one device, no thermal or power-state control, and short WASI timing intervals. The advanced pilot uses one deterministic shuffled order and a single session. Large SQLite and FFT samples and some file samples varied substantially. A second run is needed before explaining those differences. Do not turn the existing pilot table into a universal language ranking.
