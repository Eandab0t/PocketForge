# Benchmark methodology (proposed)

Goal: measure workload-specific mobile development performance rather than equating different execution targets.

## Controls

Record device model, OS, a-Shell build, runtime and compiler versions, available storage, battery state, charging, low-power mode, foreground/background state, and observable thermal conditions. Use only synthetic data. Stop sustained tests if the device overheats or reports a thermal warning.

## Workloads

Pilot light, medium and heavy sizes for integer kernels, numeric arrays, FFT/DSP, JSON parsing and local file I/O. Use matched inputs, algorithms and numerical validation across Python, NumPy, Node and C/C++ WASM. Treat optimized libraries separately from scalar loops. Keep native Linux baselines and WASI comparisons distinct. Separate compile time, startup, steady-state and end-to-end latency. AI latency and remote network latency are separate metrics.

## Timing

Use monotonic clocks; warm up each workload, then collect at least five timed repetitions (prefer ten or more). Alternate runtime order across sessions. Record all valid samples, median, min/max, and sample count; do not hide failures. Use identical validated results before interpreting speed. Report memory metrics only if measurement method is available and comparable. Do not infer energy from elapsed time.

## Data format

Record timestamp, device, runtime, target, workload, size, repetition, duration_ms, output/checksum, exit status, and notes. Label operator-reported versus independently replicated results. Redact identifiers and credentials. No benchmarks have been completed as of v0.3.

## Reliability

Repeat after fresh app launches; test interruptions and recovery using disposable fixtures. Evaluate Git and dependencies separately. Remote operation requires a trusted client, restricted network, and authentication; do not expose command execution to the internet.
