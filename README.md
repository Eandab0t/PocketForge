# Mobile Development Research

Former working title: PocketForge.

Independent, evidence-led research into smartphone-based software development, AI coding agents, and portable execution environments. The initial platform is an iPhone 14 Pro Max (iPhone15,3) running a-Shell and embedded Codex.

**Status:** baseline compatibility and two bounded workload pilot runs completed; controlled performance, memory, energy, thermal, network-stack, and cross-device studies remain open; a bounded background-audio smoke test is operator-confirmed, with controlled background reliability tests still open.

## What is confirmed

- Codex authenticated and ran local commands; inference used a remote provider.
- a-Shell provides Python 3.13.1+, NumPy 2.3.1, Node 26.12.1, Clang 22.1.8, WASI execution, Git via `lg2`, and Ripgrep on the tested phone.
- Python, NumPy, Node, and C/C++ WASI arithmetic fixtures produced matching checksums. These are synthetic smoke tests, not a language ranking.
- Local Git init, staging, commit, and log passed in all three pinned worker runs. Remote Git transport was not tested.
- Python threads, in-memory SQLite, synthetic file I/O, JSON, compression, and hashing passed basic checks.
- The Node worker-thread check failed in the automated harness in all three baseline runs, while a separate interactive check passed once. The available sanitized evidence does not contain the failure output; cause remains unresolved.
- Python and Node report different CPU counts (1 and 6). These values are runtime metadata and do not establish physical core count or parallel performance.
- Clang targets `wasm32-unknown-wasip1`; native ARM64 compilation is not established.
- Three baseline jobs completed (24 PASS, 1 FAIL, 1 INFO each). Two advanced workload jobs each completed 18/18 stages with correctness checks passing. Their timing repeats are similar for many CPU and JSON measurements, while small file and some SQLite measurements vary.

- A five-minute a-Shell BatteryBot V5 background-audio pilot was reported successful by the operator. A subsequent operator report also confirms observed coexistence with music playback during screen-off/on transitions; continuity, transition counts, causality, and longer-duration reliability remain unverified.

- A 30-minute Mobile Probe V1 instrumented trial completed 31/31 scheduled samples and 10/10 observed HTTPS requests with native audio active at all samples. The operator reported gaming, web browsing, Discord and music playback during the run. Battery readings declined from 50% to 45% for combined use; exact screen-state timeline and matched energy control remain unmeasured.

- An operator-shortened 10-minute Mobile Probe V1 light-work trial logged 11 hashing bursts (median 2.53 GB/s on repeated buffers), 11 nominal thermal samples and 4/4 successful HTTPS requests. Battery gauge remained 45%; incremental energy, screen conditions and sustained throughput remain unverified.

- EanHost iOS V3 successfully served a live read-only dashboard on phone loopback; operator screenshot showed 58 requests, 232 samples and 19 minutes of reported uptime. Independent LAN access remains untested.

- Four V3/V4 loopback sessions completed a combined 150 minutes with 1804 samples, zero missed slots and 266/268 HTTP 200 responses (two 404s). V4 hour included operator-reported multitasking; no isolated energy attribution.
- Controller Alpha 0.1 completed 1085 cooperative service ticks in 15 minutes with zero recorded missed ticks; one service stopped independently. Independent OS processes remain untested.
- Sequential Python, Node, C/WASM and Lua integer benchmarks returned 36/36 expected checksums. Relay command presence was observed; remote execution was not tested.

- Controller Alpha 0.2 operator export reports 7/7 lifecycle/soak checks and 9/9 cooperative benchmark checksums; no missed sensor or service slots in the scheduled ten-minute soak. Independent runtime isolation remains untested.

## Research status

- [Evidence and compatibility matrix](research/COMPATIBILITY.md)
- [Roadmap and stopping conditions](research/ROADMAP.md)
- [Experiment register](research/EXPERIMENTS.md)
- [Mobile controller, V4 soak and runtime benchmark report](reports/2027-01-01-mobile-controller-and-runtime-benchmarks.md)
- [iOS localhost HTTP server pilot](reports/2026-12-31-ios-http-server-pilot.md)
- [Short hashing workload pilot](reports/2026-12-31-mobile-probe-work-pilot.md)
- [30-minute instrumented mobile probe](reports/2026-12-31-mobile-probe-30min.md)
- [Background audio pilot](reports/2026-12-31-background-audio-pilot.md)
- [Advanced workload pilot](reports/2026-12-28-advanced-pilot.md)
- [Advanced repeat comparison](reports/2026-12-29-advanced-repeat.md)
- [Baseline reproducibility report](reports/2026-12-28-reproducibility.md)
- [Compatibility report v0.4](reports/2026-12-28-v0.4.md)
- [Git and filesystem evidence](results/2026-12-28-git-filesystem.md)
- [Sanitized device evidence](results/2026-12-28-iphone15-3.md)
- [Background energy and useful-work protocol](methodology/background-power.md)
- [Benchmark methodology](methodology/benchmarking.md)
- [Reproduction instructions](tests/README.md)

## Worker safety and queue state

The v1 worker accepts only the owner-created `[mobile-audit:v1]` baseline profile. The separately reviewed v2 worker accepts only its two pinned schemas: baseline and advanced. Both verify runner pins and never execute issue text as a command. Advanced jobs #4 and #5 completed. The workers share one lock directory; a duplicate-lock condition now prints recovery guidance and never removes a lock it did not acquire. Do not run more than one worker at a time. See [worker setup and constraints](tools/GITHUB-WORKER.md).

Use only the reviewed worker and its exact allowlisted profile. Keep the worker foregrounded; the limited BatteryBot pilot does not establish background execution for this worker. Do not paste tokens into chat or issue bodies, broaden GitHub permissions, or treat issue text as executable instructions.

## Evidence standard

A result confirms only the operation actually tested. PASS, FAIL, ERROR, INFO, INCONCLUSIVE, and NOT TESTED remain distinct. Reports identify operator-supplied evidence and avoid claims of independent replication. Keep private paths, identifiers, credentials, and raw logs out of public artifacts. Stop a phone workload if it becomes hot or reports a thermal warning.

This study builds on [a-Shell](https://github.com/holzschu/a-shell) and [Codex](https://github.com/openai/codex); it makes no world-first or formal security-audit claim.
