#!/usr/bin/env python3
"""15 CLI 冒烟：doctor / list / validate / run 都能跑通。"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable


def run(args, **kw):
    p = subprocess.run([PY, "-m", "skillprobe"] + args, cwd=ROOT,
                       capture_output=True, text=True, timeout=180, **kw)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


rc, out = run(["doctor"])
print("doctor rc=%d %s" % (rc, out.strip().splitlines()[-1] if out else ""))
assert rc == 0 and "OK" in out

rc, out = run(["list"])
assert rc == 0 and "smoke" in out

rc, out = run(["validate", "--skills", "skills", "--cases",
               "corpora/cases.jsonl", "--rules", "corpora/rules-response.json"])
print("validate rc=%d %s" % (rc, out.strip().splitlines()[-1]))
assert rc == 0 and "校验通过" in out

rc, out = run(["run", "--preset", "smoke", "--no-write"])
assert rc == 0 and "PASS" in out

print("15 OK：CLI 冒烟通过")
