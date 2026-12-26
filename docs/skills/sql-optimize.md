# sql-optimize

> 技能说明页（由 `skills/sql-optimize/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `sql-optimize` |
| 分类 | data |
| 版本 | 1.2.1 |
| 标签 | sql, performance |

**描述**：分析并优化 SQL 慢查询：读执行计划 EXPLAIN、给出索引建议、重写子查询

## 触发短语（triggers）

- `优化 sql 慢查询`
- `这条 SQL 为什么慢`
- `explain 执行计划`
- `subquery slow`

## 关键词（keywords）

`sql`, `慢查询`, `索引`, `执行计划`, `explain`, `subquery`, `全表扫描`

## 不适用场景（when_not_use）

- 建表
- 数据迁移

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `sql-optimize` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "sql-optimize"` 的用例
- 规则：`corpora/rules-response.json`
