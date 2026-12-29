# Mobile Development Research

Former working title: PocketForge.

Independent research into smartphone-based software development, AI coding agents, and portable execution environments.

**Status:** preliminary field study · one physical device · no performance claims yet.

## Research question

How practical is a modern smartphone as a local software-development and AI-assisted testing workstation, and what limitations arise from its operating system, application sandbox, and toolchain?

The initial platform is an iPhone 14 Pro Max running a-Shell and embedded Codex CLI 0.160.0. Future comparisons may include other iOS devices, Android, and conventional Linux hosts.

## Findings — 2026-12-28

- Codex authenticated, read a local C++ file, and ran its compiled WebAssembly module.
- Clang 22.1.8 targets WASI (wasm32-unknown-wasip1), not native ARM64 executables.
- C and C++ WASM smoke tests passed.
- Python 3.13.1+, NumPy 2.3.1, Node 26.12.1, Python threads and in-memory SQLite passed basic tests.
- Local Git initialization, staging and status passed with an explicit directory argument; commit and remote operations remain untested.
- Python filesystem write/read and Ripgrep pattern search passed.
- Codex remote control failed; standalone app-server is inconclusive. Relay is disabled and untested.
- Node worker threads and SHA-256 passed; pip is installed. Python and Node report different CPU counts (1 versus 6). First Git commit is blocked by unsupported --local config syntax, not proven impossible.
- No controlled timing, energy, thermal, or cross-device performance results yet.

## Research materials

- [Compatibility report v0.4](reports/2026-12-28-v0.4.md)
- [Previous report v0.3](reports/2026-12-28-v0.3.md)
- [Git and filesystem follow-up evidence](results/2026-12-28-git-filesystem.md)
- [Sanitized evidence](results/2026-12-28-iphone15-3.md)
- [Reproduction instructions](tests/README.md)
- [Benchmark methodology](methodology/benchmarking.md)
- [Automated audit runner](tools/mobile-audit.py) · [Setup and Shortcuts](tools/README.md)
- [Latest runtime and Git identity findings](results/2026-12-28-runtime-followup.md)

## Evidence standard

Results are device-operator transcripts, not independent replication. PASS is limited to the operation tested. Unavailable, failed, inconclusive and untested are distinct outcomes. Do not publish tokens, account/session identifiers, private container paths or personal data. Do not expose a remote execution service publicly.

This study builds on [a-Shell](https://github.com/holzschu/a-shell) and [Codex](https://github.com/openai/codex); it makes no world-first or formal security-audit claim.

Maintainer: Eandab0t.

## GitHub-connected audits

[Worker setup](tools/GITHUB-WORKER.md) · [First audit job](https://github.com/Eandab0t/PocketForge/issues/1). Experimental owner-authorized issue queue, pinned baseline runner, sanitized results and no arbitrary remote commands.

## Baseline results and next stage

Three GitHub-connected baseline audits completed (72 PASS, 3 FAIL, 3 INFO across 78 stages). See [reproducibility report](reports/2026-12-28-reproducibility.md). [Advanced pilot](tools/advanced-pilot.py) and [worker v2](tools/github-worker-v2.py) are prepared but unvalidated on-device; they require a deliberate local update. [Next-stage methodology](methodology/next-stage.md). No additional GitHub permissions required.
