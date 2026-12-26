"""机器可读报告（CI 消费）。"""

from __future__ import annotations

import json
from typing import Any, Dict, List, Sequence

from ..contract.models import CaseResult


def render_json(summary: Any, cases: Sequence[CaseResult],
                extra: Dict[str, Any] | None = None) -> str:
    payload: Dict[str, Any] = {
        "schema": "skillprobe.report/1",
        "verdict": summary.verdict,
        "pass_rate": round(summary.pass_rate, 4),
        "total": summary.total,
        "passed": summary.passed,
        "warned": summary.warned,
        "failed": summary.failed,
        "errored": summary.errored,
        "cases": [c.to_dict() for c in cases],
    }
    if extra:
        payload.update(extra)
    return json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True)
