#!/usr/bin/env python3
"""03 负向用例：无信号查询必须「谁也不选」，不能硬塞一个技能。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skillprobe.spec.loader import load_cases_file, load_skills_dir  # noqa: E402
from skillprobe.harness.runner import run_suite  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
skills = load_skills_dir(os.path.join(ROOT, "skills"))
cases = load_cases_file(os.path.join(ROOT, "corpora",
                                     "cases-negative.jsonl"))
run = run_suite(skills, cases)
for c in run.summary.cases:
    print("  %-8s %s  routed=%s" % (c.case_id, c.verdict,
                                    c.observed.routed_skill or "(空)"))
assert run.summary.verdict == "PASS", "负向用例应全部 PASS"
print("03 OK：无信号查询全部拒答")
