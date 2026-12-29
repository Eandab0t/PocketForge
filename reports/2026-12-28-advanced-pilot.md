# Advanced workload pilot — job #4

Observation window: December 28–29, 2026 local/UTC. [Worker issue and result](https://github.com/Eandab0t/PocketForge/issues/4). [Sanitized machine-readable result](../results/2026-12-28-advanced-job-4.json).

The pinned advanced runner (`869c9b5f812c9716ca0c778ccac62b14fb910081`) completed **18/18 stages**, all PASS. It used deterministic synthetic signed-integer data at 4,096, 32,768, and 131,072 elements; each task had five timed samples and a correctness check. Work order was shuffled once with seed 1228. The data-generation seed was 731.

## Median milliseconds (min–max across five samples)

| Workload | 4,096 | 32,768 | 131,072 |
|---|---:|---:|---:|
| Python FIR reduction | 0.515 (0.514–0.530) | 3.836 (3.805–3.848) | 15.306 (15.267–15.621) |
| NumPy FIR reduction | 0.097 (0.096–0.107) | 0.771 (0.770–0.795) | 2.985 (2.969–3.008) |
| NumPy FFT inverse | 0.154 (0.152–0.164) | 1.399 (1.344–1.423) | 8.638 (6.862–12.576) |
| JSON encode/decode | 0.437 (0.437–0.448) | 4.910 (4.375–5.892) | 13.832 (13.818–13.893) |
| SQLite insert/query | 1.540 (1.528–1.575) | 12.530 (12.095–17.005) | 48.886 (48.796–84.967) |
| Binary file read/write/hash | 0.750 (0.677–0.855) | 0.672 (0.657–0.698) | 5.412 (4.999–8.217) |

## Interpretation

- The FIR checksum validation passed in both implementations at every size. NumPy’s median was about 5.3×, 5.0×, and 5.1× faster than the Python scalar implementation at the three sizes in this one run. This supports only this implementation and input. The NumPy timing includes converting the prebuilt Python list to an int64 array; input generation is outside both timers.
- The FFT round trip checked numerical reconstruction error inside each call. At 131,072 elements, the five samples ranged from 6.86 to 12.58 ms. SQLite at 131,072 ranged from 48.80 to 84.97 ms. Binary file read/write/hash also varied with size and sample. These spreads make a repeat useful; the cause is unknown.
- The database is in-memory SQLite. The binary file is a temporary synthetic file read back and hashed without `fsync`; these figures are not durable storage throughput.
- Import/setup and input generation are outside the per-workload timer. This is not app launch or end-to-end project latency.
- No memory, battery, thermal, temperature, or background state was measured. Device/app build metadata was not included in the sanitized result. This is one phone, one runner, one session, with no Linux or Android reference.

## Follow-up

A second run of the same pinned advanced profile is queued as job #5. Compare per-workload medians and sample spreads, preserving the single-run figures above. If variability persists, revise the benchmark to separate conversion/setup, warm state, and storage cache effects before making broader claims.
