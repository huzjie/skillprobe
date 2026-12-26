"""Markdown 报告（PR 评论 / 工件）。所有字段都做 html.escape 防注入。"""

from __future__ import annotations

from html import escape
from typing import Any, Dict, Optional, Sequence

from ..contract.models import CaseResult


def _v(x: Any) -> str:
    return escape(str(x), quote=True)


def render_markdown(summary: Any, cases: Sequence[CaseResult],
                    extra: Optional[Dict[str, Any]] = None) -> str:
    extra = extra or {}
    out: List[str] = []
    out.append("# skillprobe 评测报告")
    out.append("")
    out.append("**裁决**：`%s`　**通过率**：%.1f%%（%d/%d）"
               % (_v(summary.verdict), summary.pass_rate * 100,
                  summary.passed, summary.total))
    out.append("")
    if extra.get("corpus_digest"):
        out.append("语料指纹：`%s`" % _v(extra["corpus_digest"]))
        out.append("")
    out.append("| 用例 | 裁决 | 失败项 |")
    out.append("|---|---|---|")
    for c in cases:
        bad = [f.rule_id for f in c.findings if not f.ok]
        out.append("| %s | %s | %s |"
                   % (_v(c.case_id), _v(c.verdict),
                      _v(", ".join(bad)) if bad else "—"))
    out.append("")
    out.append("## 失败明细")
    out.append("")
    for c in cases:
        for f in c.findings:
            if f.ok:
                continue
            out.append("- **%s / %s**（%s）：%s"
                       % (_v(c.case_id), _v(f.rule_id), _v(f.kind),
                          _v(f.detail)))
    out.append("")
    return "\n".join(out)
