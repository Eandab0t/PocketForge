# Follow-up — 2026-12-28

Operator-provided excerpts, with app container paths omitted.

- lg2 config --local user.name/user.email: rejected; usage is lg2 config <KEY> [<VALUE>]. No global configuration changed. First commit failed because user.name was missing; log failed because HEAD was unborn. The existing staged fixture remains. Retry with lg2 config user.name "Research Test" and lg2 config user.email "test@example.invalid" inside the disposable repo.
- pip 26.2.2 under Python 3.13: version query passed; package installation not tested.
- multiprocessing.cpu_count(): 1. This is a reported count, not a physical core count and does not prove multiprocessing works.
- Node os.cpus().length: 6. The difference is a runtime reporting discrepancy, not a performance measurement.
- Node SHA-256 of test: 9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08 (matches expected).
- Node worker_threads: WORKER PASS (one worker successfully printed).
- No controlled benchmarks or background-run validation yet.
