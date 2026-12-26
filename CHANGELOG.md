# Changelog

All notable changes to this project are documented in this file.
本项目从 1.0.0 起按 [Semantic Versioning](https://semver.org/lang/zh-CN/) 记录。

## [1.0.0] - 2026-12-26

### Added
- **确定性路由** `skillprobe/fixture/route.py`：词元重叠（去重后 ≥2 命中才计分）+ anchor 倍率
  + `MIN_SCORE=0.10` 拒答阈值；支持插件路由 `route_plugin`。
- **四值裁决** `PASS / WARN / FAIL / ERROR`，排序 `ERROR > FAIL > WARN > PASS`，
  `is_blocking()` 只拦 `FAIL` 与 `ERROR`。
- **规则引擎** `skillprobe/metrics/rules.py`：12 种 rule kind
  （`must_contain` / `must_not_contain` / `min_len` / `max_len` / `max_lines` /
  `min_lines` / `regex` / `not_regex` / `one_of` / `not_one_of` / `test_lines` /
  `must_match`），未知 kind 或事实缺失 → `Finding(kind="ERROR")` 而非静默通过。
- **基线回归** `skillprobe/metrics/regression.py`：`RegressionDiff` 回答「这次比上次差了吗」
  （`new_failures` / `fixed` / `score_delta` / `verdict_changed`）。
- **哈希链账本** `skillprobe/runtime/journal.py`：
  `entry_hash = sha256(seq|ts|kind|subject|digest|verdict|prev_hash)`，`GENESIS` 为 64 个 `0`，
  `verify_journal()` 逐条重算，改字段/删行/断链全抓。
- **报告三渲染**：text / md（`html.escape`）/ json（schema `skillprobe.report/1`）。
- **本地只读看板** `skillprobe/harness/web.py`：stdlib `HTTPServer`，`/` 与 `/healthz`，无 POST。
- **自检注册表** `skillprobe/evals/registry.py`：`pkgutil` 扫 `g_*.py` + `__sp_group__`；
  5 组 41 项检查。
- **CLI 8 个子命令**：`validate` / `run` / `gate` / `baseline` / `journal` / `doctor` / `serve` / `list`，
  退出码 0/1/2。
- **零第三方依赖**：纯标准库，`tools/check_deps.py`（AST 扫 import）守住。
- **8 道门禁**：依赖 / 分层 / 预设 / schema / 语料 / 文档 / 口径 / 健康检查。
- **6 份配置预设**：`smoke` / `strict` / `release` / `nightly` / `ci` / `canary`。
- **3 份 JSON Schema**：`preset` / `case` / `rule`。
- **26 个技能资产** + **101 条用例**（98 正例 + 3 负向）+ **150 条单测** + **41 个示例**。
- **文档**：12 篇 ADR、5 篇 guides、5 篇 recipes。
- **部署**：Docker / Compose / K8s / Helm / systemd / nginx；3 套 GitHub Actions。

### Design notes
- ADR-0004：`_overlap` 要求去重命中 ≥2（「今天天气」不能因为共享「天」字被任何技能捞走）。
- ADR-0005：anchor 倍率 + `MIN_SCORE` 阈值——拒答是正确行为，不是失败。
- ADR-0008：自写递归下降 YAML frontmatter 解析器（零依赖 + 支持 dict 列表项）。
- ADR-0009：`pkgutil` 注册表发现检查组，零组直接 `ok=False`（防「静默无检查」）。

[1.0.0]: https://github.com/huzjie/skillprobe/releases/tag/v1.0.0
