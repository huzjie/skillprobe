# 规则集迁移：从旧版本升到新版本

## 场景

你原来在 `corpora/rules-response.json` 里写了 6 条规则，
现在要升级到新的 rule kind（比如 `test_lines`）。

## 步骤

1. 先在 `docs/` 或 ADR 里写清迁移原因
2. 改 `corpora/rules-*.json`
3. 跑 `python tools/check_corpus.py`（它会用 schema 校验每条规则）
4. 跑 `python -m skillprobe validate` 看结构
5. 跑 `python -m skillprobe run --preset release --no-write` 看有无告警
6. 重新生成基线：`python -m skillprobe baseline --preset release --out baselines/v2.json`

## 注意事项

- 旧规则 `id` 不要改（账本与报告按 id 对账）
- `severity` 从 `fail` 降到 `warn` 会让门禁变松，要在 changelog 里写清楚
- 新增规则默认为 `fail`，需要 `--baseline` 对比确认没有新失败
