"""统计维度：分难度通过率、标签热点、失败聚类。

统计是给「下一步改什么」用的，不是给报表好看用的：
失败聚类按 rule_id 数，能直接指出「哪条规则最常挂」。
"""

from __future__ import annotations

from collections import Counter
from typing import Any, Dict, List, Sequence

from ..contract.models import CaseResult, EvalCase


def _rate(rows: Sequence[CaseResult]) -> Dict[str, Any]:
    total = len(rows)
    passed = sum(1 for r in rows if r.verdict == "PASS")
    return {"total": total, "passed": passed,
            "pass_rate": round(passed / total, 4) if total else 0.0}


def by_difficulty(results: Sequence[CaseResult],
                  cases: Sequence[EvalCase]) -> Dict[str, Dict[str, Any]]:
    diff_of = {c.id: (c.difficulty or "normal") for c in cases}
    buckets: Dict[str, List[CaseResult]] = {}
    for r in results:
        buckets.setdefault(diff_of.get(r.case_id, "normal"), []).append(r)
    return {k: _rate(v) for k, v in sorted(buckets.items())}


def by_tag(results: Sequence[CaseResult],
           cases: Sequence[EvalCase]) -> Dict[str, Dict[str, Any]]:
    tags_of = {c.id: tuple(c.tags) for c in cases}
    buckets: Dict[str, List[CaseResult]] = {}
    for r in results:
        for t in tags_of.get(r.case_id, ()) or ("untagged",):
            buckets.setdefault(t, []).append(r)
    return {k: _rate(v) for k, v in sorted(buckets.items())}


def failure_clusters(results: Sequence[CaseResult]) -> List[Dict[str, Any]]:
    """按 rule_id 数失败次数，降序 —— 这就是「最该先修什么」。"""
    counter: Counter = Counter()
    for r in results:
        for f in r.findings:
            if not f.ok:
                counter[f.rule_id] += 1
    return [{"rule_id": k, "failures": v}
            for k, v in counter.most_common()]


def top_findings(results: Sequence[CaseResult], limit: int = 10
                  ) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for r in results:
        for f in r.findings:
            if not f.ok:
                out.append({"case_id": r.case_id, "rule_id": f.rule_id,
                            "kind": f.kind, "severity": f.severity,
                            "detail": f.detail})
    return out[:limit]
