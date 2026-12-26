"""终端可读报告（纯字符串拼接，无副作用）。"""

from __future__ import annotations

from typing import Any, Dict, List, Sequence

from ..contract.models import CaseResult


def render_summary_lines(summary: Any, cases: Sequence[CaseResult]
                         ) -> List[str]:
    lines: List[str] = []
    lines.append("=" * 60)
    lines.append("skillprobe 评测报告")
    lines.append("=" * 60)
    lines.append("裁决：%s    通过 %d/%d（%.1f%%）"
                 % (summary.verdict, summary.passed, summary.total,
                    summary.pass_rate * 100))
    lines.append("分布：PASS=%d WARN=%d FAIL=%d ERROR=%d"
                 % (summary.passed, summary.warned, summary.failed,
                    summary.errored))
    lines.append("-" * 60)
    for c in cases:
        if c.verdict == "PASS":
            lines.append("  ✓ %-28s PASS" % c.case_id)
            continue
        mark = "✗" if c.verdict == "FAIL" else (
            "!" if c.verdict == "WARN" else "E")
        lines.append("  %s %-28s %s" % (mark, c.case_id, c.verdict))
        for f in c.findings:
            if not f.ok:
                lines.append("      ├ %s [%s] %s"
                             % (f.rule_id, f.kind, f.detail))
    lines.append("=" * 60)
    return lines


def render_text(summary: Any, cases: Sequence[CaseResult]) -> str:
    return "\n".join(render_summary_lines(summary, cases))
