# db-migrate

> 技能说明页（由 `skills/db-migrate/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `db-migrate` |
| 分类 | data |
| 版本 | 1.0.1 |
| 标签 | database, migration |

**描述**：数据库结构变更与迁移：写迁移脚本、回滚方案、兼容旧版本的数据回填步骤

## 触发短语（triggers）

- `写个数据库迁移脚本`
- `alter table 加字段`
- `migration script`
- `数据迁移怎么做`

## 关键词（keywords）

`migration`, `alter table`, `schema`, `迁移`, `回滚`, `加字段`, `索引变更`

## 不适用场景（when_not_use）

- 查询优化
- 数据清洗

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `db-migrate` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "db-migrate"` 的用例
- 规则：`corpora/rules-response.json`
