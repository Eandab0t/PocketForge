# Smoke tests

Run in a new disposable directory in a-Shell. The commands create only synthetic local files; no network access or AI requests are required. Do not run them in an existing project. Run each block manually; verify outputs and record exit status immediately after each command where possible.

```sh
cd ~/Documents
mkdir -p pocketforge-smoke
cd pocketforge-smoke
echo '#include <stdio.h>' > test.c
echo 'int main(void){puts("C PASS");return 0;}' >> test.c
clang -O2 test.c -o test.wasm
wasm test.wasm
echo '#include <iostream>' > check.cpp
echo 'int main(){std::cout<<"CPP PASS"<<std::endl;return 0;}' >> check.cpp
clang++ -O2 check.cpp -o check.wasm
wasm check.wasm
python3 -c "print(sum(range(1000000)))"
python3 -c "import numpy as np; print(np.dot(np.arange(1000),np.arange(1000)))"
node -e "let s=0; for(let i=0;i<1000000;i++)s+=i; console.log(s)"
python3 -c "import threading; t=threading.Thread(target=lambda:print('THREAD PASS')); t.start(); t.join()"
python3 -c "import sqlite3; c=sqlite3.connect(':memory:'); print(c.execute('SELECT 42').fetchone())"
```

Expected output: C PASS, CPP PASS, 499999500000, 332833500, 499999500000, THREAD PASS, (42,).

## Git follow-up (proposed, not yet device-verified)

```sh
mkdir -p git-audit
lg2 init git-audit
cd git-audit
lg2 status
echo "PocketForge synthetic fixture" > fixture.txt
lg2 add fixture.txt
lg2 status
```

Do not supply credentials, push, or change global Git configuration. Test commit later using repository-local synthetic identity if supported. If a command fails, stop that sequence and preserve the output.

## Codex and remote operation

Existing observations are in the report. Unrestricted agent execution is not recommended for a smoke test. Do not expose Relay or app-server to the public internet; remote operation requires its own authenticated test plan.
