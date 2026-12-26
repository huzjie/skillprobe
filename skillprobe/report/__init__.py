"""L4 report 层 —— 把评测结果渲染成可读、可判定的报告。

- render_text.py : 终端可读（人看的）
- render_md.py   : Markdown（PR 评论 / 工件）
- render_json.py : 机器可读（CI / 下游）
- gate.py        : 发布门禁裁决（把一堆指标压成一个 accept/reject）
"""

from .render_text import render_text, render_summary_lines
from .render_md import render_markdown
from .render_json import render_json
from .gate import GatePolicy, GateResult, decide_gate

__all__ = [
    "render_text", "render_summary_lines", "render_markdown",
    "render_json", "GatePolicy", "GateResult", "decide_gate",
]
