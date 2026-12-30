#!/usr/bin/env python3
"""Restricted GitHub issue worker; no remote shell commands or auto-updates."""
import argparse
import base64
import getpass
import hashlib
import json
import math
import os
import re
import shlex
import sys
import tempfile
import runpy
import time
import urllib.error
import urllib.request
import warnings
from pathlib import Path

REPO_ID = 1508276054
OWNER_ID = 246592241
JOBS = {
    "baseline": (1, "[mobile-audit:v1] ", "tools/mobile-audit.py", "6bdb5c4637cfc95dca813d48a82ed69a64d8c498", "9c1769b4c84c20e90db8d9d054da389ef338f5ea"),
    "advanced": (2, "[mobile-audit:v2] ", "tools/advanced-pilot.py", "cdcc0909c8dd1d2ef5a61aedb1e68a59019b3049", "869c9b5f812c9716ca0c778ccac62b14fb910081"),
}
# Use app-private Library outside the Files-visible Documents folder.
if sys.platform == "ios":
    STATE = Path(__file__).resolve().parent.parent / "Library" / "MobileAuditWorker"
else:
    STATE = Path.home() / ".mobile-audit-worker"
TOKEN = STATE / "token"
API = "https://api.github.com"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

opener = urllib.request.build_opener(NoRedirect())

def api(token, path, method="GET", data=None):
    if not path.startswith("/") or path.startswith("//"):
        raise ValueError("invalid API path")
    payload = None if data is None else json.dumps(data).encode()
    req = urllib.request.Request(API + path, data=payload, method=method, headers={
        "Authorization": "Bearer " + token,
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
        "User-Agent": "mobile-dev-research-worker/0.1",
    })
    try:
        with opener.open(req, timeout=20) as response:
            raw = response.read(2_000_001)
    except urllib.error.HTTPError as e:
        print(f"Failed request: {method} {path}", flush=True)
        for key in ("X-Accepted-GitHub-Permissions", "X-RateLimit-Remaining", "Retry-After"):
            value = e.headers.get(key)
            if value is not None:
                print(f"{key}: {value}", flush=True)
        try:
            msg = json.loads(e.read(8192)).get("message", "")
            if isinstance(msg, str):
                print("GitHub message:", msg.replace(token, "[redacted]")[:300], flush=True)
        except (ValueError, AttributeError):
            pass
        raise
    if len(raw) > 2_000_000:
        raise ValueError("API response too large")
    return json.loads(raw) if raw else None

def repo_path(token):
    repo = api(token, "/repositories/" + str(REPO_ID))
    name = repo["full_name"]
    if repo["id"] != REPO_ID or repo["owner"]["id"] != OWNER_ID:
        raise ValueError("repository identity mismatch")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", name):
        raise ValueError("invalid repository name")
    return "/repos/" + name, bool(repo["private"])

def atomic(path, value):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, indent=2))
    tmp.replace(path)

def clipboard_token():
    print("Switch to GitHub, copy your fine-grained token, then return here.")
    input("Press Return when the token is on the clipboard: ")
    fd, filename = tempfile.mkstemp(prefix="clipboard-", dir=STATE)
    os.close(fd)
    p = Path(filename)
    try:
        status = os.system("pbpaste > " + shlex.quote(str(p)))
        if status != 0:
            raise PermissionError("clipboard read failed")
        token = p.read_text().strip()
    finally:
        p.unlink(missing_ok=True)
    if os.system("echo clipboard-cleared | pbcopy") != 0:
        print("Clipboard clear failed; copy ordinary text to replace the token.")
    return token

def setup(use_clipboard=False):
    print("Step 1/3: Read token locally.", flush=True)
    if use_clipboard:
        token = clipboard_token()
    else:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            try:
                token = getpass.getpass("Fine-grained GitHub token (hidden): ").strip()
            except (OSError, getpass.GetPassWarning):
                print("Hidden input unavailable. Run --setup-clipboard instead.")
                return
    if not token.startswith("github_pat_"):
        raise ValueError("use a fine-grained token, not a classic token")
    print("Step 2/3: Verify GitHub account and repository.", flush=True)
    user = api(token, "/user")
    if user["id"] != OWNER_ID:
        raise ValueError("wrong GitHub account")
    path, private = repo_path(token)
    print("Repository:", path, "| private:", private)
    print("Only test names, statuses, checksums and numeric timings will be posted.")
    if input("Type YES to allow result uploads to this repository: ") != "YES":
        return
    print("Step 3/3: Save local credentials.", flush=True)
    TOKEN.unlink(missing_ok=True)
    fd = os.open(TOKEN, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(token)
    if TOKEN.stat().st_mode & 0o077:
        TOKEN.unlink(missing_ok=True)
        raise PermissionError("private token file mode unavailable")
    atomic(STATE / "consent.json", {"public_allowed": not private})
    print("Setup complete. Run --once to process a queued audit.")

def job_kind(issue):
    if issue.get("state") != "open" or "pull_request" in issue:
        return None
    if issue.get("user", {}).get("id") != OWNER_ID:
        return None
    try:
        body = json.loads(issue.get("body") or "")
        if not isinstance(body, dict) or type(body.get("schema")) is not int:
            return None
        kind = body.get("job")
        if not isinstance(kind, str) or kind not in JOBS:
            return None
        schema, prefix, _, _, _ = JOBS[kind]
        if body == {"schema":schema,"job":kind} and issue.get("title","").startswith(prefix):
            return kind
    except (TypeError, ValueError):
        pass
    return None

def allowed(issue):
    return job_kind(issue) is not None

def install_runner(token, base, kind):
    _, _, path, ref, blob = JOBS[kind]
    target = STATE / ("runner-" + kind + ".py")
    if not target.exists():
        data = api(token, base + "/contents/" + path + "?ref=" + ref)
        if data.get("encoding") != "base64" or data.get("sha") != blob:
            raise ValueError("runner metadata mismatch")
        raw = base64.b64decode(data["content"])
        verify(raw, blob)
        compile(raw, "runner.py", "exec")
        target.write_bytes(raw)
    verify(target.read_bytes(), blob)
    return target

def verify(raw, blob):
    digest = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    if digest != blob:
        raise ValueError("pinned runner integrity mismatch")

def numeric(x):
    return type(x) in (int, float) and math.isfinite(x) and 0 <= x <= 1e15

def sanitize(report, kind):
    rows = []
    for row in report["results"]:
        name = row.get("test", "")
        status = row.get("status")
        if not re.fullmatch(r"[A-Za-z0-9 /+.-]{1,100}", name):
            continue
        if status not in ("PASS", "FAIL", "ERROR", "INFO"):
            continue
        out = {"test": name, "status": status}
        for k in ("n", "checksum", "wall_ms", "cpu_count"):
            if numeric(row.get(k)):
                out[k] = row[k]
        samples = row.get("samples_ms", [])
        if isinstance(samples, list) and len(samples) <= 20 and all(map(numeric, samples)):
            if samples:
                out["samples_ms"] = samples
        # Parse numeric benchmark records only; never upload raw stdout/stderr.
        measured = []
        if isinstance(row.get("output"), str) and (
            "timed workloads" in name or name.startswith("Node scalar ")):
            for line in row["output"].splitlines():
                try:
                    m = json.loads(line)
                    if isinstance(m, dict) and set(m) == {"n", "checksum", "ms"} and all(map(numeric, m.values())):
                        measured.append(m)
                except (ValueError, TypeError):
                    pass
        if measured:
            out["measurements"] = measured[:20]
        rows.append(out)
    return {"job":kind, "runner_blob": JOBS[kind][4], "complete": bool(report["complete"]),
            "completed": len(rows), "total": report["total"], "results": rows}

def post(token, base, number, body):
    api(token, f"{base}/issues/{number}/comments", "POST", {"body": body})

def check_visibility(token, base):
    current, private = repo_path(token)
    consent = json.loads((STATE / "consent.json").read_text())
    if current != base:
        raise ValueError("repository renamed; restart worker")
    if not private and not consent.get("public_allowed"):
        raise ValueError("public uploads not authorized")

def deliver(token, base, number, result):
    check_visibility(token, base)
    marker = "<!-- mobile-audit-result-v1 -->"
    comments = api(token, f"{base}/issues/{number}/comments?per_page=100")
    already = any(c.get("user", {}).get("id") == OWNER_ID and
                  (c.get("body") or "").startswith(marker) for c in comments)
    if not already:
        text = json.dumps(result, indent=2)
        if len(text) > 50000:
            raise ValueError("result too large")
        post(token, base, number, marker + "\nAudit complete. Sanitized pilot results:\n\n" +
             chr(96)*3 + "json\n" + text + "\n" + chr(96)*3)
    api(token, f"{base}/issues/{number}", "PATCH", {"state": "closed"})

def work(token, base):
    check_visibility(token, base)
    for pending in sorted(STATE.glob("pending-*.json")):
        number = int(pending.stem.split("-")[-1])
        deliver(token, base, number, json.loads(pending.read_text()))
        pending.unlink()
    issues = api(token, base + "/issues?state=open&sort=created&direction=asc&per_page=100")
    jobs = [i for i in issues if allowed(i)]
    if not jobs:
        print("No queued audit jobs.", flush=True)
        return False
    number = jobs[0]["number"]
    kind = job_kind(api(token, f"{base}/issues/{number}"))
    if kind is None:
        return False
    runner = install_runner(token, base, kind)
    post(token, base, number, f"Worker started the pinned {kind} audit. Progress: 0%.")
    final = None
    last = 0
    def checkpoint(report):
        nonlocal final, last
        n, total = report["completed"], report["total"]
        if report["complete"]:
            final = sanitize(report, kind)
            atomic(STATE / f"pending-{number}.json", final)
        elif n >= last + 5 and n < total:
            last = n
            try:
                check_visibility(token, base)
                post(token, base, number, f"Audit progress: {n}/{total} stages ({n*100//total}%).")
            except Exception:
                print("Progress upload unavailable; continuing locally.", flush=True)
    cwd = Path.cwd()
    try:
        runpy.run_path(str(runner), init_globals={"AUDIT_PROGRESS_CALLBACK": checkpoint}, run_name="__main__")
    finally:
        os.chdir(cwd)
    if final is None:
        raise ValueError("audit did not finish")
    deliver(token, base, number, final)
    (STATE / f"pending-{number}.json").unlink()
    print(f"Audit #{number} uploaded and closed.", flush=True)
    return True

def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--setup", action="store_true")
    mode.add_argument("--setup-clipboard", action="store_true")
    mode.add_argument("--once", action="store_true")
    mode.add_argument("--watch", action="store_true")
    mode.add_argument("--forget", action="store_true")
    args = parser.parse_args()
    if sys.platform == "ios" and not STATE.parent.is_dir():
        raise PermissionError("app Library not found; install worker directly in ~/Documents")
    try:
        STATE.mkdir(mode=0o700, exist_ok=True)
    except PermissionError:
        print("Cannot write worker state directory (before token input).")
        raise
    if args.forget:
        TOKEN.unlink(missing_ok=True)
        (STATE / "consent.json").unlink(missing_ok=True)
        print("Local token removed; revoke it on GitHub as well.")
        return
    if args.setup or args.setup_clipboard:
        setup(args.setup_clipboard)
        return
    if not TOKEN.exists():
        raise ValueError("run --setup first")
    token = TOKEN.read_text().strip()
    base, private = repo_path(token)
    consent = json.loads((STATE / "consent.json").read_text())
    if not private and not consent.get("public_allowed"):
        raise ValueError("repository became public; run --setup to authorize public results")
    lock = STATE / "worker.lock"
    try:
        lock.mkdir()
    except FileExistsError:
        print("Worker lock already exists. A worker may still be active; stop it before retrying. Remove an empty stale lock only after confirming no worker is running.")
        return
    try:
        if not args.watch:
            work(token, base)
        else:
            deadline = time.monotonic() + 1200
            count = 0
            while time.monotonic() < deadline and count < 3:
                if work(token, base):
                    count += 1
                else:
                    time.sleep(30)
    finally:
        lock.rmdir()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Stopped. Completed local checkpoints retained.")
    except urllib.error.HTTPError as e:
        print("GitHub request failed:", e.code, "(check permissions or connectivity)")
        raise SystemExit(1)
    except PermissionError as e:
        print("Worker permission error:", e.errno if e.errno is not None else "local access denied")
        raise SystemExit(1)
    except Exception as e:
        print("Worker stopped:", type(e).__name__)
        raise SystemExit(1)
