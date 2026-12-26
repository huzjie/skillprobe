"""L5 harness 层 —— 把「路由 → 观测 → 规则 → 聚合」串成一次 run。

这里能做 I/O；语义模块（contract/spec/metrics）不许反向依赖它。
"""

from .runner import run_cases, run_suite, RunOptions, RunResult
from .baseline import write_baseline, baseline_from_summary, BaselineStore
from .web import serve_report, render_dashboard_html

__all__ = [
    "run_cases", "run_suite", "RunOptions", "RunResult", "write_baseline",
    "baseline_from_summary", "BaselineStore", "serve_report",
    "render_dashboard_html",
]
