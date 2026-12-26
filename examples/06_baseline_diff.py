#!/usr/bin/env python3
"""06 基线回归：存基线 → 改一条用例期望 → 看到「新增失败」。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skillprobe.spec.loader import load_cases_file, load_skills_dir  # noqa: E402
from skillprobe.harness.baseline import baseline_from_summary  # noqa: E402
from skillprobe.harness.runner import run_suite  # noqa: E402
from skillprobe.metrics.regression import diff_baseline  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
skills = load_skills_dir(os.path.join(ROOT, "skills"))
cases = load_cases_file(os.path.join(ROOT, "corpora", "cases.jsonl"))

run = run_suite(skills, cases)
base = baseline_from_summary(run.summary, run.summary.cases, label="v1",
                             skills=skills)
print("基线通过率 %.1f%%" % (base.pass_rate * 100))

# 制造回归：把第一条用例的期望改成一个错的技能
bad = list(cases)
bad[0] = type(cases[0])(id=cases[0].id, query=cases[0].query,
                        expected="wrong-skill", difficulty=cases[0].difficulty,
                        tags=cases[0].tags)
run2 = run_suite(skills, bad)
diff = diff_baseline(run2.summary.cases, base, run2.summary.pass_rate)
print("new_failures=%s fixed=%s missing=%s delta=%.2f verdict=%s"
      % (diff.new_failures, diff.fixed, diff.missing,
         diff.pass_rate_delta, diff.verdict))
assert cases[0].id in diff.new_failures
assert diff.verdict == "FAIL"
print("06 OK：回归被识别")
