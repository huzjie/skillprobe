"""核心数据模型（dataclass，纯数据）。

构造时做最小归一化（strip / 小写 key），但**不**做校验 —— 校验在
verify 层，那里能给出结构化错误码。模型层保持「拿到什么是什么」，
便于语料直接构造非法对象测校验器。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple


@dataclass
class Skill:
    """被评估的技能（来自 SKILL.md 的 frontmatter）。"""

    name: str
    description: str = ""
    triggers: Tuple[str, ...] = ()
    keywords: Tuple[str, ...] = ()
    when_not_use: Tuple[str, ...] = ()
    category: str = ""
    tags: Tuple[str, ...] = ()
    version: str = ""
    source: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name, "description": self.description,
            "triggers": list(self.triggers), "keywords": list(self.keywords),
            "when_not_use": list(self.when_not_use),
            "category": self.category, "tags": list(self.tags),
            "version": self.version, "source": self.source,
        }


@dataclass
class EvalCase:
    """一条评估用例：一个查询 + 期望命中的技能 + 不应命中的技能。"""

    id: str
    query: str
    expected: str = ""
    forbidden: Tuple[str, ...] = ()
    difficulty: str = "normal"
    tags: Tuple[str, ...] = ()
    note: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id, "query": self.query, "expected": self.expected,
            "forbidden": list(self.forbidden), "difficulty": self.difficulty,
            "tags": list(self.tags), "note": self.note,
        }


@dataclass
class Rule:
    """约束规则：可以用 kind + params 表达断言。

    kind 取值见 rules.py：
      must_contain / must_not_contain / regex / min_len / max_len /
      one_of / not_one_of / must_start_with / must_end_with
    这里不校验 kind 合法性 —— 校验器在 verify 层做（会说「未知 kind」）。
    """

    id: str
    kind: str
    value: Any = None
    message: str = ""
    severity: str = "fail"
    scope: str = "response"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id, "kind": self.kind, "value": self.value,
            "message": self.message, "severity": self.severity,
            "scope": self.scope,
        }


@dataclass
class Observation:
    """一次执行的结果（评测的输入）。"""

    case_id: str
    query: str = ""
    response: str = ""
    routed_skill: str = ""
    routed_score: float = 0.0
    routed_reason: Tuple[str, ...] = ()
    latency_ms: int = 0
    tokens: int = 0
    error: str = ""
    meta: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "case_id": self.case_id, "query": self.query,
            "response": self.response, "routed_skill": self.routed_skill,
            "routed_score": round(self.routed_score, 4),
            "routed_reason": list(self.routed_reason),
            "latency_ms": self.latency_ms, "tokens": self.tokens,
            "error": self.error, "meta": dict(self.meta),
        }


@dataclass
class Finding:
    """一条评测发现：哪个用例、什么规则、结论如何。"""

    case_id: str
    rule_id: str
    kind: str
    ok: bool
    detail: str = ""
    severity: str = "fail"
    expected: str = ""
    actual: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "case_id": self.case_id, "rule_id": self.rule_id,
            "kind": self.kind, "ok": self.ok, "detail": self.detail,
            "severity": self.severity, "expected": self.expected,
            "actual": self.actual,
        }


@dataclass
class CaseResult:
    """单条用例的完整结果，聚合层再往上汇总。"""

    case_id: str
    verdict: str = "PASS"
    findings: List[Finding] = field(default_factory=list)
    observed: Optional[Observation] = None
    latency_ms: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "case_id": self.case_id, "verdict": self.verdict,
            "findings": [f.to_dict() for f in self.findings],
            "observed": self.observed.to_dict() if self.observed else None,
            "latency_ms": self.latency_ms,
        }


@dataclass
class Baseline:
    """发布基线：上一次被接受的评估结果，用于回归对比。"""

    label: str
    digest: str
    pass_rate: float = 0.0
    case_verdicts: Dict[str, str] = field(default_factory=dict)
    skill_digests: Dict[str, str] = field(default_factory=dict)
    created: str = ""
    meta: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "label": self.label, "digest": self.digest,
            "pass_rate": self.pass_rate,
            "case_verdicts": dict(self.case_verdicts),
            "skill_digests": dict(self.skill_digests),
            "created": self.created, "meta": dict(self.meta),
        }
