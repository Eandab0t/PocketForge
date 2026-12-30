# GitHub-connected mobile audit worker (experimental)

Queue: GitHub Issues. The only supported request is an open issue created by the repository owner, titled "[mobile-audit:v1] ..." with exact JSON body {"schema":1,"job":"baseline"}. The first job is #1. Never execute commands from issue descriptions or comments.

## One-time setup on iPhone

Exit the Python interactive prompt using exit(). From a-Shell:

    cd ~/Documents
    curl -fL https://raw.githubusercontent.com/Eandab0t/PocketForge/61ec17346ad4a7b078125cb6f37c81aa9b77c799/tools/github-worker.py -o github-worker.py
    python3 -m py_compile github-worker.py

If curl fails, stop; download the pinned worker using GitHub's web interface instead. Do not paste source into the terminal.

Create a fine-grained token at https://github.com/settings/personal-access-tokens/new. Resource owner Eandab0t; select only this repository; Contents read, Issues read/write, Metadata read (automatic); short expiry such as seven days. No other permissions. Enter it at the hidden local prompt, not in chat, a command argument or an issue:

    python3 ~/Documents/github-worker.py --setup
    python3 ~/Documents/github-worker.py --once

The worker validates account and stable repository ID, displays visibility and requests explicit upload consent. The repository was reported public during setup. Only numeric benchmark records and predefined test names/statuses are posted; raw output and device metadata stay local. Token is stored in a local mode-0600 file in the a-Shell home directory, not in Keychain. Revoke token on GitHub and run --forget when done. If the hidden password prompt is unavailable on iOS, stop; do not paste token into a command.

## Running

--once processes one audit, or returns if no job is waiting. --watch polls for up to 20 minutes between jobs, at most three audits, with 30-second idle polling; individual tests may exceed the window. Use one worker at a time. Ctrl-C stops local work. If forcibly terminated, remove the empty worker.lock directory under ~/.mobile-audit-worker only after ensuring no worker is active. A new invocation retries queued jobs or uploads pending completed results. Do not reopen completed jobs; create a new issue. The first page (100 open issues) is scanned.

For iOS 27 Shortcuts, try a-Shell Execute Long Command with python3 ~/Documents/github-worker.py --once. Schedule via Shortcuts personal automation if desired and supported; background operation isn't guaranteed. The local audit emits completed-stage progress; GitHub posts milestones every five stages and final sanitized JSON. The worker closes a successfully uploaded job. No additional agent/model usage. All remote requests are restricted to fixed GitHub REST endpoints; arbitrary commands, script updates and package installation are not supported. The runner is pinned to a specific Git commit and blob, and checked before execution.

## Limitations

Worker and checkpoint integration are committed but have not run on the physical device. GitHub network/token setup, iOS embedded command execution from Python, and long-running Shortcuts require validation. No persistent iOS daemon or remote shell. GitHub does not automatically cause ChatGPT to review results; the user may ask for a review or enable a scheduled review separately. Pilot timings do not constitute a controlled comparative study.


## Lock recovery

The v1 and v2 scripts use the same app-private `worker.lock` directory so they cannot process jobs concurrently. If a run prints that the lock already exists, first stop any active `--watch` or `--once` session. Only when no worker is running, remove the stale empty lock with `rmdir ~/Library/MobileAuditWorker/worker.lock`. Do not use recursive deletion. A setup prompt is separate from worker locking; do not rerun setup when the local token is already configured.
