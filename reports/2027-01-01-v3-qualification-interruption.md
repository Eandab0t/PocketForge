# EanHost Mobile 0.3: diagnostic interruptions and deadline accounting

Operator-supplied evidence: three JSONL runs starting 2027-01-02 UTC, local Jan 1; iOS 27.2.1, iPhone15,3, Python 3.13.1+. All three were 60-second simulated-sensor runs with audio disabled and no active lab or services in the recorded logs. No native-sensor or background-audio reliability claim can be drawn from these sessions.

| UTC start | Monotonic uptime s | Samples | Logged missed slots | HTTP requests/errors |
|---|---:|---:|---:|---:|
| 01:20:48 | 67.732 | 9 | 2 | 6/1 |
| 01:22:03 | 145.980 | 1 | 0 | 1/0 |
| 01:25:21 | 206.622 | 8 | 1 | 6/0 |

All three end records say completed, but completion does not establish continuous execution. Second and third last-sample ages at end were 145.965 and 166.582 seconds. For a 60-second window with sampling at 0,5,...,55 seconds, the expected total is 12 slots; reconstructed missing counts 3, 11 and 4 respectively. Suspension is plausible but not established. A separate screenshot shows the redesigned panel and at least six successful checks during a full suite, plus stale/offline warning. No matching full-suite log or completed export was supplied. Earlier native startup segmentation fault remains unlocalized; simulated startup with native worker and memory probes bypassed worked. No proof of which call caused the crash.

Local source review of V3 found the final deadline check can bypass missed-slot accounting for unsampled slots. A targeted 0.3.1 patch disables unqualified native symbol lookup and non-Linux peak RSS queries, counts terminal missed slots, labels deadline_with_gaps, records deadline overrun, refuses a full/soak run with less than 610 seconds available, checkpoints partial suite results and preserves fixture timings. It also changes mobile navigation to avoid header overlap. Native sensor/audio code retained. Local accelerated suite and HTTP tests passed, including a synthetic 146-second deadline overshoot with only one sample (11 missed slots), suite time guard, checkpoint persistence and simulated iOS native probe guard. Patch SHA-256: 97392408e51ae255427034e427711e19573e3386cf1ecd8bfe8be115276a9045. This is a local host regression check, not evidence that the patch has run on the phone.

Next: stop previous controller, patch extracted V3 only, test native startup without a short session deadline, run full qualification in foreground and collect export/log before any lock-screen soak. Use trusted LAN read-only probe separately. No independent runtime, remote terminal, USB access, memory isolation or stronger load claims yet. Raw logs and private paths not published.
