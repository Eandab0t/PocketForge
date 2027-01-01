# Mobile Probe V1: first 30-minute instrumented trial

**Experiment:** IOS-BG-PROBE-01 / preliminary IOS-BG-ENERGY-01. **Date:** 2026-12-31 local (2027-01-01 UTC). **Outcome:** completed, all expected samples and observed network requests successful. Operator-supplied JSONL, not independently replicated. Source log SHA-256: e39241c24797a239ddc9c8b3708767d50a05537bc2d6f879f7d05ea6b3803c4e. Raw log not published.

## Conditions and results

- Python 3.13.1+, platform iOS; audio enabled, network enabled, no synthetic CPU workload, 60 s sample target, 300 s intended network interval. Exact app/OS build, screen state, music, network type and other phone use not logged.
- Elapsed monotonic 1800.003 s; wall 1799.991 s; end reason completed. 31/31 expected samples. Wall sample intervals 59.867–60.010 s, mean 59.9998 s. No missed sampling intervals observed; this does not prove continuous execution between samples or screen-off state.
- All 31 samples: unplugged, thermal nominal, Low Power Mode false, audio_playing true.
- Battery 50% at minutes 0–19, 45% at minutes 20–30. Reported total phone decline 5 percentage points over 30 min, nominal 10 pp/h. Gauge quantization/delayed reporting suspected; no matched control, no app-specific energy attribution, no watts measurement or reliable full-charge extrapolation.
- Reported process CPU counter 0.001 to 12.776 s; delta 12.775 s, approximately 0.71% of one core equivalent over the elapsed time. Not total device CPU utilization or native audio energy.
- Public update 5/5, HTTPS echo 5/5; all HTTP 200 and ok true. Actual network cadence ~360 s instead of configured 300 s; investigate scheduler before next fixture. Logged response bodies total 25,865 bytes, synthetic echo payloads 145 bytes; not total on-wire traffic.

| Approx. minute | GitHub request ms | Echo request ms |
|---:|---:|---:|
| 0 | 560.3 | 232.6 |
| 6 | 442.4 | 172.2 |
| 12 | 585.6 | 201.8 |
| 18 | 494.6 | 239.4 |
| 24 | 702.1 | 934.0 |

Medians 560.3 ms (GitHub), 232.6 ms (echo). Small sample, no throughput or one-way latency claim.

## Next

Repeat a longer supervised no-work trial and matched normal-use control; separately record screen/music conditions, starting charge, network and ambient conditions. Compare offline/audio-enabled and network/audio-enabled probes, and test without audio to characterize suspension. Use a fresh single Python session, avoid simultaneous interpreters, stop if heat or unexpected battery drain. Fix network deadline scheduling; keep the exact fixture and log hash for future runs. Then compare short bounded workload bursts against a foreground reference. No background worker validation or indefinite hosting claim yet.
