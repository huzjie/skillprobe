#!/usr/bin/env python3
"""04 门禁放行：全通过 + 门槛 90% → accepted=True。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skillprobe.spec.loader import (  # noqa: E402
    load_cases_file, load_rules_file, load_skills_dir,
)
from skillprobe.runtime.gateway import run_gate  # noqa: E402
from skillprobe.report.gate import GatePolicy  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = run_gate(
    load_skills_dir(os.path.join(ROOT, "skills")),
    load_cases_file(os.path.join(ROOT, "corpora", "cases.jsonl")),
    load_rules_file(os.path.join(ROOT, "corpora", "rules-response.json")),
    policy=GatePolicy(min_pass_rate=0.9),
)
print("accepted=%s verdict=%s reasons=%s"
      % (out.gate.accepted, out.gate.verdict, out.gate.reasons))
assert out.gate.accepted and out.gate.verdict == "PASS"
print("04 OK：门禁放行")
