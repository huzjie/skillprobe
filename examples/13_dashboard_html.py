#!/usr/bin/env python3
"""13 看板 HTML：渲染 + 转义 + 只读语义。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skillprobe.contract.models import CaseResult, Finding  # noqa: E402
from skillprobe.metrics.aggregate import aggregate  # noqa: E402
from skillprobe.harness.web import render_dashboard_html  # noqa: E402

s = aggregate([
    CaseResult(case_id="c1", verdict="PASS"),
    CaseResult(case_id="c2", verdict="FAIL",
               findings=[Finding("c2", "R1", "must_contain", False,
                                 "<img src=x onerror=alert(1)>")]),
])
html = render_dashboard_html({
    "verdict": s.verdict, "pass_rate": s.pass_rate, "total": s.total,
    "failed": s.failed + s.errored,
    "verdict": s.verdict,
    "cases": [c.to_dict() for c in s.cases],
})
assert "skillprobe 评测看板" in html
assert "<img" not in html, "XSS 载荷未被转义"
assert "&lt;img" in html or "onerror" not in html
assert "c1" in html and "FAIL" in html
print("13 OK：看板 HTML 渲染安全")
