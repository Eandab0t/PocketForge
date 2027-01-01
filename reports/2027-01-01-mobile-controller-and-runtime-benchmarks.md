# EanHost mobile server, cooperative controller and runtime benchmarks

Date: 2027-01-01 UTC. Device: operator-reported iPhone 14 Pro Max (iPhone15,3), a-Shell; Python 3.13.1+. Evidence: original operator-supplied JSONL logs re-parsed, terminal transcript supplied by operator, and desktop reference file. One device; no independent replication. Exact installed a-Shell build and device-side source hashes unverified. Raw private logs, device-specific container paths and screenshots are not published.

## IOS-HTTP-SOAK-01/02 and IOS-HTTP-V4-01/02

All four sessions were loopback only, five-second sampling, native audio enabled, non-simulated per start records. All ended with reason completed, zero missed slots and zero request errors. Every periodic sample reported nominal thermal state, audio playing and non-stale data. Sampled state does not prove uninterrupted audio between samples.

| Session (UTC start) | Version | Elapsed s | Samples | HTTP 200 / total | Max sample gap s | Process CPU s | Log bytes |
|---|---|---:|---:|---:|---:|---:|---:|
| 03:54:55 | V3 | 3600.003 | 721 | 84/85 | 5.030437 | 9.997 | 3877050 |
| 04:59:59 | V3 | 900.003 | 181 | 132/132 | 5.002015 | 2.405 | 970225 |
| 07:36:11 | V4 | 900.002655 | 181 | 22/23 | 5.002135 | 2.012590 | 213766 |
| 08:04:35 | V4 | 3600.002852 | 721 | 28/28 | 5.002262 | 11.692611 | 794853 |

The two non-200 responses were HTTP 404, not recorded handler errors. Total 150 minutes across four separate sessions, 1804 samples and 266/268 HTTP 200 responses. Process CPU / elapsed is approximately 0.278%, 0.267%, 0.224%, 0.325% of one core respectively, not device-wide CPU or energy. V4 log size was 78.0% smaller for the 15-minute comparison and 79.5% smaller for the hour comparison; request counts differ. For equal 181 sample counts, sample-record bytes alone fell from 947160 to 208887 (77.95% reduction). Equal 721 sample counts: 3862031 to 789023 (79.57%). Do not infer a matched CPU improvement from different workloads.

### Battery measurement

V3 hour: 563 charging and 158 unplugged samples; 40% to 60%. V3 15 min: unplugged, 60% to 55%. V4 15 min: unplugged, 40% to 35%, manually reported 34% about ten minutes after shutdown; no initial manual reading. V4 hour: all 721 samples unplugged, native 35% to 25%; raw native fractions exhibit five-percentage-point steps. Operator reported use of ChatGPT, iTunes, Reddit and eBay. Manual status-bar readings 33% just before launch and 23% about 51 seconds after completion. Both methods report 10 percentage points of combined phone drain; absolute readings differ by 2 points at the endpoints, which are not simultaneous. Do not interpolate native values or infer a universal API resolution, app-specific energy consumption, or an idle control. First HTTP request in this hour was at 2514.987 s; sampling did not require dashboard requests.

## IOS-CTRL-COOP-01: cooperative service lifecycle

Alpha 0.1 operator-run JSONL: 180 periodic samples, three action records, one normal end; 900.014130 s elapsed. Two services started at UTC 20:00:39.560 and 20:00:40.941; Auditor stopped at 20:07:03.984. Hash worker continued until scheduled controller completion.

| Service | Final ticks | Recorded missed | Step CPU s |
|---|---:|---:|---:|
| Auditor demo | 193 | 0 | 0.004122 |
| Hash worker demo | 892 | 0 | 0.184611 |

1085 total ticks. Controller reported 6.345514 s process CPU (~0.705% single-core equivalent), peak scheduler lateness 53.749667 ms. Battery gauge 80% throughout; charging and low-power states changed, so no energy attribution. These are cooperative services sharing a Python interpreter, not independently isolated OS processes. No evidence of running arbitrary existing bot scripts, hard resource limits, remote control or mixed-language concurrent workloads. Alpha 0.2 persistent panel exists as a separate prototype; its full device lifecycle/soak validation is not established by this log; see the subsequent IOS-CTRL-COOP-02 operator export.

## IOS-CTRL-COOP-02: Alpha 0.2 built-in soak and cooperative benchmark

Operator-pasted panel JSON, last_test UTC 2027-01-01T21:34:51.729Z, mode soak, reason completed. Seven reported checks passed: concurrent progress (6 / 11 cumulative ticks), independent stop (audit stopped, hash progressed), restart (audit resumed), intentional exception containment, SHA-256 fixture, scheduled ten-minute soak progress and missed-slot check (sensor 0, audit 0, hash 0). These are built-in test outcomes, not independently replayed traces. Exact screen state, power/thermal history, full elapsed time, app build and device-side source hashes were not supplied.

The same export contains nine cooperative Python recurrence trials, all matching the expected checksums. The two pasted JSON objects repeat the same nine trials and the previous terminal transcript; count each only once (nine new trials, 45 unique reported phone benchmark trials including IOS-LANG-01).

| Iterations | Cooperative active ms (all three) | Median active ms | Prior direct Python wall ms (median) | Descriptive ratio |
|---:|---|---:|---:|---:|
| 10000 | 3.1532, 8.2740, 3.5168 | 3.5168 | 2.054 | 1.712 |
| 100000 | 49.4423, 51.5363, 42.3393 | 49.4423 | 20.544 | 2.407 |
| 1000000 | 494.0445, 481.7541, 532.3253 | 494.0445 | 203.847 | 2.424 |

The cooperative export labels the metric active_ms, not total completion latency or process CPU time. Ratios are descriptive, not isolated scheduler overhead: exact loop implementation, timing boundaries, chunk sizes, background load, and power state may differ. A matched same-session test should run the identical inner loop in direct and cooperative modes, alternating order, recording active elapsed, total elapsed, process CPU, chunks/yields and scheduler lateness; vary bounded chunk size while checking responsiveness. Keep Python for control until a representative service demonstrates a benefit from another runtime. No evidence of OS process isolation, native crash containment, arbitrary blocking-script safety, or simultaneous mixed-language execution. No raw private transcript published.

## IOS-LANG-01: sequential multi-runtime integer recurrence

Operator terminal transcript UTC 21:21:54, Darwin 27.2.0, iPhone15,3. Python 3.13.1+, Node 26.12.1, Clang 22.1.8 target wasm32-unknown-wasip1, Lua 5.4.4. All four reported exit 0. Each executes recurrence s=(s*1664525+1013904223) mod 2^32, seed 1, for 10k/100k/1M iterations, three repeats per size. All 36 reported results match expected final values 4089345937, 694140833, 366300225 respectively. Python perf_counter, JS performance.now, C CLOCK_MONOTONIC measure elapsed ms; Lua os.clock measures CPU ms and must be kept separate.

| Runtime | Iterations | Three timings (ms) | Median ms |
|---|---:|---|---:|
| Python | 10000 | 2.053, 2.054, 2.207 | 2.054 |
| Python | 100000 | 20.481, 20.544, 20.822 | 20.544 |
| Python | 1000000 | 205.084, 203.847, 203.517 | 203.847 |
| Node | 10000 | 0.736, 0.924, 0.512 | 0.736 |
| Node | 100000 | 5.241, 4.993, 4.989 | 4.993 |
| Node | 1000000 | 49.761, 49.716, 49.793 | 49.761 |
| C/WASM | 10000 | 0.640, 0.320, 0.000 | 0.320 |
| C/WASM | 100000 | 0.080, 0.060, 0.080 | 0.080 |
| C/WASM | 1000000 | 0.500, 0.580, 0.560 | 0.560 |
| Lua CPU | 10000 | 0.301, 0.297, 0.295 | 0.297 |
| Lua CPU | 100000 | 2.979, 2.975, 2.956 | 2.975 |
| Lua CPU | 1000000 | 29.655, 29.650, 29.661 | 29.655 |

Reference Linux native benchmark (operator-supplied desktop file): 27/27 matching checksums, median elapsed ms for 10k/100k/1M: Python 1.296/12.796/130.114; Node 0.457/3.507/1.308; C -O2 0.002/0.015/0.154. Desktop hardware/runtime versions not recorded in that file. Node 1M desktop repeats 9.197/1.308/1.269 ms demonstrate warmup variability. iPhone Node ~4.10x faster than Python on the 1M fixture only. C/WASM reported much shorter timings but zero reading and non-monotonic small-size timings indicate resolution/warmup problems; do not use as a general speedup claim. No startup, memory, energy, network or simultaneous runtime comparison. Native Linux C and iPhone WASM are different targets. Future trials should calibrate clocks, warm up, use longer bounded batches and record all repeats and compile flags, separating startup and execution. Lua needs an equivalent wall clock metric before direct comparison.

## IOS-RELAY-01

Terminal command availability query returned relay. INFO only: command recognized; no relay activation, authentication, connection, independent extension, execution or USB test. Do not expose a public port or enable remote arbitrary execution for this pilot.

## Provenance

SHA-256 of original uploaded log bytes (for private reproducibility, not public raw data):
- V3 hour: b1107903935a5d14d5a0c7ecbc6c2f9da12c0903813ad67c8f3ba29f2181095e
- V3 15 min: 74545e8dee6c82ae7fb77682218d6ee58546d04994eb378d565d770b0809748f
- V4 15 min: d93c7f6489b51d908b24bea917c9a368732585717d77d048cb5d714c0cf16492
- V4 hour: 914b9810f83944ed9851a5136ef0a866679eaef1e89c4f1d4cbdbcafb20040e1
- Controller: 13bb0dc8775630167bf41f743fe977752d983c8d4f1dcf5b2e6666aff939b770
- Desktop benchmark: d7d472ed104e6c5a2415ba1f09dabede8c8c3298cbad8d41ea69ee23e7b93873

## Next gate

Preserve working V4 and controller installation. Validate trusted-LAN locked-screen read-only requests from an independent client, then bounded independent runtime lifecycle (start, concurrent progress, stop one, verify other continues, timeout and recovery) using synthetic fixtures and explicit operator approval. Do not assume Linux process semantics, indefinite background service, or app-store suitability. Stop on thermal warning, unusual heat, low battery or unexpected runtime failure. No live credentials, public exposure or remote command execution.
