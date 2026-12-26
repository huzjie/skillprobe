"""L3 metrics 层 —— 规则求值 + 聚合 + 统计。

- rules.py    : 12 种断言 kind 的求值器（纯函数，事实 → Finding）
- aggregate.py: 用例级 → 套件级的裁决聚合
- stats.py    : 通过率 / 分难度 / 失败热点
- regression.py: 与基线的差异（新增失败 / 修好 / 消失的用例）
"""

from .rules import evaluate_rule, evaluate_rules, RuleOutcome
from .aggregate import aggregate, SuiteSummary
from .stats import by_difficulty, by_tag, failure_clusters
from .regression import diff_baseline, RegressionDiff

__all__ = [
    "evaluate_rule", "evaluate_rules", "RuleOutcome", "aggregate",
    "SuiteSummary", "by_difficulty", "by_tag", "failure_clusters",
    "diff_baseline", "RegressionDiff",
]
