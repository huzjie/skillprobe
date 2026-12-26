"""与基线的回归对比。

回归门的核心问题只有两个：
  1. 有没有「本来过、现在挂」的用例？（new_failures）
  2. 通过率是否跌了？（pass_rate_delta < -tolerance）

「修好了」和「用例消失了」分开记 —— 消失的用例多半是改坏了 id，
不是真的变好了。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Sequence

from ..contract.models import Baseline, CaseResult


@dataclass
class RegressionDiff:
    new_failures: List[str] = field(default_factory=list)
    fixed: List[str] = field(default_factory=list)
    missing: List[str] = field(default_factory=list)
    added: List[str] = field(default_factory=list)
    pass_rate_delta: float = 0.0
    verdict: str = "PASS"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "new_failures": self.new_failures, "fixed": self.fixed,
            "missing": self.missing, "added": self.added,
            "pass_rate_delta": round(self.pass_rate_delta, 4),
            "verdict": self.verdict,
        }


def diff_baseline(current: Sequence[CaseResult],
                  baseline: Baseline,
                  pass_rate: float,
                  tolerance: float = 0.0,
                  fail_on_new_failure: bool = True) -> RegressionDiff:
    """对比当前结果与基线。

    tolerance：允许的通过率跌幅（0 表示不允许跌）。
    """
    cur = {r.case_id: r.verdict for r in current}
    base = dict(baseline.case_verdicts or {})
    out = RegressionDiff()

    for cid, v in cur.items():
        old = base.get(cid)
        if old is None:
            out.added.append(cid)
            if v in ("FAIL", "ERROR") and fail_on_new_failure:
                # 新用例本身失败：也算新增失败（新写的用例必须过）
                out.new_failures.append(cid)
            continue
        was_bad = old in ("FAIL", "ERROR")
        now_bad = v in ("FAIL", "ERROR")
        if now_bad and not was_bad:
            out.new_failures.append(cid)
        elif was_bad and not now_bad:
            out.fixed.append(cid)

    for cid in base:
        if cid not in cur:
            out.missing.append(cid)

    out.pass_rate_delta = pass_rate - baseline.pass_rate
    blocked = bool(out.new_failures) or out.pass_rate_delta < -tolerance
    if out.missing:
        blocked = True                   # 用例消失同样拦
    out.verdict = "FAIL" if blocked else "PASS"
    return out
