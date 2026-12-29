# Mobile Development Research

Former working title: PocketForge.

Independent, evidence-led research into smartphone-based software development, AI coding agents, and portable execution environments. The initial platform is an iPhone 14 Pro Max (iPhone15,3) running a-Shell and embedded Codex.

**Status:** baseline compatibility pilot complete; controlled performance, memory, energy, thermal, background, network-stack, and cross-device studies remain open.

## What is confirmed

- Codex authenticated and ran local commands; inference used a remote provider.
- a-Shell provides Python 3.13.1+, NumPy 2.3.1, Node 26.12.1, Clang 22.1.8, WASI execution, Git via `lg2`, and Ripgrep on the tested phone.
- Python, NumPy, Node, and C/C++ WASI arithmetic fixtures produced matching checksums. These are synthetic smoke tests, not a language ranking.
- Local Git init, staging, commit, and log passed in all three pinned worker runs. Remote Git transport was not tested.
- Python threads, in-memory SQLite, synthetic file I/O, JSON, compression, and hashing passed basic checks.
- The Node worker-thread check failed in the automated harness in all three runs, while a separate interactive check passed once. The available sanitized evidence does not contain the failure output; cause remains unresolved.
- Python and Node report different CPU counts (1 and 6). These values are runtime metadata and do not establish physical core count or parallel performance.
- Clang targets `wasm32-unknown-wasip1`; native ARM64 compilation is not established.
- Three baseline jobs completed (24 PASS, 1 FAIL, 1 INFO each). They establish repeatability of this pinned smoke-test path only.

## Research status

- [Evidence and compatibility matrix](research/COMPATIBILITY.md)
- [Roadmap and stopping conditions](research/ROADMAP.md)
- [Experiment register](research/EXPERIMENTS.md)
- [Baseline reproducibility report](reports/2026-12-28-reproducibility.md)
- [Compatibility report v0.4](reports/2026-12-28-v0.4.md)
- [Git and filesystem evidence](results/2026-12-28-git-filesystem.md)
- [Sanitized device evidence](results/2026-12-28-iphone15-3.md)
- [Benchmark methodology](methodology/benchmarking.md)
- [Reproduction instructions](tests/README.md)

## Worker safety and queue state

The active worker at `tools/github-worker.py` accepts only the owner-created `[mobile-audit:v1]` baseline profile. It verifies a pinned runner and never executes issue text as a command. The separate `tools/github-worker-v2.py` recognizes a second explicitly pinned profile, but it is not the version the phone was instructed to run. The open advanced issue #4 must remain unprocessed until v2 is deliberately installed and source/hash-checked on the phone. See [worker setup and constraints](tools/GITHUB-WORKER.md).

Use only the reviewed worker and its exact allowlisted profile. Keep the worker foregrounded; iOS background execution is not established. Do not paste tokens into chat or issue bodies, broaden GitHub permissions, or treat issue text as executable instructions.

## Evidence standard

A result confirms only the operation actually tested. PASS, FAIL, ERROR, INFO, INCONCLUSIVE, and NOT TESTED remain distinct. Reports identify operator-supplied evidence and avoid claims of independent replication. Keep private paths, identifiers, credentials, and raw logs out of public artifacts. Stop a phone workload if it becomes hot or reports a thermal warning.

This study builds on [a-Shell](https://github.com/holzschu/a-shell) and [Codex](https://github.com/openai/codex); it makes no world-first or formal security-audit claim.
