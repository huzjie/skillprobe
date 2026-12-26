#!/usr/bin/env python3
"""05 门禁拦截：门槛 100% 而语料里有失败 → reject，且原因可读。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skillprobe.spec.loader import (  # noqa: E402
    load_cases_file, load_skills_dir,
)
from skillprobe.runtime.gateway import run_gate  # noqa: E402
from skillprobe.report.gate import GatePolicy  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
skills = load_skills_dir(os.path.join(ROOT, "skills"))
# 挑一条必挂的用例：期待路由到不存在的技能
from skillprobe.contract.models import EvalCase  # noqa: E402
cases = [EvalCase(id="x1", query="帮我提取这个 PDF 里的文本",
                  expected="not-a-real-skill"),
         EvalCase(id="x2", query="帮我提取 PDF 文本",
                  expected="pdf-extract")]
out = run_gate(skills, cases, [], policy=GatePolicy(min_pass_rate=1.0),
               strict=False)
print("accepted=%s reasons=%s" % (out.gate.accepted, out.gate.reasons))
assert not out.gate.accepted
assert any("通过率" in r for r in out.gate.reasons)
print("05 OK：门禁拦截并给出原因")
