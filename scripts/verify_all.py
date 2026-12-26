#!/usr/bin/env python3
"""一键验收：测试 / 自检 / 门禁工具 / 示例 / 语料全跑一遍。

用法：python tools/verify_all.py（也接受 scripts/verify_all.py）
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
PY = sys.executable


def run(name, args):
    p = subprocess.run([PY] + args, cwd=ROOT, capture_output=True,
                       text=True, timeout=600)
    out = (p.stdout or "") + (p.stderr or "")
    tail = [ln for ln in out.strip().splitlines() if ln.strip()]
    print("%-26s %-4s %s" % (name, "PASS" if p.returncode == 0 else "FAIL",
                             tail[-1][:100] if tail else ""))
    if p.returncode != 0:
        print(out[-2000:])
    return p.returncode == 0


def main():
    steps = [
        ("单元测试", ["-m", "unittest", "discover", "-s", "tests", "-q"]),
        ("doctor 自检", ["-m", "skillprobe", "doctor"]),
        ("check_deps", ["tools/check_deps.py"]),
        ("check_layers", ["tools/check_layers.py"]),
        ("check_presets", ["tools/check_presets.py"]),
        ("check_schema", ["tools/check_schema.py"]),
        ("check_corpus", ["tools/check_corpus.py"]),
        ("check_docs", ["tools/check_docs.py"]),
        ("check_claims", ["tools/check_claims.py"]),
        ("healthcheck", ["tools/healthcheck.py"]),
        ("门禁 smoke", ["-m", "skillprobe", "gate", "--preset", "smoke",
                        "--no-write", "--no-journal"]),
        ("门禁 strict(带基线)", ["-m", "skillprobe", "gate", "--preset",
                                 "strict", "--baseline", "baselines/v1.json",
                                 "--no-write", "--no-journal"]),
    ]
    ok = all([run(n, a) for n, a in steps])
    # 示例
    ex_dir = os.path.join(ROOT, "examples")
    ex_files = sorted(f for f in os.listdir(ex_dir) if f.endswith(".py"))
    for f in ex_files:
        rc = subprocess.run([PY, os.path.join("examples", f)], cwd=ROOT,
                            capture_output=True, text=True,
                            timeout=300).returncode
        print("%-26s %-4s" % ("example " + f, "PASS" if rc == 0 else "FAIL"))
        ok = ok and rc == 0
    print("=" * 50)
    print("ALL PASS" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
