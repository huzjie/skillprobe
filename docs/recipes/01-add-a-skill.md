# 配方 01 · 新增一个技能并让它能被路由到

1. 建目录 `skills/<name>/SKILL.md`，frontmatter 至少要有
   `name` / `description` / `triggers` / `keywords`：

```markdown
---
name: csv-join
description: 把多份 CSV 按主键做连接，并处理列名冲突
triggers:
  - 连接 csv 表
  - join csv files
keywords: [csv, join, 连接, 主键]
when_not_use: [数据清洗]
category: data
tags: [csv]
version: 1.0.0
---
```

2. 给它写 3-5 条用例（含 1 条难度为 hard 的），放进 `corpora/cases.jsonl`。

3. 跑校验与评测：

```bash
python -m skillprobe validate --skills skills --cases corpora/cases.jsonl
python -m skillprobe run --preset smoke
```

4. 若新技能挤占了老技能的路由，看 `routed_score` 的 `reason`：
   通常是新技能的关键词太泛（比如把 `csv` 当 trigger）。

5. 存新基线（用例变了，旧基线会报 missing）：
   `python -m skillprobe baseline --label v2`
