# data-modeling

> 技能说明页（由 `skills/data-modeling/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `data-modeling` |
| 分类 | data |
| 版本 | 1.0.0 |
| 标签 | database, modeling |

**描述**：数据建模：从需求抽实体关系，设计表结构、范式取舍与索引策略

## 触发短语（triggers）

- `帮我设计表结构`
- `数据建模怎么做`
- `ER 图怎么画`
- `实体关系`

## 关键词（keywords）

`表结构`, `er 图`, `实体`, `关系`, `范式`, `建模`, `主键`, `外键`

## 不适用场景（when_not_use）

- 查询优化
- 数据清洗

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `data-modeling` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "data-modeling"` 的用例
- 规则：`corpora/rules-response.json`
