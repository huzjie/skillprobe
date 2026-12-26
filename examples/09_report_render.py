#!/usr/bin/env python3
"""09 报告渲染：text / markdown / json 三种产物的一致性。"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skillprobe.spec.loader import load_cases_file, load_skills_dir  # noqa: E402
from skillprobe.harness.runner import run_suite  # noqa: E402
from skillprobe.report.render_json import render_json  # noqa: E402
from skillprobe.report.render_md import render_markdown  # noqa: E402
from skillprobe.report.render_text import render_text  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
run = run_suite(load_skills_dir(os.path.join(ROOT, "skills")),
                load_cases_file(os.path.join(ROOT, "corpora", "cases.jsonl")))
s = run.summary

txt = render_text(s, s.cases)
md = render_markdown(s, s.cases)
js = render_json(s, s.cases, {"corpus_digest": run.corpus_digest})

assert "skillprobe 评测报告" in txt and "PASS" in txt
assert md.startswith("# skillprobe 评测报告") and "| c001 |" in md
data = json.loads(js)
assert data["total"] == s.total and data["verdict"] == "PASS"
assert data["corpus_digest"] == run.corpus_digest
print("text %d 字节 · markdown %d 字节 · json %d 字节"
      % (len(txt), len(md), len(js)))
print("09 OK：三种渲染一致")
