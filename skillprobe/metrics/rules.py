"""规则求值器：12 种断言 kind。

设计纪律：
  - 求值器是纯函数：(fact_value, rule) -> (ok, detail)
  - 未知 kind 直接抛错（ERROR），绝不「默认通过」——沉默失效的
    检查器比没有检查器更糟。
  - 事实缺失 → 不猜：抛错，由调用方转成 ERROR 裁决。
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, List, Optional, Sequence, Tuple

from ..contract.models import Finding, Rule
from ..contract.normalize import normalize_text


@dataclass
class RuleOutcome:
    ok: bool
    detail: str = ""
    error: Optional[str] = None


def _as_list(value: Any) -> List[str]:
    if isinstance(value, (list, tuple)):
        return [str(x) for x in value]
    return [str(value)]


def _get_fact(facts: Any, name: str) -> Any:
    if hasattr(facts, "get"):
        return facts.get(name)
    if isinstance(facts, dict):
        return facts.get(name)
    raise TypeError("facts 必须是 FixtureFacts 或 dict")


def _eval(kind: str, value: Any, text: Any) -> RuleOutcome:
    t = normalize_text(str(text or ""))

    if kind in ("must_contain", "one_of"):
        needles = _as_list(value)
        hits = [n for n in needles if n and n.lower() in t.lower()]
        ok = bool(hits)
        return RuleOutcome(ok, "命中：%s" % ",".join(hits[:3]) if ok
                           else "未包含：%s" % ",".join(needles[:3]))

    if kind in ("must_not_contain", "not_one_of"):
        needles = _as_list(value)
        hits = [n for n in needles if n and n.lower() in t.lower()]
        return RuleOutcome(not hits,
                           ("出现禁用词：%s" % ",".join(hits[:3])) if hits
                           else "未出现禁用词")

    if kind == "regex":
        ok = re.search(str(value), t) is not None
        return RuleOutcome(ok, "匹配 /%s/" % value if ok
                           else "未匹配 /%s/" % value)

    if kind == "not_regex":
        ok = re.search(str(value), t) is None
        return RuleOutcome(ok, "未匹配否定正则" if ok
                           else "命中了否定正则 /%s/" % value)

    if kind == "min_len":
        n = int(value)
        ok = len(t) >= n
        return RuleOutcome(ok, "长度 %d %s %d" % (len(t), ">=" if ok
                                                   else "<", n))

    if kind == "max_len":
        n = int(value)
        ok = len(t) <= n
        return RuleOutcome(ok, "长度 %d %s %d" % (len(t), "<=" if ok
                                                   else ">", n))

    if kind == "min_lines":
        n = int(value)
        lines = [ln for ln in t.splitlines() if ln.strip()]
        ok = len(lines) >= n
        return RuleOutcome(ok, "行数 %d %s %d" % (len(lines),
                                                 ">=" if ok else "<", n))

    if kind == "max_lines":
        n = int(value)
        lines = [ln for ln in t.splitlines() if ln.strip()]
        ok = len(lines) <= n
        return RuleOutcome(ok, "行数 %d %s %d" % (len(lines),
                                                 "<=" if ok else ">", n))

    if kind == "must_start_with":
        ok = bool(t) and t.lower().startswith(str(value).lower())
        return RuleOutcome(ok, "开头匹配：%s" % value if ok
                           else "开头不是 %s" % value)

    if kind == "must_end_with":
        ok = bool(t) and t.lower().endswith(str(value).lower())
        return RuleOutcome(ok, "结尾匹配：%s" % value if ok
                           else "结尾不是 %s" % value)

    raise ValueError("未知规则 kind：%r" % kind)


def _fact_name_for(rule: Rule) -> str:
    scope = (rule.scope or "response").strip()
    return {"response": "response", "query": "query",
            "routed": "routed_skill"}.get(scope, scope)


def evaluate_rule(rule: Rule, facts: Any) -> Finding:
    """单条规则求值。返回 Finding；异常被转成 ok=False 的 ERROR 语义。

    Finding.ok=False 且 kind 以 ERROR 开头时，聚合层判 ERROR 而不是 FAIL。
    """
    name = _fact_name_for(rule)
    try:
        value = _get_fact(facts, name)
    except Exception as exc:            # noqa: BLE001
        return Finding(case_id=_case_id(facts), rule_id=rule.id,
                       kind="ERROR", ok=False,
                       detail="事实读取失败：%s" % exc,
                       severity=rule.severity)
    if value is None:
        # 事实缺失：不猜。给 ERROR，让人去补事实而不是当它通过
        return Finding(case_id=_case_id(facts), rule_id=rule.id,
                       kind="ERROR", ok=False,
                       detail="事实 %r 缺失" % name,
                       severity=rule.severity)
    try:
        out = _eval(rule.kind, rule.value, value)
    except Exception as exc:            # noqa: BLE001
        return Finding(case_id=_case_id(facts), rule_id=rule.id,
                       kind="ERROR", ok=False,
                       detail="求值异常：%s" % exc,
                       severity=rule.severity)
    return Finding(
        case_id=_case_id(facts), rule_id=rule.id, kind=rule.kind,
        ok=out.ok, detail=out.detail, severity=rule.severity,
        expected=str(rule.value), actual=str(value)[:120],
    )


def _case_id(facts: Any) -> str:
    try:
        v = _get_fact(facts, "case_id")
        return str(v or "")
    except Exception:                   # noqa: BLE001
        return ""


def evaluate_rules(rules: Sequence[Rule], facts: Any) -> List[Finding]:
    return [evaluate_rule(r, facts) for r in rules]
