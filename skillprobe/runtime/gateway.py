"""门禁编排：一次 run 的全流程（评测 → 基线对比 → 门禁 → 账本）。

这是「项目的主干」：cli 的 run / gate 子命令都调它。它负责把
spec → harness → metrics → report → runtime 串起来，并且保证
「每次裁决都留一条哈希链账本」。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence

from ..contract.models import Baseline, EvalCase, Rule, Skill
from ..harness.baseline import baseline_from_summary
from ..harness.runner import RunResult, run_suite
from ..metrics.regression import diff_baseline
from ..report.gate import GatePolicy, GateResult, decide_gate
from ..spec.validate import validate_all
from .journal import Journal, JournalEntry


@dataclass
class GateOutcome:
    run: RunResult
    gate: GateResult
    diff: Optional[Any] = None
    validation: Optional[Any] = None
    entry: Optional[JournalEntry] = None
    corpus_digest: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "verdict": self.gate.verdict,
            "gate": self.gate.to_dict(),
            "diff": self.diff.to_dict() if self.diff else None,
            "corpus_digest": self.corpus_digest,
            "entry": self.entry.to_dict() if self.entry else None,
        }


def run_gate(skills: Sequence[Skill], cases: Sequence[EvalCase],
             rules: Sequence[Rule] = (), *,
             policy: Optional[GatePolicy] = None,
             baseline: Optional[Baseline] = None,
             journal: Optional[Journal] = None,
             router: Any = None,
             strict: bool = True) -> GateOutcome:
    policy = policy or GatePolicy()
    validation = validate_all(skills, cases, rules)
    if strict and not validation.ok:
        # 校验不过就别跑评测：跑出来的结果没有意义，还可能误判通过
        from ..report.gate import GateResult as _GR
        bad = _GR(accepted=False, verdict="FAIL",
                  reasons=["校验未通过：%d 个错误"
                           % len(validation.errors)],
                  metrics={})
        empty = RunResult(summary=_empty_summary())
        return GateOutcome(run=empty, gate=bad, validation=validation)

    run = run_suite(skills, cases, rules, router=router)
    diff = None
    if baseline is not None:
        diff = diff_baseline(run.summary.cases, baseline,
                             run.summary.pass_rate,
                             tolerance=policy.tolerance,
                             fail_on_new_failure=not policy.allow_new_failures)
    gate = decide_gate(run.summary, diff, policy)

    entry = None
    if journal is not None:
        entry = journal.append(
            kind="run",
            subject="|".join(c.id for c in cases[:5])
                    + ("|…" if len(cases) > 5 else ""),
            digest=run.corpus_digest,
            verdict=gate.verdict,
            meta={"pass_rate": round(run.summary.pass_rate, 4),
                  "total": run.summary.total,
                  "reasons": gate.reasons[:5]},
        )
    return GateOutcome(run=run, gate=gate, diff=diff,
                       validation=validation, entry=entry,
                       corpus_digest=run.corpus_digest)


def _empty_summary() -> Any:
    from ..metrics.aggregate import SuiteSummary
    return SuiteSummary()
