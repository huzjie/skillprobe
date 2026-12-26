"""自检组：metrics 层断言求值与聚合语义。"""

from __future__ import annotations

from typing import List

from ..contract.models import CaseResult, Finding, Rule
from ..contract.verdict import Verdict
from ..fixture.facts import FixtureFacts
from ..metrics.aggregate import aggregate, case_verdict
from ..metrics.rules import evaluate_rule
from .registry import CheckResult, group


@group("metrics", "规则求值与裁决聚合的语义不变量")
def check_metrics() -> List[CheckResult]:
    out: List[CheckResult] = []
    facts = FixtureFacts("t1", {"case_id": "t1", "response": "Hello World",
                                "response_len": 11, "response_lines": 1})

    f = evaluate_rule(Rule(id="r1", kind="must_contain", value="hello"), facts)
    out.append(CheckResult("must_contain 大小写不敏感",
                           f.ok and f.kind == "must_contain"))

    out.append(CheckResult(
        "must_not_contain 通过",
        evaluate_rule(Rule(id="r2", kind="must_not_contain",
                           value="password"), facts).ok))

    out.append(CheckResult(
        "regex 命中",
        evaluate_rule(Rule(id="r3", kind="regex", value=r"\bWorld\b"),
                      facts).ok))

    out.append(CheckResult(
        "min_len 不满足即 ok=False",
        evaluate_rule(Rule(id="r4", kind="min_len", value=100),
                      facts).ok is False))

    f = evaluate_rule(Rule(id="r5", kind="nonexistent_kind", value="x"), facts)
    out.append(CheckResult("未知 kind → ERROR 语义",
                           f.ok is False and f.kind == "ERROR"))

    f = evaluate_rule(Rule(id="r6", kind="must_contain", value="x",
                           scope="no_such_fact"), facts)
    out.append(CheckResult("事实缺失 → ERROR 语义",
                           f.ok is False and f.kind == "ERROR"))

    cases = [
        CaseResult(case_id="a", verdict="PASS"),
        CaseResult(case_id="b", verdict="FAIL",
                   findings=[Finding("b", "r", "k", False, "d")]),
    ]
    s = aggregate(cases)
    out.append(CheckResult("aggregate 统计 + 合并",
                           s.total == 2 and s.failed == 1
                           and s.verdict == "FAIL"))

    out.append(CheckResult(
        "case_verdict：ERROR 优先于 FAIL",
        case_verdict([Finding("x", "r1", "must_contain", False, ""),
                      Finding("x", "r2", "ERROR", False, "")])
        == Verdict.ERROR))

    out.append(CheckResult(
        "case_verdict：warn 级别 → WARN",
        case_verdict([Finding("x", "r1", "must_contain", False, "",
                              severity="warn")]) == Verdict.WARN))

    return out
