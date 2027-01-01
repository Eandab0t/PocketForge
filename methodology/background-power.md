# Background energy and useful-work protocol

Status: planned, no battery or throughput measurements yet. Start with the already-running V5 fixture, without restarting it or launching a second Python process.

## IOS-BG-ENERGY-01: real-world observation

Record local timestamp, displayed battery percentage, charging state, network, Low Power Mode, music playback and approximate screen usage at start and after 30 and 60 minutes. Use the current bot session. Record battery health/maximum capacity and OS/app versions once if available. Screenshot Settings > Battery for app attribution and screen activity. Exclude plugged-in intervals from drain calculations. Report total phone drain; a-Shell's share of reported app battery usage is not an absolute energy measurement.

Drain = start percentage minus end percentage (percentage points). Rate = drain / elapsed hours. This is not watts or a direct measurement of battery capacity. A zero change over a short trial can reflect battery gauge resolution. Do not extrapolate a short reading into a reliable full-charge runtime.

## IOS-BG-ENERGY-02: matched comparison

After the exploratory trial, run 60-minute paired sessions: A, a-Shell stopped; B, V5 with silent audio and normal bot monitoring. Match starting charge band, screen state, network, Low Power Mode, music track/volume, temperature and other usage. Repeat with music off, then on; alternate order and repeat each pair at least three times if practical. Record the total battery drain rate in each session; B minus A estimates added percentage points/hour, not exact electrical power. For a separate background reliability control, test V5 --no-audio using one clean session and independently observed presence/checkpoints; do not count a suspended bot as an equivalent active workload. Report uncertainty and any interruptions.

| Trial ID | Start/end time | Start/end % | Charging | Screen/music | Network/LPM | Temperature/thermal warnings | Bot status | Notes |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

## IOS-BG-WORK-01: useful background throughput

Use the same pinned deterministic workloads already validated in the repository (JSON, SQLite, hashing, FIR/FFT). Integrate a small, bounded batch into the single-process audio-enabled test harness after review; do not run a second Python interpreter concurrently or modify the trusted GitHub worker. Measure a foreground reference and a screen-off audio-enabled run, with separate screen-wake/music trials. Log monotonic timestamps and completed batches/checksums to a local file. Compare work completed per elapsed wall-clock minute, median/p95 batch time, checkpoint gaps, battery drain and observed Discord reconnects if applicable.

Start with idle and one brief batch per minute; progress to measured short bursts at approximately 5% and 10% of a minute (3 and 6 seconds of work per minute), only after correctness and temperature checks. These are scheduled workload duty cycles, not measured CPU utilization. No continuous stress tests, no unattended high-load trials. Stop if the device becomes hot, reports thermal warnings, interferes with normal use, or drains unexpectedly. A short foreground run is not a background result. Report CPU and network workloads separately; throughput must be measured, not inferred from processor specifications.

A timestamped external observation or heartbeat log is needed to distinguish continuously running scripts from cached Discord presence. A successful music/screen-wake pilot is not proof of indefinite execution. No credentials or private logs in published reports.
