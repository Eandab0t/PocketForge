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
| IOS-API-01 | GitHub issue worker API lifecycle | PASS for three jobs | Confirms fixed repository API calls using configured local worker credentials; says nothing about other destinations. |

## Prepared or blocked

| ID | Experiment | Scope / guardrail | State |
|---|---|---|---|
| IOS-ADV-01 | FIR reduction, NumPy FFT round trip, JSON, SQLite, binary file/hash | Existing `advanced-pilot.py`; deterministic synthetic inputs; three sizes, five validated samples, randomized task order; no network or credentials | Prepared. Job #4 is open, but the active v1 phone worker does not accept its schema. |
| IOS-NODE-WT-02 | Worker message + exit + timeout + status diagnosis | Small allowlisted script, bounded timeout, no arbitrary issue payload | Not implemented. Requires reviewed pinned profile revision. |
| IOS-DEP-01 | Python/Node dependency compatibility | Exact pinned package and offline fixture first; no implicit install from issue | Not run. |
| IOS-NET-01 | Fixed-host DNS/TLS/HTTP behavior | Explicit host allowlist and synthetic payloads; exclude credentials | Not run. |
| IOS-MEM-01 | Peak process/app memory | Validate measurement source before collecting | Not run. |
| IOS-BG-01 | Foreground and interruption recovery | Short supervised test with disposable checkpoint data | Not run. |
| REF-LINUX-01 | Native Linux comparison | Same script/input/validation, separate native target | No reference data available. |
| REF-ANDROID-01 | Android comparison | Same script/input/validation, record runtime/OS/device | No reference data available. |

## Data quality notes

The three baseline jobs use fixed runtime order, one device, no thermal or power-state control, and short WASI timing intervals. The reported medians are descriptive only. A future comparison should preserve every valid sample and report median, spread, sample count, target, warm-up policy, and correctness. Do not turn the existing pilot table into a universal language ranking.
