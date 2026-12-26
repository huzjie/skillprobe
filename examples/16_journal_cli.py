#!/usr/bin/env python3
"""16 账本 + 门禁联调：门禁跑两次 → 账本两条 → verify 通过。"""
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable


def run(args):
    p = subprocess.run([PY, "-m", "skillprobe"] + args, cwd=ROOT,
                       capture_output=True, text=True, timeout=180)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


tmp = os.path.join(ROOT, "data", "_tmp_journal_demo.jsonl")
if os.path.exists(tmp):
    os.remove(tmp)

for i in range(2):
    rc, out = run(["gate", "--preset", "smoke", "--journal", tmp,
                   "--out", os.path.join(ROOT, "data", "out")])
    assert rc == 0, out[-500:]

rc, out = run(["journal", "--journal", tmp, "--verify"])
print(out.strip())
assert rc == 0 and "OK" in out

rc, out = run(["journal", "--journal", tmp])
print(out.strip().splitlines()[-1])
assert rc == 0 and "共 2 条" in out

os.remove(tmp)
print("16 OK：门禁写账本 + 校验通过")
