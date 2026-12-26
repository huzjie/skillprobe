#!/usr/bin/env python3
"""02 跑全量语料（40 条用例）并打印摘要。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skillprobe.spec.loader import (  # noqa: E402
    load_cases_file, load_rules_file, load_skills_dir,
)
from skillprobe.harness.runner import run_suite  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
skills = load_skills_dir(os.path.join(ROOT, "skills"))
cases = load_cases_file(os.path.join(ROOT, "corpora", "cases.jsonl"))
rules = load_rules_file(os.path.join(ROOT, "corpora", "rules-response.json"))

run = run_suite(skills, cases, rules)
s = run.summary
print("用例 %d · 通过 %d · 通过率 %.1f%% · 裁决 %s"
      % (s.total, s.passed, s.pass_rate * 100, s.verdict))
print("语料指纹：%s…" % run.corpus_digest[:16])
assert s.total == len(cases) and s.passed == s.total, "语料应全过"
assert s.total >= 40, "语料规模不能缩水"
print("02 OK")
