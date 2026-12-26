"""结构校验：把「能加载」和「能用」分开。

加载只保证「读得出来」，校验保证「语义站得住」——比如规则 kind 是否
存在、用例是否指向已注册的技能、id 是否重复、正则是否合法。
没有这一层，评测会安静地跑错（未知 kind 被跳过 → 用例恒 PASS）。
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Dict, Iterable, List, Optional, Sequence

from ..contract.models import EvalCase, Rule, Skill

RULE_KINDS = frozenset({
    "must_contain", "must_not_contain", "regex", "not_regex",
    "min_len", "max_len", "one_of", "not_one_of",
    "must_start_with", "must_end_with", "min_lines", "max_lines",
})

SEVERITIES = frozenset({"fail", "warn", "error"})


@dataclass
class ValidationIssue:
    where: str
    field: str
    message: str
    level: str = "error"        # error | warn

    def to_dict(self) -> Dict[str, str]:
        return {"where": self.where, "field": self.field,
                "message": self.message, "level": self.level}


@dataclass
class ValidationReport:
    issues: List[ValidationIssue] = field(default_factory=list)

    @property
    def errors(self) -> List[ValidationIssue]:
        return [i for i in self.issues if i.level == "error"]

    @property
    def warnings(self) -> List[ValidationIssue]:
        return [i for i in self.issues if i.level == "warn"]

    @property
    def ok(self) -> bool:
        return not self.errors

    def extend(self, other: "ValidationReport") -> None:
        self.issues.extend(other.issues)

    def to_dict(self) -> Dict[str, Any]:
        return {"ok": self.ok, "errors": [i.to_dict() for i in self.errors],
                "warnings": [i.to_dict() for i in self.warnings]}

    def format_text(self) -> str:
        if not self.issues:
            return "校验通过：无问题"
        lines = []
        for i in self.issues:
            mark = "✗" if i.level == "error" else "!"
            # 用拼接而不是 %：message 里可能含 %（「−45%」之类），
            # 用 % 格式化会直接抛 TypeError。
            # 模板里是 5 个占位符：标记/位置/字段/字段/消息 ——
            # 少传一个参数会立刻 TypeError（这里踩过一次）。
            lines.append("%s [%s] %s %s：%s" % (
                mark, i.where, i.field, i.field, str(i.message)))
        return "\n".join(lines)


def _add(rep: ValidationReport, where: str, field_: str,
         message: str, level: str = "error") -> None:
    rep.issues.append(ValidationIssue(where, field_, message, level))


# ---------------------------------------------------------------------------
# 单项校验
# ---------------------------------------------------------------------------

def validate_skill(s: Skill) -> ValidationReport:
    rep = ValidationReport()
    w = "skill:%s" % s.name
    if not s.name.strip():
        _add(rep, w, "name", "name 不能为空")
    if len(s.name) > 64:
        _add(rep, w, "name", "name 超过 64 字符", "warn")
    if not re.match(r"^[a-z0-9][a-z0-9_-]*$", s.name):
        _add(rep, w, "name",
             "name 建议只用小写字母/数字/-/_（实际：%r）" % s.name, "warn")
    if not s.description.strip():
        _add(rep, w, "description", "description 不能为空")
    elif len(s.description) < 8:
        _add(rep, w, "description", "description 太短，路由会缺信号", "warn")
    for i, t in enumerate(s.triggers):
        if not t.strip():
            _add(rep, w, "triggers[%d]" % i, "trigger 不能是空串")
    for i, t in enumerate(s.when_not_use):
        if not t.strip():
            _add(rep, w, "when_not_use[%d]" % i, "when_not_use 不能是空串")
    return rep


def validate_rule(r: Rule) -> ValidationReport:
    rep = ValidationReport()
    w = "rule:%s" % r.id
    if not r.id.strip():
        _add(rep, w, "id", "id 不能为空")
    if r.kind not in RULE_KINDS:
        _add(rep, w, "kind", "未知 kind：%r（可用：%s）"
             % (r.kind, ", ".join(sorted(RULE_KINDS))))
    if r.severity not in SEVERITIES:
        _add(rep, w, "severity", "severity 必须是 fail/warn/error，实际 %r"
             % r.severity)
    if r.scope not in ("response", "query", "routed"):
        _add(rep, w, "scope", "scope 必须是 response/query/routed")
    if r.kind in ("must_contain", "must_not_contain", "one_of", "not_one_of",
                  "must_start_with", "must_end_with"):
        if isinstance(r.value, (list, tuple)):
            if not r.value:
                _add(rep, w, "value", "列表 value 不能为空")
        elif not isinstance(r.value, str) or not r.value.strip():
            _add(rep, w, "value", "value 必须是非空字符串或列表")
    elif r.kind in ("regex", "not_regex"):
        if not isinstance(r.value, str) or not r.value:
            _add(rep, w, "value", "regex 必须是字符串")
        else:
            try:
                re.compile(r.value)
            except re.error as exc:
                _add(rep, w, "value", "正则非法：%s" % exc)
    elif r.kind in ("min_len", "max_len", "min_lines", "max_lines"):
        if not isinstance(r.value, int) or isinstance(r.value, bool):
            _add(rep, w, "value", "value 必须是整数")
        elif r.value < 0:
            _add(rep, w, "value", "value 不能为负")
    return rep


def validate_ruleset(rules: Sequence[Rule]) -> ValidationReport:
    rep = ValidationReport()
    seen: Dict[str, int] = {}
    for r in rules:
        rep.extend(validate_rule(r))
        if r.id in seen:
            _add(rep, "rules", "id", "规则 id 重复：%s" % r.id)
        seen[r.id] = seen.get(r.id, 0) + 1
    if not rules:
        _add(rep, "rules", "id", "规则集为空", "warn")
    return rep


def validate_case(c: EvalCase, skill_names: Optional[Sequence[str]] = None
                  ) -> ValidationReport:
    rep = ValidationReport()
    w = "case:%s" % c.id
    if not c.id.strip():
        _add(rep, w, "id", "id 不能为空")
    if not c.query.strip():
        _add(rep, w, "query", "query 不能为空")
    if not c.expected and not c.forbidden:
        _add(rep, w, "expected",
             "expected 与 forbidden 同时为空：这条用例断言不了任何东西",
             "warn")
    if skill_names is not None:
        known = set(skill_names)
        if c.expected and c.expected not in known:
            _add(rep, w, "expected",
                 "expected 指向未注册技能：%s" % c.expected)
        for f in c.forbidden:
            if f not in known:
                _add(rep, w, "forbidden",
                     "forbidden 指向未注册技能：%s" % f)
    if c.expected and c.expected in c.forbidden:
        _add(rep, w, "forbidden",
             "expected 同时出现在 forbidden 里：断言自相矛盾")
    return rep


def validate_all(skills: Sequence[Skill], cases: Sequence[EvalCase],
                 rules: Sequence[Rule]) -> ValidationReport:
    rep = ValidationReport()
    names: List[str] = []
    for s in skills:
        rep.extend(validate_skill(s))
        if s.name in names:
            _add(rep, "skills", "name", "技能名重复：%s" % s.name)
        names.append(s.name)
    for c in cases:
        rep.extend(validate_case(c, names))
    ids: Dict[str, int] = {}
    for c in cases:
        if c.id in ids:
            _add(rep, "cases", "id", "用例 id 重复：%s" % c.id)
        ids[c.id] = ids.get(c.id, 0) + 1
    rep.extend(validate_ruleset(rules))
    return rep
