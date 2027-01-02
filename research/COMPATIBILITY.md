# iOS development compatibility matrix

**Evidence snapshot:** three completed runs of the same pinned baseline profile on one iPhone 14 Pro Max (iPhone15,3), plus operator-provided interactive smoke-test excerpts. This is a compatibility matrix, not an exhaustive certification.

| Area | Current status | Evidence and limit | Next useful check |
|---|---|---|---|
| a-Shell | Confirmed usable for tested local commands | Python, Node, Clang/WASI, Git, and Ripgrep were exercised through its embedded command environment. Exact app build remains unrecorded. | Record app build and repeat a clean-launch smoke test. |
| Codex | Basic use confirmed | Codex 0.160.0 authenticated; local file read and WASM execution worked. Inference used a remote provider. | Keep local command execution and provider/network behavior as separate measurements. |
| Python | Basic runtime confirmed | Python 3.13.1+; scalar checksums, threads, SQLite, file I/O, JSON, compression, and hash passed. `os.cpu_count()` returned 1. | Package install/import compatibility; matched DSP and serialization workloads. |
| NumPy | Basic vector runtime confirmed | NumPy 2.3.1; vector checksums matched scalar results. NumPy includes allocation, vectorized operations, and reduction, so it is not the same execution path as a scalar loop. | FFT/FIR pilot and memory measurement; report library and array allocation separately. |
| Node.js | Basic runtime confirmed | Node 26.12.1, npm 11.20.0; scalar checksums and SHA-256 passed; `os.cpus().length` returned 6. | npm dependency install and local package compatibility; reconcile CPU metadata only as a reporting question. |
| Node worker threads | Inconclusive / harness failure reproduced | Automated harness marked the worker-thread command FAIL in all three runs; a separate interactive check printed WORKER PASS once. Raw stderr/status was not uploaded. | Add a fixed-file script with explicit message, exit, timeout, and status checks in a future pinned profile. |
| C and C++ | WASI path confirmed; native path untested | Clang 22.1.8 compiled and ran WASI smoke workloads. Target was `wasm32-unknown-wasip1`, not ARM64. | Measure compile, startup, and batched runtime independently; compare native Linux separately. |
| WASI | Smoke execution confirmed | Both C and C++ WASI fixtures completed with matching checksums. Timing resolution is coarse for short runs. | Calibrate clock and increase bounded batch duration before interpreting timings. |
| Git | Local commit workflow confirmed | `lg2` init/config/add/status/commit/log passed in all three worker runs. | Test clone/fetch/push only with a disposable public repository and a separately reviewed network procedure. |
| Dependencies | Partial | pip version query passed; npm version passed. No package installation was tested. | Offline import and package-wheel audit, then a deliberate network dependency study. |
| Concurrency | Partial; cooperative lifecycle confirmed | Four Python threads completed a basic smoke test. Alpha 0.1 controller completed 1085 cooperative ticks and stopped one service independently. No OS process isolation, CPU parallelism or mixed-runtime concurrency claim. Node worker behavior is unresolved. | Distinguish thread creation, message delivery, CPU-bound scaling, and process restrictions. |
| Memory | Not measured | No comparable RSS/high-water measurement was collected. | Find a supported measurement source; validate whether it measures process or app memory. |
| Networking | Narrowly confirmed | The GitHub worker completed fixed API calls to claim/report/close issues. General socket, DNS, TLS, relay, and package network behavior were not measured. | Separate networking profiles with explicit hosts and no credential exposure. |
| Background execution | Limited pilot and instrumented mixed-use trial | [IOS-BG-PILOT-01](../reports/2026-12-31-background-audio-pilot.md): five-minute BatteryBot V5 trial with mixable silent native audio reported successful. Follow-up IOS-BG-MUSIC-01 also passed by operator report while playing music and turning the screen off and on. [IOS-BG-PROBE-01](../reports/2026-12-31-mobile-probe-30min.md) recorded 31/31 samples and 10/10 requests over 30 minutes of operator-reported gaming, browsing, Discord and music; exact screen timeline and no-audio control remain absent. | [Controlled energy/workload protocol](../methodology/background-power.md); measure interruptions, battery cost and longer durations; do not assume daemon or worker support. |
| Thermal and energy | Preliminary mixed-use observations | IOS-BG-PROBE-01: 31 nominal thermal samples, reported charge 50% to 45% over 30 min; no app-specific energy or controlled power attribution. | Record visible conditions and stop on heat/warning; do not infer power from elapsed time. |
| Android / Linux comparison | Preliminary Linux scalar reference; Android untested | IOS-LANG-01 includes native Linux timings for the same integer recurrence; hardware and runtime details incomplete. WASI on iOS is not a Linux-native comparison. | Capture equivalent scripts, versions, flags, inputs, and validations on explicitly identified hosts. |

| Lua | Sequential scalar execution confirmed | Lua 5.4.4, 9/9 expected checksums; CPU-clock timings only. | Obtain equivalent wall-clock and startup measurements. |
| Multi-runtime benchmark | Sequential execution confirmed | Python, Node, C/WASM, Lua: 36/36 reported checksums; short C timings include zero; not a general speed ranking. [Report](../reports/2027-01-01-mobile-controller-and-runtime-benchmarks.md). | Calibrate clocks and use bounded longer batches. |
| Local HTTP hosting | Loopback soak confirmed | V3/V4 four sessions, 150 min combined, 1804 samples, zero missed slots; external LAN and locked-screen inbound access untested. | Independent trusted-LAN client test. |
| Battery API | Coarse readings observed | V4 raw values stepped by five percentage points on tested device; manual endpoint readings differ. No app-specific energy measurement. | Matched unplugged control, synchronized manual readings. |
| Relay | Command availability only | Operator transcript returned relay; no activation or connection. | Review installed build, authentication and bounded execution before use. |

## Interpretation rules

- The three baseline runs are repeated observations on one device. They do not establish a population estimate or general performance ranking.
- The NumPy vector test, scalar Python and Node loops, and optimized WASI compiler output have different allocation and optimization behavior.
- Do not compare compiler-generated WASI results with native ARM64 or Linux binaries as if they share a target.
- `cpu_count` values are runtime reports only. They do not establish usable cores, scheduling policy, or parallel speedup.
- A package manager being present does not mean arbitrary dependencies install or run.
- A successful GitHub API transaction does not establish unrestricted network access or safe background operation.

## Upstream implementation notes

The upstream a-Shell Node port documentation describes a specific integration, not necessarily the exact build on this study phone. It reports Node 26.12.1/npm 11.20.0 in full a-Shell, with separate command environments and worker-thread environments. It also documents relevant restrictions: native addons are disabled; Node's WebAssembly and built-in Undici fetch/WebSocket are unavailable in that port; child commands are dispatched through a-Shell's command system rather than OS forks; and only one child command can run at a time. Its simulator and physical-device verification applies to the described upstream build and test fixtures, not automatically to our installed app.

This makes a useful next question more precise: distinguish a Node worker that starts and communicates from CPU parallelism, child-process semantics, and iOS scheduling. The current baseline's command is too small and its sanitized evidence too sparse to diagnose the failure.

Apple documents that iOS background execution is available through selected background modes and scheduled/background task APIs, with the system deciding or limiting execution. A-Shell's generic terminal process is not thereby granted an indefinite background worker. Apple also documents memory-pressure warnings and Jetsam termination; without a validated measurement source on this phone, this project does not assign a process memory limit.

## Primary references

- [a-Shell README](https://github.com/holzschu/a-shell)
- [a-Shell Node port implementation and verification notes](https://github.com/holzschu/a-shell/blob/master/node/README.md)
- [Apple: configuring background execution modes](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes)
- [Apple: choosing background strategies](https://developer.apple.com/documentation/backgroundtasks/choosing-background-strategies-for-your-app)
- [Apple: memory-use guidance](https://developer.apple.com/documentation/xcode/reducing-your-app-s-memory-use)
- [Apple: Jetsam event reports](https://developer.apple.com/documentation/xcode/identifying-high-memory-use-with-jetsam-event-reports)
