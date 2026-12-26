"""产物导出：把一次 GateOutcome 落成几个文件（报告 + json + 基线）。"""

from __future__ import annotations

import os
from typing import Any, Dict, Optional

from ..contract.models import Baseline, CaseResult
from ..harness.baseline import baseline_from_summary
from ..report.render_json import render_json
from ..report.render_md import render_markdown
from ..report.render_text import render_text
from .gateway import GateOutcome


def export_report(outcome: GateOutcome, out_dir: str,
                  extra: Optional[Dict[str, Any]] = None) -> Dict[str, str]:
    """写出 report.md / report.json / report.txt，返回路径表。"""
    os.makedirs(out_dir, exist_ok=True)
    cases: list[CaseResult] = list(outcome.run.summary.cases)
    extra = dict(extra or {})
    extra.setdefault("gate", outcome.gate.to_dict())
    extra.setdefault("corpus_digest", outcome.corpus_digest)

    md = render_markdown(outcome.run.summary, cases, extra)
    js = render_json(outcome.run.summary, cases, extra)
    txt = render_text(outcome.run.summary, cases)
    paths = {
        "md": os.path.join(out_dir, "report.md"),
        "json": os.path.join(out_dir, "report.json"),
        "txt": os.path.join(out_dir, "report.txt"),
    }
    with open(paths["md"], "w", encoding="utf-8", newline="\n") as f:
        f.write(md)
    with open(paths["json"], "w", encoding="utf-8", newline="\n") as f:
        f.write(js)
    with open(paths["txt"], "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)
    return paths


def write_baseline_export(path: str, outcome: GateOutcome,
                          label: str = "baseline") -> Baseline:
    b = baseline_from_summary(outcome.run.summary,
                              outcome.run.summary.cases, label=label)
    from ..harness.baseline import write_baseline
    write_baseline(path, b)
    return b
