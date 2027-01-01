# iOS background execution: BatteryBot audio pilot

**Date:** 2026-12-31 (operator local date). **Experiment:** IOS-BG-PILOT-01. **Result:** PASS — operator-reported, bounded five-minute smoke test; not independently instrumented or replicated.

## Observation

The operator ran BatteryBot V5 in a-Shell on their iPhone, with a manually entered Discord bot token. After a requested five-minute background trial involving locking the phone and testing other audio, the operator reported: "Yeah. It worked." This is evidence of a successful practical smoke test, not a timestamped record of uninterrupted execution, exact battery changes, music coexistence, or all test conditions. The individual conditions were not separately logged. The project baseline device is an iPhone 14 Pro Max; exact OS/app versions and hardware identity were not independently re-recorded for this trial. The prior crash traceback identifies embedded Python 3.13.

## Follow-up observation: music coexistence

**Experiment IOS-BG-MUSIC-01 — PASS (operator-reported).** The operator subsequently reported: "I’ve tested it while playing music and it’s working, off and on". This establishes practical coexistence with music during intermittent playback/use on the tested setup. Exact music app, trial duration, number of transitions, and whether “off and on” refers to music playback or test sessions were not specified. Uninterrupted gateway connectivity and absence of brief audio interruptions remain unmeasured. This is an additional observation, not independent replication.

## Follow-up observation: music coexistence

The operator subsequently reported: "I’ve tested it while playing music and it’s working, off and on". This supports practical coexistence with music playback on the tested setup (IOS-BG-MUSIC-01, operator-reported PASS for observed coexistence). The phrase "off and on" is retained verbatim: whether it refers to toggling music, intermittent testing, or intermittent bot availability is not yet resolved. No exact duration, audio app, transition count, heartbeat log or independently observed continuity was supplied. This does not establish uninterrupted reliability.

## Implementation examined

The generated BatteryBot V5 source (local filename `batterybot_v5.py`, SHA-256 `fe5101a4b9c507b7e35f77df87b66fe56b08fbe99ce6782b97ce73b99f572d5c`) was inspected. The installed copy was not independently hashed on the phone. Source is not bundled with this documentation-only change.

- Python uses ctypes to access UIDevice battery level/state and AVFoundation.
- AVAudioSession playback category uses MixWithOthers (no microphone or ducking).
- AVAudioPlayer loops an in-memory, one-second mono 8 kHz 16-bit silent WAV; native playback avoids a Python audio thread.
- Discord Gateway uses websocket-client, a single event loop, heartbeat scheduling, and battery/audio checks every 15 seconds. Presence is sent on changes, not every poll. Token is entered locally, not committed or stored by the script.
- On interruption, the script attempts to resume playback when execution remains available. A --no-audio flag permits a control trial. Normal shutdown attempts to stop audio and restore the previous session category/options.

## Failure and recovery

An earlier attempt to launch V5 produced a fatal Python runtime reconfiguration error and segmentation fault while the traceback showed V3 blocked in a WebSocket SSL receive. The trace is consistent with overlapping or uncleared embedded Python runtime state; it does not establish the exact root cause. The operator was instructed to force-close a-Shell before restarting one bot instance. The subsequent pilot was reported successful. Do not run concurrent embedded Python sessions for this test; no claim that audio caused or fixed the interpreter crash.

## Interpretation

This changes background execution from wholly untested to **limited operator-confirmed feasibility** for this specific workload. It does not establish an always-on daemon, unrestricted iOS execution, causality of the audio workaround, suitability for the GitHub research worker, battery cost, or App Store distribution compliance. MixWithOthers requests audio coexistence; other apps and interruptions can still change behavior. iOS can suspend/terminate the app. Background audio is intended for legitimate playback; this experiment is not a recommended production background service design. Keep the reviewed research worker foregrounded.

## Follow-up protocol (not yet run)

1. Record OS/a-Shell/Python versions, power state, network and fixture hash; use a disposable test bot and keep tokens local.
2. Repeat short supervised trials with audio disabled and enabled under identical screen-lock and app-switch conditions. Record monotonic checkpoints, externally observed presence, and disconnect/reconnect events; cached presence alone is insufficient.
3. Repeat the successful operator-reported music coexistence trial with named audio apps and timestamped start/stop events; separately test screen lock, audio interruptions and Wi-Fi/cellular transitions. Log whether music and bot continue.
4. Extend to 30 and 60 minutes only after repeat short trials. Measure battery drain against a comparable no-audio control before considering longer runs. Stop on heat, thermal warning, unexpected audio interference, or excessive drain.
5. Sanitize evidence, report each outcome separately, and never treat the workaround as guaranteed background scheduling.

## References

- [Apple: AVAudioSession MixWithOthers](https://developer.apple.com/documentation/avfaudio/avaudiosession/categoryoptions-swift.struct/mixwithothers)
- [Apple: configuring background execution modes](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes)
- [a-Shell](https://github.com/holzschu/a-shell)

No credentials, raw private paths, device-specific identifiers beyond the existing public project baseline, or raw crash logs are included.
