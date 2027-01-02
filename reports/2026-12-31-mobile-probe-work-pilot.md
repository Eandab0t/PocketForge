# Mobile Probe V1: short hashing workload pilot

**Experiment:** IOS-BG-WORK-PILOT-01 (preliminary IOS-BG-WORK-01). **Date:** 2026-12-31 local / 2027-01-01 UTC. **Status:** operator-shortened, partial 60-minute trial; observed batches completed, no final end record. Not a completed one-hour test or independently replicated. Source JSONL SHA-256: 88cac99978834862a7614c7f39792341278eda7bb4f6996e1268e30e302e9be2. Raw log not published.

## Setup and observed results

Python 3.13.1+, iOS; audio and networking enabled, 60-second sample interval, requested 300-second network interval, 3-second hashing bursts. Screen state, foreground activities and exact stop time not recorded. This is not the proposed offline idle test.

- Last logged event 603.053 s elapsed (10 min 3 s). Operator stated they needed to stop early; no end record, so graceful termination is unverified.
- 11/11 samples through minute 10; recorded wall gaps 60.005 s for every interval after the initial sample. Audio playing, unplugged, low power mode false, thermal nominal at all 11 samples. These observations are not proof of continuous execution or screen-off state between samples.
- All battery samples 45%; no observable change at the gauge's reported resolution. This is not zero energy consumption. No matched control.
- Process CPU counter 0.001 to 31.438 s at the last periodic sample (600.052 s), delta 31.437 s, about 5.24% single-core-equivalent process CPU time, excluding the final burst and not measuring total system CPU or audio cost.
- 11 recorded hashing bursts totaling 33.000108 s and 1,259,378 blocks of 65,536 bytes; cumulative 82,534,596,608 bytes (82.53 decimal GB). This is repeated memory-buffer work, not storage or network volume. Median burst throughput 2.530 GB/s, range 2.182–2.596 GB/s; pooled throughput about 2.501 GB/s. No independent digest correctness evidence in this log. Do not extrapolate to general CPU, sustained load, or storage throughput.
- Four observed HTTPS requests successful (2 public update and 2 echo, HTTP 200), 10,346 response-body bytes, 58 synthetic payload bytes. Public-update latencies 656.6 and 731.8 ms, echo 466.3 and 517.8 ms. Network cadence still ~6 min instead of intended 5.

| Burst (approx. minute) | GB/s |
|---:|---:|
| 0 | 2.182 |
| 1 | 2.595 |
| 2 | 2.562 |
| 3 | 2.594 |
| 4 | 2.596 |
| 5 | 2.593 |
| 6 | 2.530 |
| 7 | 2.522 |
| 8 | 2.468 |
| 9 | 2.524 |
| 10 | 2.344 |

## Next

Confirm actual phone use and screen conditions with operator. Run matched foreground and background trials with identical fixture and checksum validation, and a matched no-probe battery control. Repeat longer idle/audio-only and light-work trials before increasing duty cycle. No sustained stress or unattended high-load tests; stop if unusually hot or thermal warning. Fix network deadline drift and investigate missing final record. Do not treat this as completed background worker validation.
