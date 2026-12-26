"""自检组：fixture 层（路由确定性、覆盖度计算、语料指纹）。"""

from __future__ import annotations

from typing import List

from ..contract.models import EvalCase, Observation, Skill
from ..fixture.corpus import build_corpus
from ..fixture.facts import collect_facts
from ..fixture.route import build_index, coverage, route_fixture
from .registry import CheckResult, group

_SKILLS = [
    Skill(name="pdf-extract", description="提取 PDF 文本和表格",
          triggers=("提取 pdf 文本",), keywords=("pdf", "表格"),
          category="docs", tags=("pdf", "text")),
    Skill(name="sql-optimize", description="优化 SQL 慢查询",
          triggers=("优化 sql 慢查询",), keywords=("sql", "慢查询"),
          category="data", tags=("sql",)),
]


@group("fixture", "路由确定性与语料指纹")
def check_fixture() -> List[CheckResult]:
    out: List[CheckResult] = []
    r1 = route_fixture("帮我提取 PDF 文本", _SKILLS)
    r2 = route_fixture("帮我提取 PDF 文本", _SKILLS)
    out.append(CheckResult("路由确定性（同输入同输出）",
                           r1.skill == r2.skill and r1.score == r2.score))

    out.append(CheckResult("路由命中正确技能",
                           route_fixture("优化 sql 慢查询", _SKILLS).skill
                           == "sql-optimize"))

    out.append(CheckResult("空查询返回空结果",
                           route_fixture("", _SKILLS).skill == ""))

    out.append(CheckResult("coverage 以查询为分母",
                           abs(coverage(["a", "b", "c"], ["a"]) - 1 / 3)
                           < 1e-9))

    idx = build_index(_SKILLS)
    out.append(CheckResult("索引包含所有技能",
                           set(idx) == {"pdf-extract", "sql-optimize"}))

    obs = Observation(case_id="c1", query="q", response="hello",
                      routed_skill="pdf-extract")
    facts = collect_facts(obs)
    out.append(CheckResult("facts 提取 response/len",
                           facts.get("response_len") == 5
                           and facts.get("empty") is False))

    cases = [EvalCase(id="c1", query="q", expected="pdf-extract")]
    a = build_corpus(_SKILLS, cases).digest
    b = build_corpus(_SKILLS, cases).digest
    out.append(CheckResult("语料指纹稳定", a == b and len(a) == 64))
    changed = build_corpus(_SKILLS, [EvalCase(id="c1", query="q2")]).digest
    out.append(CheckResult("语料变更 → 指纹变化", changed != a))
    return out
