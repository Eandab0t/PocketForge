#!/usr/bin/env python3
"""Mobile Development Research: offline audit runner v0.1."""
import datetime as dt
import hashlib
import json
import os
import platform
import re
import shlex
import sqlite3
import sys
import tempfile
import threading
import time
import zlib
from pathlib import Path

BASE = Path(__file__).resolve().parent / "mobile-audit-results"
BASE.mkdir(exist_ok=True)
ROOT = Path(tempfile.mkdtemp(prefix="run-", dir=BASE))
os.chdir(ROOT)
IOS = platform.system() == "iOS" or sys.platform == "ios"
REPORT = ROOT / "report.json"
SIZES = (100_000, 1_000_000, 5_000_000)
REPS = 5
rows = []
started = dt.datetime.now(dt.timezone.utc).isoformat()

def clean(s):
    return re.sub(r"(?i)[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}",
                  "[redacted-uuid]", str(s)).replace(str(Path.home()), "[home]")

def save(complete=False):
    payload = dict(version="0.1", started=started, complete=complete,
                   completed=len(rows), total=len(tasks), device=platform.platform(),
                   python=sys.version.split()[0], results=rows)
    tmp = REPORT.with_suffix(".tmp")
    tmp.write_text(json.dumps(payload, indent=2))
    tmp.replace(REPORT)
    latest = BASE / "latest-report.json"
    pointer = BASE / "latest-report.tmp"
    pointer.write_text(json.dumps(payload, indent=2))
    pointer.replace(latest)
    callback = globals().get("AUDIT_PROGRESS_CALLBACK")
    if callable(callback):
        callback(payload)

def show(n, label):
    total = len(tasks)
    fill = n * 24 // total
    print(f"[{'#'*fill}{'-'*(24-fill)}] {n}/{total} {n*100//total}% {label}", flush=True)
    if IOS:
        try:
            os.system("progress " + str(n) + "/" + str(total) + " " +
                      shlex.quote(label) + " >/dev/null 2>&1")
        except Exception:
            pass

def command(args, expected=None, cwd=None):
    # a-Shell dispatches shell commands through its embedded runtime.
    out = ROOT / "command-output.txt"
    old = Path.cwd()
    out.unlink(missing_ok=True)
    try:
        if cwd is not None:
            os.chdir(cwd)
        status = os.system(shlex.join(args) + " > " + shlex.quote(str(out)) + " 2>&1")
        output = clean(out.read_text(errors="replace")) if out.exists() else ""
    finally:
        os.chdir(old)
    ok = status == 0 and (expected is None or expected in output)
    return dict(status="PASS" if ok else "FAIL", shell_status=status, output=output[:24000])

def check(value):
    if not value:
        raise AssertionError("validation failed")
    return {"status":"PASS"}

def expected(n):
    q, r = divmod(n, 1024)
    return q * 523776 + r * (r-1)//2

def scalar(n):
    samples = []
    for i in range(REPS+1):
        t = time.perf_counter()
        result = sum(j & 1023 for j in range(n))
        elapsed = (time.perf_counter()-t)*1000
        assert result == expected(n)
        if i: samples.append(elapsed)
    return dict(status="PASS", n=n, checksum=result, samples_ms=samples)

def numpy_run(n):
    import numpy as np
    samples = []
    for i in range(REPS+1):
        t = time.perf_counter()
        result = int(np.bitwise_and(np.arange(n, dtype=np.int64), 1023).sum())
        elapsed = (time.perf_counter()-t)*1000
        assert result == expected(n)
        if i: samples.append(elapsed)
    return dict(status="PASS", n=n, checksum=result, samples_ms=samples)

def thread_test():
    a = []
    ts = [threading.Thread(target=lambda: a.append(42)) for _ in range(4)]
    for t in ts: t.start()
    for t in ts: t.join()
    return check(a == [42]*4)

def db_test():
    with sqlite3.connect(":memory:") as c:
        c.execute("create table t (n integer)")
        c.executemany("insert into t values (?)", ((i,) for i in range(20_000)))
        return check(c.execute("select sum(n) from t").fetchone()[0] == 199990000)

def io_test():
    p = ROOT / "synthetic.bin"
    data = b"mobile-audit" * 655360
    p.write_bytes(data)
    good = p.read_bytes() == data
    p.unlink()
    return check(good)

def json_test():
    x = [{"id":i,"value":i%31} for i in range(20000)]
    return check(json.loads(json.dumps(x)) == x)

def compress_test():
    data = b"synthetic data" * 200000
    return check(zlib.decompress(zlib.compress(data)) == data)

def git_sequence():
    d = ROOT / "git-fixture"
    init = command(["lg2","init","git-fixture"])
    if init["status"] != "PASS": return init
    (d/"fixture.txt").write_text("Mobile audit fixture\n")
    results = [init]
    for args, expected_text in [
        (["lg2","config","user.name","Research Test"], None),
        (["lg2","config","user.email","test@example.invalid"], None),
        (["lg2","add","fixture.txt"], None),
        (["lg2","status"], "fixture.txt"),
        (["lg2","commit","-m","Synthetic audit commit"], None),
        (["lg2","log"], "Synthetic audit commit"),
        (["lg2","status"], None)]:
        result = command(args, expected_text, d)
        results.append(dict(command=args, **result))
        if result["status"] != "PASS": break
    return dict(status="PASS" if len(results)==8 and all(r["status"]=="PASS" for r in results) else "FAIL", operations=results)

(ROOT/"bench.js").write_text("""
const n=Number(process.argv[2]), q=Math.floor(n/1024), r=n%1024;
const want=q*523776+r*(r-1)/2;
for(let k=0;k<6;k++){
  const t=process.hrtime.bigint(); let sum=0;
  for(let i=0;i<n;i++)sum+=i&1023;
  const ms=Number(process.hrtime.bigint()-t)/1e6;
  if(sum!==want)throw Error('checksum');
  if(k)console.log(JSON.stringify({n,checksum:sum,ms}));
}
console.log('BENCH PASS');
""")
(ROOT/"bench.c").write_text("""
#define _POSIX_C_SOURCE 200809L
#include <stdint.h>
#include <stdio.h>
#include <time.h>
static double now(void){
  struct timespec t;
  if(clock_gettime(CLOCK_MONOTONIC,&t))return -1;
  return t.tv_sec*1000.0+t.tv_nsec/1000000.0;
}
int main(void){
  int sizes[]={100000,1000000,5000000};
  for(int j=0;j<3;j++){
    int n=sizes[j]; uint64_t q=n/1024,r=n%1024;
    uint64_t want=q*523776+r*(r-1)/2;
    for(int k=0;k<6;k++){
      double a=now(); uint64_t sum=0;
      for(int i=0;i<n;i++)sum+=(uint64_t)(i&1023);
      double b=now(); if(sum!=want||a<0||b<a)return 1;
      if(k)printf("{\\"n\\":%d,\\"checksum\\":%llu,\\"ms\\":%.6f}\\n",n,(unsigned long long)sum,b-a);
    }
  }
  puts("BENCH PASS");return 0;
}
""")
(ROOT/"bench.cpp").write_text((ROOT/"bench.c").read_text())
(ROOT/"search.txt").write_text("Mobile audit fixture\n")
tasks = [
    ("Python / CPU metadata", lambda: dict(status="INFO", cpu_count=os.cpu_count(), platform=platform.platform())),
    ("Python package manager", lambda: command(["python3","-m","pip","--version"], "pip")),
    ("Python threading", thread_test),
    ("Python SQLite", db_test),
    ("Python file IO", io_test),
    ("Python JSON", json_test),
    ("Python compression", compress_test),
    ("Python SHA256", lambda: check(hashlib.sha256(b"test").hexdigest()=="9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08")),
    ("Node version", lambda: command(["node","--version"], "v")),
    ("Node worker thread", lambda: command(["node","-e","const {Worker}=require('worker_threads');new Worker('console.log(\"WORKER PASS\")',{eval:true})"], "WORKER PASS")),
    ("Ripgrep search", lambda: command(["rg","Mobile","search.txt"], "Mobile audit fixture")),
    ("Git local commit workflow", git_sequence),
    ("Clang target", lambda: command(["clang","--version"], "clang")),
    ("C WASI compile", lambda: command(["clang","-O2","bench.c","-o","bench-c.wasm"])),
    ("C++ WASI compile", lambda: command(["clang++","-O2","bench.cpp","-o","bench-cpp.wasm"])),
]
for n in SIZES:
    tasks.append((f"Python scalar {n}", lambda n=n: scalar(n)))
    tasks.append((f"NumPy vector {n}", lambda n=n: numpy_run(n)))
    tasks.append((f"Node scalar {n}", lambda n=n: command(["node","bench.js",str(n)], "BENCH PASS")))
tasks.extend([
    ("C WASI timed workloads", lambda: command(["wasm","bench-c.wasm"], "BENCH PASS")),
    ("C++ WASI timed workloads", lambda: command(["wasm","bench-cpp.wasm"], "BENCH PASS")),
])
save()
for name, fn in tasks:
    show(len(rows), "Running: "+name)
    start = time.perf_counter()
    try:
        result = fn()
    except Exception as e:
        result = dict(status="ERROR", error=clean(repr(e)))
    rows.append(dict(test=name, wall_ms=round((time.perf_counter()-start)*1000,3), **result))
    save()
    show(len(rows), result["status"]+": "+name)
save(True)
print("REPORT:", REPORT, flush=True)
print("Completed stages:", len(rows), "PASS:", sum(r["status"]=="PASS" for r in rows),
      "Failures/errors:", sum(r["status"] in ("FAIL","ERROR") for r in rows), flush=True)
