"""从一次执行（observation）里提取可断言的「事实」。

规则引擎不直接看原始文本，而是看事实：文本长度、行数、是否
包含某短语、路由到哪个技能……这层解耦让「新增一种规则」变成
「新增一个事实」，不用改求值器。

事实是有类型的：字符串/整数/布尔。事实来源只认 observation 的
字段，不认识的东西一律当缺失（缺失在规则里表现为 ERROR，不是
静默假）。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence

from ..contract.models import Observation


@dataclass
class FixtureFacts:
    """一次观测的事实快照。

    `values` 里放事实名 → 值。规则通过 `rule.kind` 选求值器、
    通过 `fact` 字段选事实（默认 response）。
    """
    case_id: str
    values: Dict[str, Any] = field(default_factory=dict)

    def get(self, name: str) -> Optional[Any]:
        return self.values.get(name)

    def to_dict(self) -> Dict[str, Any]:
        return {"case_id": self.case_id, "values": dict(self.values)}


def collect_facts(obs: Observation) -> FixtureFacts:
    """把 Observation 展开成事实表。"""
    text = obs.response or ""
    lines = [ln for ln in text.splitlines() if ln.strip()]
    return FixtureFacts(
        case_id=obs.case_id,
        values={
            "case_id": obs.case_id,
            "query": obs.query or "",
            "response": text,
            "routed_skill": obs.routed_skill or "",
            "routed_score": float(obs.routed_score or 0.0),
            "routed_reason": list(obs.routed_reason or ()),
            "latency_ms": int(obs.latency_ms or 0),
            "tokens": int(obs.tokens or 0),
            "error": obs.error or "",
            "response_len": len(text),
            "response_lines": len(lines),
            "words": len(_tokens(text)),
            "empty": (not text.strip()),
            "has_error": bool(obs.error),
        },
    )


def _tokens(text: str) -> List[str]:
    from ..contract.normalize import tokens
    return tokens(text)
