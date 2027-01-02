# EanHost iOS status server V3: localhost pilot

**Experiment:** IOS-HTTP-LOCAL-01. **Date:** 2026-12-31 operator local / 2027-01-01 UTC. **Status:** PASS for loopback dashboard and fresh telemetry at the observed instant; operator reports live updates work well. Evidence: operator-supplied browser screenshot of V3. Raw screenshot not published. No independent replication or full session log yet.

## Screenshot measurements

At 2027-01-01T04:14:14.762Z (response timestamp), the local browser at 127.0.0.1:8080 displayed LIVE and reported:

| Metric | Value |
|---|---|
| Uptime | 1159.446 s (~19 min 19 s) |
| HTTP requests | 58 |
| Sample sequence | 232 |
| Latest sensor time | 2027-01-01T04:14:10.319Z |
| Sensor age | 4.444 s |
| Battery | 50% (system status bar shows 49%; gauge granularity differs) |
| Power | charging |
| Thermal state | nominal |
| Reported process CPU time | 3.846 s |
| Native audio | playing |

Reported process CPU time divided by uptime is approximately 0.332% single-core equivalent (not total device utilization or energy). Charging precludes interpreting this as a battery drain test. Sample sequence is consistent with a five-second cadence; a screenshot alone cannot establish no gaps. It shows a live HTTP response from the same phone, not a successful remote/LAN request, locked-screen inbound request, or sustained network-load result.

## Next validation

1. Preserve the working V3 fixture; collect the complete session JSONL and exact script hash. Do not run two Python sessions concurrently.
2. Repeat on a trusted LAN with an independent client polling the read-only status endpoint while screen is locked; compare response timestamps, sample sequence, server request log and client failures. No public exposure or port forwarding. Document network permission or client isolation failures separately.
3. Run bounded latency and reliability trials at low request rates before increasing load; measure battery on matched unplugged trials and stop on heat or thermal warnings.
4. For EanHost integration, inspect existing controller contracts before designing an adapter. Prefer authenticated outbound telemetry over exposing an iPhone listener publicly. Keep remote command execution out of this prototype.

The silent-audio technique is experimental, not a guaranteed iOS background service facility or a production distribution recommendation. Existing research worker foreground requirements remain unchanged.
