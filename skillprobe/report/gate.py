"""发布门禁裁决：把一堆指标压成 accept / reject（四值）。

门禁不是「通过率 >= 90% 就放行」这么一句 —— 三个条件叠加：
  1. 套件裁决不能是 FAIL/ERROR
  2. 通过率 >= min_pass_rate
  3. 没有新增失败（与基线对比）
  4. 没有用例消失
任何一条不满足 → reject，并给出具体原因（reasons 列表）。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence

from ..contract.verdict import Verdict, is_blocking
from ..metrics.regression import RegressionDiff


@dataclass
class GatePolicy:
    min_pass_rate: float = 0.9
    allow_new_failures: bool = False
    require_baseline: bool = False
    tolerance: float = 0.0

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "GatePolicy":
        return cls(
            min_pass_rate=float(d.get("min_pass_rate", 0.9)),
            allow_new_failures=bool(d.get("allow_new_failures", False)),
            require_baseline=bool(d.get("require_baseline", False)),
            tolerance=float(d.get("tolerance", 0.0)),
        )


@dataclass
class GateResult:
    accepted: bool
    verdict: str
    reasons: List[str] = field(default_factory=list)
    metrics: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {"accepted": self.accepted, "verdict": self.verdict,
                "reasons": self.reasons, "metrics": self.metrics}


def decide_gate(summary: Any, diff: Optional[RegressionDiff],
                policy: GatePolicy) -> GateResult:
    reasons: List[str] = []

    if is_blocking(Verdict(summary.verdict)):
        reasons.append("套件裁决为 %s" % summary.verdict)

    if summary.pass_rate < policy.min_pass_rate:
        reasons.append("通过率 %.1f%% 低于门槛 %.1f%%"
                       % (summary.pass_rate * 100,
                          policy.min_pass_rate * 100))

    if diff is None:
        if policy.require_baseline:
            reasons.append("缺少基线（require_baseline=true）")
    else:
        if diff.new_failures and not policy.allow_new_failures:
            reasons.append("新增失败：%s" % ", ".join(diff.new_failures))
        if diff.missing:
            reasons.append("用例消失：%s" % ", ".join(diff.missing))

    accepted = not reasons
    metrics = {
        "pass_rate": round(summary.pass_rate, 4),
        "total": summary.total,
        "passed": summary.passed,
        "failed": summary.failed,
        "errored": summary.errored,
        "verdict": summary.verdict,
    }
    if diff is not None:
        metrics["new_failures"] = len(diff.new_failures)
        metrics["fixed"] = len(diff.fixed)
        metrics["pass_rate_delta"] = round(diff.pass_rate_delta, 4)
    return GateResult(accepted=accepted,
                      verdict="PASS" if accepted else "FAIL",
                      reasons=reasons, metrics=metrics)
