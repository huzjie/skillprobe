#!/usr/bin/env python3
"""健康检查：项目结构与关键产物齐不齐全。"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)


def check(name, cond, detail=""):
    print("%s %-34s %s" % ("✓" if cond else "✗", name, detail))
    return bool(cond)


def main():
    ok = True
    ok &= check("README.md", os.path.isfile(os.path.join(ROOT, "README.md")))
    ok &= check("LICENSE", os.path.isfile(os.path.join(ROOT, "LICENSE")))
    ok &= check("pyproject.toml",
                os.path.isfile(os.path.join(ROOT, "pyproject.toml")))
    ok &= check("skillprobe 包", os.path.isdir(os.path.join(ROOT, "skillprobe")))
    ok &= check("skills/ 技能目录",
                os.path.isdir(os.path.join(ROOT, "skills")))
    ok &= check("configs/presets/",
                os.path.isdir(os.path.join(ROOT, "configs", "presets")))
    ok &= check("schemas/", os.path.isdir(os.path.join(ROOT, "schemas")))
    ok &= check("corpora/", os.path.isdir(os.path.join(ROOT, "corpora")))
    ok &= check("examples/", os.path.isdir(os.path.join(ROOT, "examples")))
    ok &= check("tests/", os.path.isdir(os.path.join(ROOT, "tests")))
    ok &= check("docs/", os.path.isdir(os.path.join(ROOT, "docs")))
    ok &= check("deploy/", os.path.isdir(os.path.join(ROOT, "deploy")))
    ok &= check("Dockerfile",
                os.path.isfile(os.path.join(ROOT, "deploy", "docker",
                                            "Dockerfile")))
    ok &= check("CI workflow", os.path.isfile(
        os.path.join(ROOT, ".github", "workflows", "ci.yml")))

    # doctor 必须能跑
    from skillprobe.evals.registry import run_doctor
    rep = run_doctor()
    ok &= check("doctor 自检", rep["ok"],
                "%d/%d" % (rep.get("passed", 0), rep.get("total", 0)))
    if not ok:
        print("FAIL")
        return 1
    print("PASS: 结构完整")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
