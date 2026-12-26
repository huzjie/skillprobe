"""自检组：门禁与回归裁决。"""

from __future__ import annotations

from typing import List

from ..contract.models import Baseline, CaseResult
from ..metrics.aggregate import aggregate
from ..metrics.regression import diff_baseline
from ..report.gate import GatePolicy, decide_gate
from .registry import CheckResult, group


@group("gate", "发布门禁与基线回归")
def check_gate() -> List[CheckResult]:
    out: List[CheckResult] = []
    cases = [CaseResult(case_id="c1", verdict="PASS"),
             CaseResult(case_id="c2", verdict="PASS")]
    summary = aggregate(cases)

    g = decide_gate(summary, None, GatePolicy(min_pass_rate=0.9))
    out.append(CheckResult("全通过 → 门禁放行", g.accepted))

    g2 = decide_gate(summary, None, GatePolicy(min_pass_rate=1.0))
    out.append(CheckResult("门槛 1.0 且 100% → 放行", g2.accepted))

    g3 = decide_gate(summary, None, GatePolicy(require_baseline=True))
    out.append(CheckResult("require_baseline 缺基线 → 拦截",
                           not g3.accepted))

    bad = aggregate([CaseResult(case_id="c1", verdict="FAIL")])
    g4 = decide_gate(bad, None, GatePolicy())
    out.append(CheckResult("FAIL 套件 → 拦截", not g4.accepted))

    base = Baseline(label="b", digest="d", pass_rate=1.0,
                    case_verdicts={"c1": "PASS", "c2": "PASS"})
    diff = diff_baseline([CaseResult(case_id="c1", verdict="FAIL"),
                          CaseResult(case_id="c2", verdict="PASS")],
                         base, pass_rate=0.5)
    out.append(CheckResult("新增失败被识别", "c1" in diff.new_failures))

    diff2 = diff_baseline([CaseResult(case_id="c1", verdict="PASS")],
                          base, pass_rate=1.0)
    out.append(CheckResult("用例消失被识别", "c2" in diff2.missing))
    out.append(CheckResult("用例消失 → 回归拦截", diff2.verdict == "FAIL"))

    diff3 = diff_baseline([CaseResult(case_id="c1", verdict="PASS"),
                           CaseResult(case_id="c2", verdict="PASS"),
                           CaseResult(case_id="c3", verdict="FAIL")],
                          base, pass_rate=2 / 3)
    out.append(CheckResult("新增用例失败也计入 new_failures",
                           "c3" in diff3.new_failures))
    return out
