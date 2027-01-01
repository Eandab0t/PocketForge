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
| IOS-API-01 | GitHub issue worker API lifecycle | PASS for baseline and advanced jobs | Confirms fixed repository API calls using configured local worker credentials; says nothing about other destinations. |
| IOS-ADV-01 | Advanced FIR, FFT, JSON, SQLite, file/hash pilot | 18/18 PASS in job #4 | Correctness checks passed; per-sample timings recorded. |
| IOS-ADV-02 | Exact advanced profile repeat | 18/18 PASS in job #5 | Many larger CPU/JSON medians were similar; tiny file and parts of SQLite remain variable. |
| IOS-BG-PILOT-01 | Five-minute BatteryBot V5 background audio trial | PASS (operator-reported smoke test) | [Pilot report](../reports/2026-12-31-background-audio-pilot.md); individual lock/music conditions and continuous execution not independently logged. |
| IOS-BG-MUSIC-01 | BatteryBot V5 coexistence with music during screen-off/on transitions | PASS (operator-reported) | [Follow-up observation](../reports/2026-12-31-background-audio-pilot.md#follow-up-observation-music-coexistence); duration, app, transition details and continuous connectivity not instrumented. |
| IOS-BG-PROBE-01 | Mobile Probe V1, 30 min mixed-use multitasking | PASS for observed samples and network requests | [Instrumented report](../reports/2026-12-31-mobile-probe-30min.md): 31/31 samples, 10/10 requests, 50% to 45%, nominal thermal readings. Operator reports gaming, browsing, Discord and music; screen timeline unlogged; network cadence 6 min instead of 5. |

| IOS-BG-WORK-PILOT-01 | 3-second hashing bursts, partial 60 min trial | 11 observed bursts completed; operator stopped early | [Report](../reports/2026-12-31-mobile-probe-work-pilot.md): 603 s recorded, 82.53 GB cumulative in-memory hashing, median 2.53 GB/s, 45% reported charge throughout; no end record or independent digest validation. |

| IOS-HTTP-LOCAL-01 | EanHost iOS V3 loopback dashboard | PASS (screenshot + operator report) | [Pilot report](../reports/2026-12-31-ios-http-server-pilot.md): 1159 s uptime, 58 requests, sample 232, fresh data, nominal thermal. LAN/locked-screen inbound requests not yet verified. |

| IOS-HTTP-SOAK-01/02 | V3 hour and 15-minute loopback runs | PASS for recorded samples and normal completion | [Report](../reports/2027-01-01-mobile-controller-and-runtime-benchmarks.md): 902 samples, zero missed slots, 216/217 HTTP 200. |
| IOS-HTTP-V4-01/02 | V4 15-minute and hour loopback runs | PASS for recorded samples and normal completion | [Report](../reports/2027-01-01-mobile-controller-and-runtime-benchmarks.md): 902 samples, zero missed slots, 50/51 HTTP 200; native battery steps observed at 5 pp. |
| IOS-CTRL-COOP-01 | Controller Alpha 0.1 cooperative lifecycle | PASS | [Report](../reports/2027-01-01-mobile-controller-and-runtime-benchmarks.md): 1085 ticks, zero recorded missed ticks, independent service stop within shared interpreter. |
| IOS-LANG-01 | Sequential integer recurrence across four runtimes | PASS for reported checksums | [Report](../reports/2027-01-01-mobile-controller-and-runtime-benchmarks.md): 36/36 matches; timing limitations, no concurrent runtime claim. |
| IOS-RELAY-01 | Relay command availability | INFO | Command recognized; not enabled or tested. |

| IOS-CTRL-COOP-02 | Alpha 0.2 built-in lifecycle/soak and cooperative recurrence | PASS for reported checks | [Report](../reports/2027-01-01-mobile-controller-and-runtime-benchmarks.md#ios-ctrl-coop-02-alpha-02-built-in-soak-and-cooperative-benchmark): 7/7 checks, 9/9 checksums, zero reported missed slots; active timing not matched scheduler overhead. |

## Next experiments

| ID | Experiment | Scope / guardrail | State |
|---|---|---|---|
| IOS-NODE-WT-02 | Worker message + exit + timeout + status diagnosis | Small allowlisted script, bounded timeout, no arbitrary issue payload | Requires a reviewed pinned worker profile revision. |
| IOS-FILE-02 | Split file setup/write/read/hash timings | Synthetic 8 KiB, 64 KiB, and 256 KiB fixtures; separate file creation, data write/read, hashing; no fsync claim | Needs profile design and review. |
| IOS-SQL-02 | SQLite insert/query repeat with explicit transaction policy | Same deterministic values; separately report setup and timed inserts/query | Needs profile design and review. |
| IOS-DEP-01 | Python/Node dependency compatibility | Exact pinned package and offline fixture first; no implicit install from issue | Not run. |
| IOS-NET-01 | Fixed-host DNS/TLS/HTTP behavior | Explicit host allowlist and synthetic payloads; exclude credentials | Not run. |
| IOS-MEM-01 | Peak process/app memory | Validate measurement source before collecting | Not run. |
| IOS-BG-01 | Controlled background and interruption recovery | Matched audio-on/off supervised trials, disposable checkpoint data, separate music and lock outcomes, battery/thermal stop rules | Not run; preliminary IOS-BG-PILOT-01 reported successful. |
| IOS-BG-ENERGY-01/02 | Exploratory drain and matched battery comparison | [Energy protocol](../methodology/background-power.md); unplugged, compare matched sessions | Preliminary mixed-use reading collected in IOS-BG-PROBE-01; idle and matched comparison pending. |
| IOS-BG-WORK-01 | Background useful-work throughput | [Workload protocol](../methodology/background-power.md); bounded duty cycles, correctness and thermal stop conditions | Preliminary hashing throughput recorded in IOS-BG-WORK-PILOT-01; matched trials and correctness validation pending. |
| REF-LINUX-01 | Native Linux comparison | Same script/input/validation, separate native target | Preliminary native Linux scalar recurrence reference in IOS-LANG-01; matched broader tests pending. |
| REF-ANDROID-01 | Android comparison | Same script/input/validation, record runtime/OS/device | No reference data available. |

| IOS-LAN-01 | Trusted LAN read-only HTTP while locked | Independent client, correlate client/server timestamps; no public exposure | Not run. |
| IOS-CTRL-INDEP-01 | Independent runtime lifecycle | Bounded synthetic jobs, concurrent progress, individual stop, timeout/recovery; no live credentials | Not run. |

## Data quality notes

The baseline uses one device, no thermal or power-state control, and short WASI timing intervals. The two advanced runs use the same deterministic task order and one session each. They confirm basic test correctness and show some consistent medians, but small file timing and some SQLite samples vary. A future comparison should preserve every valid sample and report median, spread, sample count, target, warm-up policy, and correctness. Do not turn this pilot into a universal language ranking.
