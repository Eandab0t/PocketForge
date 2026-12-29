#!/usr/bin/env python3
"""Advanced pilot: bounded offline development workloads, no network or credentials."""
import array
import hashlib
import json
import math
import os
import random
import sqlite3
import statistics
import tempfile
import time
from pathlib import Path

SIZES = (4096, 32768, 131072)
REPS = 5
BASE = Path(__file__).resolve().parent / "advanced-results"
BASE.mkdir(exist_ok=True)
ROOT = Path(tempfile.mkdtemp(prefix="run-", dir=BASE))
REPORT = ROOT / "report.json"
rows = []
rng = random.Random(731)
data = {n: [rng.randrange(-32768, 32768) for _ in range(n)] for n in SIZES}
try:
    import numpy as np
except ImportError:
    np = None

def scalar_fir(x):
    return sum(x[i-2] + 2*x[i-1] + 3*x[i] for i in range(2, len(x)))

def numpy_fir(x):
    a = np.asarray(x, dtype=np.int64)
    return int((a[:-2] + 2*a[1:-1] + 3*a[2:]).sum())

def json_roundtrip(x):
    y = json.loads(json.dumps(x, separators=(",", ":")))
    return len(y), sum(y)

def sqlite_roundtrip(x):
    c = sqlite3.connect(":memory:")
    try:
        c.execute("CREATE TABLE samples(v INTEGER NOT NULL)")
        c.executemany("INSERT INTO samples VALUES(?)", ((v,) for v in x))
        return c.execute("SELECT count(*),sum(v) FROM samples").fetchone()
    finally:
        c.close()

def binary_roundtrip(x):
    a = array.array("h", x)
    if a.itemsize != 2:
        raise ValueError("unexpected short width")
    raw = a.tobytes()
    f = ROOT / "fixture.bin"
    try:
        f.write_bytes(raw)
        b = f.read_bytes()
        if b != raw:
            raise ValueError("readback mismatch")
        return hashlib.sha256(b).hexdigest()
    finally:
        f.unlink(missing_ok=True)

def fft_roundtrip(x):
    a = np.asarray(x, dtype=np.float64) / 32768
    b = np.fft.irfft(np.fft.rfft(a), n=len(a))
    error = float(np.max(np.abs(b-a)))
    if not math.isfinite(error) or error > 1e-10:
        raise ValueError("FFT inverse validation failed")
    return len(b)

def run(name, n, fn, expected):
    x = data[n]
    if fn(x) != expected:
        raise ValueError("warm-up validation failed")
    samples = []
    for _ in range(REPS):
        start = time.perf_counter_ns()
        actual = fn(x)
        end = time.perf_counter_ns()
        if actual != expected:
            raise ValueError("timed sample validation failed")
        samples.append((end-start)/1e6)
    return {"test":name,"n":n,"status":"PASS",
            "samples_ms":samples,"median_ms":statistics.median(samples)}

tasks = []
for n in SIZES:
    x = data[n]
    # Independent coefficient aggregation for expected FIR output.
    expected = sum(x[:-2]) + 2*sum(x[1:-1]) + 3*sum(x[2:])
    tasks.append(("Python FIR reduction", n, scalar_fir, expected))
    if np is not None:
        tasks.append(("NumPy FIR reduction", n, numpy_fir, expected))
        tasks.append(("NumPy FFT inverse", n, fft_roundtrip, n))
    tasks.append(("JSON encode/decode", n, json_roundtrip, (n,sum(x))))
    tasks.append(("SQLite insert/query", n, sqlite_roundtrip, (n,sum(x))))
    tasks.append(("Binary file read/write/hash", n, binary_roundtrip,
                  hashlib.sha256(array.array("h", x).tobytes()).hexdigest()))
# Deterministic shuffled order is recorded; repeat with different seeds in future runs.
random.Random(1228).shuffle(tasks)

def save(complete=False):
    obj = {"version":"advanced-pilot-1","complete":complete,"completed":len(rows),
           "total":len(tasks),"numpy_available":np is not None,
           "order_seed":1228,"results":rows}
    tmp = REPORT.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj,indent=2))
    tmp.replace(REPORT)
    cb = globals().get("AUDIT_PROGRESS_CALLBACK")
    if callable(cb):
        cb(obj)

save()
for name,n,fn,expected in tasks:
    print(f"[{len(rows)}/{len(tasks)}] Running {name}, n={n}",flush=True)
    try:
        result = run(name,n,fn,expected)
    except Exception as e:
        result = {"test":name,"n":n,"status":"ERROR","error_type":type(e).__name__}
    rows.append(result)
    save()
    p = len(rows)*100//len(tasks)
    print(f"[{'#'*(p//5)}{'-'*(20-p//5)}] {p}% {result['status']}",flush=True)
save(True)
print("Report saved:",REPORT,flush=True)
