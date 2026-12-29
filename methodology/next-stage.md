# Next research stage

The deployed worker currently permits only the pinned baseline, so jobs #2 and #3 are exact repeat runs. Do not mislabel them as new tests or expand permissions to remote shell access. Compare within-run medians and between-run variability, and check whether the Node worker failure recurs.

## Advanced pilot (prepared, not yet run)
[advanced-pilot.py](../tools/advanced-pilot.py) adds data-dependent FIR reductions, FFT reconstruction, JSON serialization, SQLite inserts/queries and binary I/O/hash at three sizes with five timed samples and correctness checks. It is bounded and offline, uses disposable synthetic fixtures, checkpoints each test and shuffles test order deterministically. It is not yet a cross-language benchmark or a complete DSP pipeline. Explicitly report NumPy availability, and note that file I/O is buffered (not durable storage throughput).

Before deploying a new worker: verify script syntax and correctness on a reference host; review timings and memory; add a distinct allowlisted job schema and pin the approved script by hash; require one explicit local update. Do not make the current worker execute arbitrary issue bodies or fetch mutable code from main.

## Further stages
- Matched data-dependent JS and C/C++ WASI kernels with checksums, batched timing and clock resolution calibration.
- Node worker threading: explicit exit/message validation and compare manual versus embedded invocation. Avoid claiming unsupported until replicated.
- Longer sustained workload with bounded duration and thermal stop guidance; no unattended stress or overnight run by default.
- Compare Linux native and WASI baselines separately, record compiler flags and runtime versions.
- Git local workflows, npm and Python dependency compatibility using isolated fixtures and offline tests.
- Background execution reliability and cancellation; distinguish a-Shell Shortcuts from persistent daemon operation.

## Security and operating bounds
The worker only needs Contents read, Issues read/write and Metadata read for this repository. Extra permissions are unnecessary. Keep raw local logs and credentials out of the public repository. Watch mode is capped at three jobs or a 20-minute polling window; no guaranteed background execution on iOS. Review and revoke the token when no longer needed.
