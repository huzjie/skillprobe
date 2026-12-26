"""评测执行器：把用例跑成 CaseResult。

路由是可插拔的（默认 fixture 确定性路由；可换插件脚本），但
路由之后的「观测 → 事实 → 规则 → 裁决」是固定的，因为那部分
是被审计的对象，不能随实现漂移。

观测字段约定（Observation）：
  query         = 用例查询
  response      = 路由结果序列化文本（供规则断言）
  routed_skill  = 路由命中的技能
  routed_score  = 分数
  routed_reason = 理由列表
契约规则（内置）：
  - 用例有 expected 时，必须 routed_skill == expected
  - 用例有 forbidden 时，routed_skill 不能落在其中
这两条是「路由正确性」断言，跟 response 类规则分开打分。
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

from ..contract.models import CaseResult, EvalCase, Finding, Observation, Rule, Skill
from ..contract.verdict import Verdict
from ..fixture.facts import collect_facts
from ..fixture.route import RouteFn, build_index, route_fixture
from ..metrics.aggregate import aggregate, case_verdict
from ..metrics.rules import evaluate_rules


@dataclass
class RunOptions:
    router: Optional[RouteFn] = None
    rules: Tuple[Rule, ...] = ()
    note: str = ""


@dataclass
class RunResult:
    summary: Any
    corpus_digest: str = ""
    elapsed_ms: int = 0
    meta: Dict[str, Any] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# 单条用例
# ---------------------------------------------------------------------------

def _route_findings(case: EvalCase, routed: str) -> List[Finding]:
    out: List[Finding] = []
    if case.expected:
        ok = (routed == case.expected)
        out.append(Finding(
            case_id=case.id, rule_id="ROUTE-EXPECTED", kind="expected",
            ok=ok,
            detail="路由到 %s，期望 %s" % (routed or "(空)", case.expected)
            if not ok else "命中 %s" % routed,
            severity="fail",
            expected=case.expected, actual=routed,
        ))
    for f in case.forbidden:
        if routed == f:
            out.append(Finding(
                case_id=case.id, rule_id="ROUTE-FORBIDDEN",
                kind="forbidden", ok=False,
                detail="路由到禁用技能 %s" % f, severity="fail",
                expected="!= %s" % f, actual=routed,
            ))
    return out


def run_case(case: EvalCase, skills: Sequence[Skill], index: Dict[str, Any],
             opts: RunOptions) -> CaseResult:
    t0 = time.time()
    router = opts.router or route_fixture
    routed = ""
    score = 0.0
    reasons: Tuple[str, ...] = ()
    err = ""
    try:
        if router is route_fixture:
            res = route_fixture(case.query, skills, index=index)
        else:
            res = router(case.query, skills)
        routed, score, reasons = res.skill, res.score, tuple(res.reason)
    except Exception as exc:            # noqa: BLE001
        err = "%s: %s" % (type(exc).__name__, exc)

    obs = Observation(
        case_id=case.id, query=case.query,
        response="routed=%s score=%.3f reasons=%s"
                 % (routed or "(none)", score, "; ".join(reasons)),
        routed_skill=routed, routed_score=score, routed_reason=reasons,
        latency_ms=int((time.time() - t0) * 1000),
        tokens=len((case.query or "").split()),
        error=err,
    )
    findings = _route_findings(case, routed)
    if err:
        findings.append(Finding(
            case_id=case.id, rule_id="ROUTE-ERROR", kind="ERROR", ok=False,
            detail="路由调用失败：%s" % err, severity="error"))
    if opts.rules:
        facts = collect_facts(obs)
        findings.extend(evaluate_rules(opts.rules, facts))

    verdict = case_verdict(findings)
    if err and verdict != Verdict.ERROR:
        verdict = Verdict.ERROR
    return CaseResult(case_id=case.id, verdict=str(verdict),
                      findings=findings, observed=obs,
                      latency_ms=obs.latency_ms)


# ---------------------------------------------------------------------------
# 套件
# ---------------------------------------------------------------------------

def run_cases(cases: Sequence[EvalCase], skills: Sequence[Skill],
              opts: Optional[RunOptions] = None) -> List[CaseResult]:
    opts = opts or RunOptions()
    index = build_index(skills)
    return [run_case(c, skills, index, opts) for c in cases]


def run_suite(skills: Sequence[Skill], cases: Sequence[EvalCase],
              rules: Sequence[Rule] = (), router: Optional[RouteFn] = None
              ) -> RunResult:
    from ..fixture.corpus import build_corpus
    t0 = time.time()
    opts = RunOptions(router=router, rules=tuple(rules))
    results = run_cases(cases, skills, opts)
    summary = aggregate(results)
    corpus = build_corpus(skills, cases)
    return RunResult(
        summary=summary, corpus_digest=corpus.digest,
        elapsed_ms=int((time.time() - t0) * 1000),
        meta={"corpus": corpus.to_dict()},
    )
