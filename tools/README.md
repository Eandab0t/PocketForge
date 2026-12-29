# Automated audit runner v0.1

Download or copy mobile-audit.py into a-Shell's Documents directory using Files or the clipboard. Run:

    python3 ~/Documents/mobile-audit.py

The script creates a unique results directory beside itself. It runs 26 stages, validates matched scalar and vector checksums, saves five timed samples per workload/runtime after a warmup, and checkpoints after each completed stage. Its 0–100% bar measures completed stages, not predicted time or pass rate. The report is in mobile-audit-results/latest-report.json; unique run directories retain earlier results. INFO is metadata, not a pass or failure. A complete run may include failed tests.

## iOS 27 background experiment

a-Shell 2.4.0 introduced Execute Long Command in Shortcuts, with explicit progress reporting. See https://github.com/holzschu/a-shell/issues/1060. In Shortcuts, add that action (not the old Execute Command action), set the command to python3 ~/Documents/mobile-audit.py, and optionally add Show Notification after it. The runner calls progress N/M on iOS at each stage boundary; terminal users see an ASCII bar. Keep a-Shell updated. Background execution, progress rendering and cancellation on the study device are not yet verified; iOS can still interrupt work. Start in foreground if the action is unavailable. If interrupted, the latest report indicates complete=false and preserves finished stages. New runs restart rather than automatically resume. Do not overlap runs: latest-report.json is shared.

## Scope and safety

No AI calls, package downloads, remote Git, credentials or remote listeners. The runner creates synthetic files and a disposable local Git repo. It does not modify the global Git configuration. It is designed for a-Shell, not a general Linux benchmark. It uses the embedded shell via os.system; device compatibility must be validated. Timings are pilot observations only: runtime order is fixed, thermal state is not measured, and NumPy vector workloads are not equivalent to scalar execution internals. C/C++ use WASI and monotonic clocks; compile failures or missing clocks are recorded. Do not infer native ARM64 C/C++ performance. Review report.json before sharing; known UUIDs and home paths in captured output are redacted, but this is not guaranteed comprehensive. Avoid sharing command-output.txt, which is a raw local scratch file.

The initial version is source-reviewed, not executed on the physical phone. Stop if the device becomes hot or iOS issues a thermal warning.
