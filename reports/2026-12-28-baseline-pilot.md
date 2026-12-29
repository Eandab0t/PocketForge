# Baseline pilot: GitHub job 1

Observation date: December 28, 2026 local time; December 29 UTC. [Source issue and timestamps](https://github.com/Eandab0t/PocketForge/issues/1). [Machine-readable results](../results/2026-12-28-baseline-job-1.json).

The iPhone worker retrieved the owner-authorized job, downloaded and verified its pinned runner, ran 26 stages, posted milestones, uploaded sanitized results, and closed the issue. Start-to-upload interval was 30 seconds including GitHub communication. This establishes one successful end-to-end run, not persistent background operation or arbitrary remote execution.

## Compatibility

24 PASS, 1 FAIL, 1 INFO. Local Git initialization, configuration, staging, commit and log passed. Node worker thread failed in the automated harness despite the earlier interactive success: cause unknown because raw logs remain local. Retest needed. All measured arithmetic checksums matched.

## Median milliseconds (five timed samples per size)

| Runtime | 100,000 | 1,000,000 | 5,000,000 |
|---|---:|---:|---:|
| Python scalar | 8.646709 | 82.947875 | 411.617459 |
| NumPy vector | 0.101666 | 1.206708 | 6.040541 |
| Node scalar | 2.199125 | 21.482833 | 113.787500 |
| C WASI timed workloads | 0.160156 | 1.000244 | 2.259766 |
| C++ WASI timed workloads | 0.099854 | 0.540283 | 2.259766 |

## Interpretation

This is a synthetic bitmask-and-sum kernel only. NumPy includes array creation, vector operations and reduction. C and C++ compile substantially identical source with -O2 to WASI, not native ARM64. Optimizer transformations and coarse WASI clock resolution may distort small samples; the initial C samples are variable. Fixed runtime order, no thermal or battery controls, one device, one run. No general language speed ranking, sustained throughput, or desktop equivalence claim is supported.

## Next step

Repeat the exact pinned baseline to check reproducibility and the Node worker failure. More realistic data-dependent kernels, randomized runtime order, thermal controls and larger batches are future runner revisions requiring a locally reviewed update. Remote queue is restricted to the existing baseline job schema.
