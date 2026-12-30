# Advanced workload repeat — job #5

Observation window: December 29, 2026 UTC. [Worker issue and result](https://github.com/Eandab0t/PocketForge/issues/5). [Sanitized machine-readable result](../results/2026-12-29-advanced-job-5.json). The run used the same pinned runner as [job #4](https://github.com/Eandab0t/PocketForge/issues/4): `869c9b5f812c9716ca0c778ccac62b14fb910081`.

Both runs completed **18/18 stages**, all PASS. Each used five timed samples per workload and the same deterministic task order and synthetic input. The table compares per-run medians; it is descriptive, with two runs on one phone and no controlled power or thermal state.

## Median milliseconds (run 1 → run 2)

| Workload | N | Job #4 | Job #5 | Change |
|---|---:|---:|---:|---:|
| Python FIR reduction | 4,096 | 0.515 | 0.534 | +3.7% |
| NumPy FIR reduction | 4,096 | 0.097 | 0.096 | −0.4% |
| NumPy FFT inverse | 4,096 | 0.154 | 0.151 | −1.7% |
| JSON encode/decode | 4,096 | 0.437 | 0.456 | +4.2% |
| SQLite insert/query | 4,096 | 1.540 | 1.634 | +6.2% |
| Binary file read/write/hash | 4,096 | 0.750 | 1.707 | +127.6% |
| Python FIR reduction | 32,768 | 3.836 | 3.902 | +1.7% |
| NumPy FIR reduction | 32,768 | 0.771 | 0.803 | +4.1% |
| NumPy FFT inverse | 32,768 | 1.399 | 1.432 | +2.4% |
| JSON encode/decode | 32,768 | 4.910 | 4.910 | 0.0% |
| SQLite insert/query | 32,768 | 12.530 | 13.622 | +8.7% |
| Binary file read/write/hash | 32,768 | 0.672 | 0.723 | +7.5% |
| Python FIR reduction | 131,072 | 15.306 | 16.344 | +6.8% |
| NumPy FIR reduction | 131,072 | 2.985 | 3.048 | +2.1% |
| NumPy FFT inverse | 131,072 | 8.638 | 8.729 | +1.1% |
| JSON encode/decode | 131,072 | 13.832 | 13.811 | −0.2% |
| SQLite insert/query | 131,072 | 48.886 | 55.659 | +13.9% |
| Binary file read/write/hash | 131,072 | 5.412 | 5.280 | −2.5% |

## What this supports

Most FIR and FFT medians at 4k–131k elements and the 131k JSON median were similar across these two runs. The small 4k binary file workload was not: its median more than doubled, with samples of 1.067–2.677 ms in job #5 versus 0.677–0.855 ms in job #4. SQLite at 131k changed by 13.9%; its within-run ranges were also wide (48.796–84.967 ms and 52.074–78.482 ms).

This is evidence of repeatability for the basic correctness checks and some larger CPU medians, but also shows that very small file timing and parts of SQLite are sensitive to uncontrolled conditions. It does not identify whether scheduling, app state, file-system cache behavior, or another factor caused the spread. No energy, thermal, memory, or background behavior was measured.

The approximately 5× NumPy-to-Python FIR median difference appeared in both runs at all three sizes. Treat it as a result for these implementations and synthetic inputs; it is not a broad Python-versus-NumPy or DSP application ranking. NumPy conversion happens inside its timed function, while common input generation is outside both functions.

## Next step

The current pinned v2 profile has now run twice. Do not schedule another duplicate solely to smooth these results. A useful next phone job needs a separately reviewed profile that records bounded failure details for the Node worker-thread harness, or separates file preparation and hashing from read/write timing. Until then, classify those questions as open.
