# data-clean

> 技能说明页（由 `skills/data-clean/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `data-clean` |
| 分类 | data |
| 版本 | 1.0.0 |
| 标签 | data, csv |

**描述**：清洗表格数据：去重、缺失值填充、类型规范化、异常值检测

## 触发短语（triggers）

- `清洗这份数据`
- `clean csv data`

## 关键词（keywords）

`数据清洗`, `清洗`, `字段画像`, `去重`, `缺失值`, `异常值`, `清洗策略`

## 不适用场景（when_not_use）

- 可视化
- 建模

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `data-clean` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "data-clean"` 的用例
- 规则：`corpora/rules-response.json`
