"""用例级 → 套件级聚合。

裁决规则（四值，与 contract.verdict 一致）：
  - 任一 Finding 是 ERROR（kind=="ERROR" 或求值异常）→ 用例 ERROR
  - 否则任一 severity==fail 的 Finding 不通过 → 用例 FAIL
  - 否则任一 severity==warn 的 Finding 不通过 → 用例 WARN
  - 否则 PASS
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Sequence

from ..contract.models import CaseResult, Finding
from ..contract.verdict import Verdict, combine, rank


@dataclass
class SuiteSummary:
    total: int = 0
    passed: int = 0
    warned: int = 0
    failed: int = 0
    errored: int = 0
    verdict: str = "PASS"
    cases: List[CaseResult] = field(default_factory=list)

    @property
    def pass_rate(self) -> float:
        return (self.passed / self.total) if self.total else 0.0

    @property
    def blocking(self) -> bool:
        return self.verdict in ("FAIL", "ERROR")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total": self.total, "passed": self.passed,
            "warned": self.warned, "failed": self.failed,
            "errored": self.errored,
            "pass_rate": round(self.pass_rate, 4),
            "verdict": self.verdict,
            "cases": [c.to_dict() for c in self.cases],
        }


def case_verdict(findings: Sequence[Finding]) -> Verdict:
    """单条用例的裁决。"""
    v = Verdict.PASS
    for f in findings:
        if f.kind == "ERROR":
            return Verdict.ERROR
        if f.ok:
            continue
        if f.severity == "error":
            return Verdict.ERROR
        if f.severity == "warn":
            v = combine([v, Verdict.WARN])
        else:
            v = combine([v, Verdict.FAIL])
    return v


def aggregate(cases: Sequence[CaseResult]) -> SuiteSummary:
    """对一组 CaseResult 求套件摘要（不重新判定，只统计 + 合并）。"""
    out = SuiteSummary(total=len(cases))
    verdicts: List[Verdict] = []
    for c in cases:
        v = Verdict(c.verdict) if c.verdict in Verdict._value2member_map_ \
            else Verdict.ERROR
        verdicts.append(v)
        if v == Verdict.PASS:
            out.passed += 1
        elif v == Verdict.WARN:
            out.warned += 1
        elif v == Verdict.FAIL:
            out.failed += 1
        else:
            out.errored += 1
        out.cases.append(c)
    out.verdict = str(combine(verdicts))
    return out
