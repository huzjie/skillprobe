#!/usr/bin/env python3
"""门禁：语料完整性（用例文件、规则文件、负向用例）。"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from skillprobe.spec.loader import load_cases_file, load_rules_file  # noqa: E402
from skillprobe.spec.validate import validate_all  # noqa: E402
from skillprobe.spec.loader import load_skills_dir  # noqa: E402


def main():
    skills = load_skills_dir(os.path.join(ROOT, "skills"))
    names = [s.name for s in skills]
    problems = []
    if len(names) < 5:
        problems.append("技能样例太少：%d" % len(names))

    cdir = os.path.join(ROOT, "corpora")
    case_files = sorted(f for f in os.listdir(cdir)
                        if f.endswith(".jsonl"))
    total = 0
    for f in case_files:
        p = os.path.join(cdir, f)
        try:
            cases = load_cases_file(p)
        except Exception as exc:        # noqa: BLE001
            problems.append("%s 加载失败：%s" % (f, exc))
            continue
        total += len(cases)
        rep = validate_all(skills, cases, [])
        for e in rep.errors:
            problems.append("%s: %s %s" % (f, e.where, e.message))

    rdir = os.path.join(ROOT, "corpora")
    rule_files = sorted(f for f in os.listdir(rdir)
                        if f.startswith("rules-") and f.endswith(".json"))
    for f in rule_files:
        try:
            rules = load_rules_file(os.path.join(rdir, f))
        except Exception as exc:        # noqa: BLE001
            problems.append("%s 加载失败：%s" % (f, exc))
            continue
        rep = validate_all(skills, [], rules)
        for e in rep.errors:
            problems.append("%s: %s %s" % (f, e.where, e.message))

    if total < 30:
        problems.append("总用例数过少：%d（<30）" % total)
    if problems:
        for x in problems[:20]:
            print("FAIL:", x)
        return 1
    print("PASS: %d 条用例 / %d 份规则 / %d 个技能"
          % (total, len(rule_files), len(names)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
