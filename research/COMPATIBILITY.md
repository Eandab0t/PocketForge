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
| Concurrency | Partial | Four Python threads completed a basic correctness smoke test. No throughput or multiprocessing claim. Node worker behavior is unresolved. | Distinguish thread creation, message delivery, CPU-bound scaling, and process restrictions. |
| Memory | Not measured | No comparable RSS/high-water measurement was collected. | Find a supported measurement source; validate whether it measures process or app memory. |
| Networking | Narrowly confirmed | The GitHub worker completed fixed API calls to claim/report/close issues. General socket, DNS, TLS, relay, and package network behavior were not measured. | Separate networking profiles with explicit hosts and no credential exposure. |
| Background execution | Not tested | A foreground run completed. The repository warns iOS may interrupt long-running work. | Short foreground/Shortcuts interruption and recovery study; do not assume persistent daemon support. |
| Thermal and energy | Not measured | No thermal state or energy instrumentation. Three short runs had no controlled power conditions. | Record visible conditions and stop on heat/warning; do not infer power from elapsed time. |
| Android / Linux comparison | Unavailable in this evidence set | No reference Android or Linux run is archived. WASI on iOS is not a Linux-native comparison. | Capture equivalent scripts, versions, flags, inputs, and validations on explicitly identified hosts. |

## Interpretation rules

- The three baseline runs are repeated observations on one device. They do not establish a population estimate or general performance ranking.
- The NumPy vector test, scalar Python and Node loops, and optimized WASI compiler output have different allocation and optimization behavior.
- Do not compare compiler-generated WASI results with native ARM64 or Linux binaries as if they share a target.
- `cpu_count` values are runtime reports only. They do not establish usable cores, scheduling policy, or parallel speedup.
- A package manager being present does not mean arbitrary dependencies install or run.
- A successful GitHub API transaction does not establish unrestricted network access or safe background operation.
