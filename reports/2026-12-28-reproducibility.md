# Baseline reproducibility: jobs 1–3

All three runs completed via the GitHub-connected iPhone worker. Every run reported 24 PASS, one FAIL (Node worker thread), and one INFO. The failure reproduced in the embedded harness, although the original interactive test passed. Local Git commit workflows passed three times. This establishes repeatability of the queue and the smoke tests, not a reliable native-code performance ranking.

## Median of five samples for each run (ms)

| Runtime | Size | Run 1 | Run 2 | Run 3 | Median of run medians | Range / median (%) |
|---|---:|---:|---:|---:|---:|---:|
| Python scalar | 100000 | 8.647 | 9.137 | 8.261 | 8.647 | 10.134 |
| Python scalar | 1000000 | 82.948 | 100.518 | 82.711 | 82.948 | 21.468 |
| Python scalar | 5000000 | 411.617 | 414.964 | 413.449 | 413.449 | 0.809 |
| NumPy vector | 100000 | 0.102 | 0.128 | 0.102 | 0.102 | 26.435 |
| NumPy vector | 1000000 | 1.207 | 1.714 | 1.182 | 1.207 | 44.087 |
| NumPy vector | 5000000 | 6.041 | 5.913 | 5.936 | 5.936 | 2.152 |
| Node scalar | 100000 | 2.199 | 2.199 | 2.156 | 2.199 | 1.967 |
| Node scalar | 1000000 | 21.483 | 21.509 | 21.471 | 21.483 | 0.181 |
| Node scalar | 5000000 | 113.787 | 111.864 | 111.936 | 111.936 | 1.718 |
| C WASI timed workloads | 100000 | 0.160 | 0.120 | 0.120 | 0.120 | 33.536 |
| C WASI timed workloads | 1000000 | 1.000 | 0.480 | 0.460 | 0.480 | 112.506 |
| C WASI timed workloads | 5000000 | 2.260 | 2.280 | 2.280 | 2.280 | 0.889 |
| C++ WASI timed workloads | 100000 | 0.100 | 0.120 | 0.100 | 0.100 | 19.756 |
| C++ WASI timed workloads | 1000000 | 0.540 | 0.460 | 0.500 | 0.500 | 16.016 |
| C++ WASI timed workloads | 5000000 | 2.260 | 2.240 | 2.260 | 2.260 | 0.875 |

All runs use the same pinned synthetic bitmask-and-sum kernel and device; fixed execution order, uncontrolled thermals and unknown power state. Short WASI measurements are limited by clock resolution; no statistical population inference from three runs. For a stronger study, use data-dependent kernels, larger timed batches, explicit validation and independent reference hosts. The advanced pilot is a separate locally reviewed deployment, not currently runnable by the pinned worker.

Sources: [job 1](https://github.com/Eandab0t/PocketForge/issues/1), [job 2](https://github.com/Eandab0t/PocketForge/issues/2), [job 3](https://github.com/Eandab0t/PocketForge/issues/3). Raw sanitized JSON is archived in results/.
