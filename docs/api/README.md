# skillprobe API 参考

本页按分层顺序列出主要公开 API。完整签名见源码 docstring。

## contract（层 0）

```python
from skillprobe.contract import (
    Verdict, combine, rank, is_blocking, severity,
    Skill, EvalCase, Rule, Observation, Finding, CaseResult, Baseline,
    normalize_text, tokens, cjk_ngrams, longest_common_substring,
)
```

| 符号 | 说明 |
|---|---|
| `Verdict` | `PASS` / `WARN` / `FAIL` / `ERROR`（StrEnum） |
| `combine(*vs)` | 取最严重的裁决 |
| `rank(v)` | 数值序：ERROR=3, FAIL=2, WARN=1, PASS=0 |
| `is_blocking(v)` | 只对 FAIL / ERROR 返回 True |
| `Skill` | 技能模型：name/description/triggers/keywords/when_not_use/category/tags/version |
| `EvalCase` | 用例：id/query/expected/forbidden/difficulty/tags/note |
| `Rule` | 规则：id/kind/value/message/severity/scope |
| `Observation` | 一次观测：query/response/routed_skill/routed_score/... |
| `Finding` | 单条断言结果：case_id/rule_id/kind/ok/detail/severity |
| `CaseResult` | 用例聚合结果：case_id/verdict/findings/... |
| `Baseline` | 基线快照：label/digest/pass_rate/case_verdicts/... |

## spec（层 1）

```python
from skillprobe.spec.loader import (
    load_skill_md, load_skills_dir, load_cases_file, load_rules_file,
    load_baseline_file, read_json, write_json, read_jsonl, write_jsonl,
)
from skillprobe.spec.validate import validate_all, validate_skill
from skillprobe.spec.frontmatter import parse_frontmatter, dump_frontmatter
```

`validate_all(skills, cases, rules) -> ValidationReport`，`report.ok` 表示是否合法。

## fixture（层 2）

```python
from skillprobe.fixture.route import (
    RouteResult, build_index, route_fixture, load_plugin, route_plugin,
    coverage, MIN_SCORE,
)
from skillprobe.fixture.facts import collect_facts
from skillprobe.fixture.corpus import build_corpus
```

`RouteResult(skill, score, reason, candidates)`。

## metrics（层 3）

```python
from skillprobe.metrics.rules import evaluate_rule, evaluate_rules
from skillprobe.metrics.aggregate import aggregate, case_verdict
from skillprobe.metrics.stats import by_difficulty, by_tag, failure_clusters
from skillprobe.metrics.regression import diff_baseline
```

## report（层 4）

```python
from skillprobe.report.render_text import render_text
from skillprobe.report.render_md import render_markdown
from skillprobe.report.render_json import render_json
from skillprobe.report.gate import GatePolicy, GateResult, decide_gate
```

## harness（层 5）

```python
from skillprobe.harness.runner import run_case, run_cases, run_suite, RunOptions
from skillprobe.harness.baseline import (
    BaselineStore, baseline_from_summary, write_baseline,
)
from skillprobe.harness.web import render_dashboard_html, serve_report
```

## runtime（层 6）

```python
from skillprobe.runtime.journal import Journal, verify_journal, GENESIS
from skillprobe.runtime.gateway import run_gate
from skillprobe.runtime.exporters import export_report
```

## evals（层 7）

```python
from skillprobe.evals.registry import load_all_groups, run_group, run_doctor
```

## CLI（层 8）

```python
from skillprobe.cli import main
```

全部子命令见 README「命令一览」。
