# Research roadmap

This roadmap prioritizes decisions that affect real use of iPhone development tools. A stage is complete only when its evidence is reproducible, bounded, and linked to the exact runner and environment. Unknowns remain marked unknown.

| Stage | Question | Deliverable | Exit condition | State |
|---|---|---|---|---|
| 0. Baseline compatibility | Which core tools run at all? | Pinned smoke runner and device report | Three completed runs with runner identity and sanitized outcomes | Complete for the current baseline scope |
| 1. Worker trust and reproducibility | Can only reviewed jobs run, and can results be recovered? | Worker/profile review, exact hash pins, recovery checks | Source and blob pins verified; issue text never becomes code or shell input | v1 baseline confirmed; v2 is not yet installed on device |
| 2. Runtime diagnosis | Why does Node worker execution differ between interactive and harness use? | Minimal isolated reproduction with explicit status | Repeatedly distinguish command-dispatch, timeout, message, and process-exit outcomes | Open |
| 3. Useful workload baseline | How do common development tasks behave? | Matched FIR, FFT, JSON, SQLite, file/hash workloads | Correctness checks, per-sample data, warm-up, randomized order, bounded inputs | Advanced pilot prepared; device run blocked on v2 installation |
| 4. Resource behavior | What are memory and sustained-use limits? | Memory/thermal observation protocol | Measurement source validated; short bounded sessions with stop rule | Open |
| 5. Dependencies and networking | Which packages and network workflows work? | Isolated package and fixed-host network reports | Exact versions, host scope, install/transport outcome; no secrets in evidence | Open |
| 6. Project-specific workloads | Which constraints matter to Fusion Studio and EanHost? | DSP, file pipeline, JSON, SQLite and worker prototypes | Inputs and output checks fixed; distinguish CPU, I/O, and setup cost | Open |
| 7. Reference systems | Which results generalize beyond this phone? | Linux and Android comparison reports | Same source, input, validation, toolchain details, and separate execution targets | Blocked: no reference run collected |
| 8. Background reliability | What survives app switching, lock, and interruption? | Recovery and checkpoint report | Explicitly supervised short trials; no daemon assumption | Open |

## Priority order

1. Resolve the Node worker harness discrepancy with the smallest possible script and capture status plus bounded error type.
2. Get one approved v2 worker copy deliberately installed and hash-verified locally; only then allow issue #4’s `advanced` profile.
3. Review the advanced pilot output and validate its correctness before treating timing values as evidence.
4. Add matched reference-host runs and a measurement method for memory.
5. Study network, dependency, and background behavior as separate profiles instead of bundling them into a performance run.
6. Add project-specific DSP and service workloads only after the baseline harness is stable.

## Stopping condition

Stop this research cycle when each core runtime/tool has a compatibility classification, the reproducible harness failure is explained or clearly bounded as unresolved, representative DSP and service workloads have validated results on the phone and at least one reference host, memory/background limits are either measured or explicitly classified as unmeasurable, and each published claim links to its runner and evidence.

Do not run unattended thermal stress tests. Stop a phone test immediately if it becomes hot or iOS reports a thermal warning. Do not treat indefinite watch mode as a research schedule.
