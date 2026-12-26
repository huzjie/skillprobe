#!/usr/bin/env python3
"""14 统计维度：分难度、分标签、失败聚类。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skillprobe.spec.loader import load_cases_file, load_skills_dir  # noqa: E402
from skillprobe.harness.runner import run_suite  # noqa: E402
from skillprobe.metrics.stats import (  # noqa: E402
    by_difficulty, by_tag, failure_clusters,
)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
skills = load_skills_dir(os.path.join(ROOT, "skills"))
cases = load_cases_file(os.path.join(ROOT, "corpora", "cases.jsonl"))
run = run_suite(skills, cases)

d = by_difficulty(run.summary.cases, cases)
t = by_tag(run.summary.cases, cases)
print("难度：", {k: v["pass_rate"] for k, v in d.items()})
print("标签：", {k: v["pass_rate"] for k, v in t.items()})
print("失败聚类：", failure_clusters(run.summary.cases))
assert set(d) >= {"easy", "normal", "hard"}
assert all(v["pass_rate"] == 1.0 for v in d.values())
assert failure_clusters(run.summary.cases) == []
print("14 OK：统计维度可用")
