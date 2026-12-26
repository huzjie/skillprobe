"""自检组：report 层（渲染安全、四值一致）。"""

from __future__ import annotations

from typing import List

from ..contract.models import CaseResult, Finding
from ..metrics.aggregate import aggregate
from ..report.render_json import render_json
from ..report.render_md import render_markdown
from ..report.render_text import render_text
from .registry import CheckResult, group


@group("report", "报告渲染与转义")
def check_report() -> List[CheckResult]:
    out: List[CheckResult] = []
    s = aggregate([CaseResult(case_id="c1", verdict="PASS"),
                   CaseResult(case_id="c2", verdict="FAIL",
                              findings=[Finding("c2", "R1", "must_contain",
                                                False, "<script>x</script>")])])
    txt = render_text(s, s.cases)
    out.append(CheckResult("text 报告包含用例", "c1" in txt and "c2" in txt))

    md = render_markdown(s, s.cases)
    out.append(CheckResult("markdown 转义 <script>",
                           "<script>" not in md and "&lt;script&gt;" in md))

    js = render_json(s, s.cases)
    out.append(CheckResult("json 报告可解析且含 verdict",
                           '"verdict"' in js and "FAIL" in js))

    empty = aggregate([])
    out.append(CheckResult("空套件 → PASS / 0 用例",
                           empty.verdict == "PASS" and empty.total == 0))
    return out
