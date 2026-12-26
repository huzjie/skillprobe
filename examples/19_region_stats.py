"""按难度/标签看语料分布。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from skillprobe.spec.loader import load_cases_file, load_skills_dir
from skillprobe.harness.runner import run_suite
from skillprobe.metrics.stats import by_difficulty, by_tag

skills = load_skills_dir(os.path.join(ROOT, "skills"))
cases = load_cases_file(os.path.join(ROOT, "corpora", "cases.jsonl"))
result = run_suite(skills, cases, ())

print("by_difficulty:", by_difficulty(result.summary.cases, cases))
print("by_tag:", by_tag(result.summary.cases, cases))
