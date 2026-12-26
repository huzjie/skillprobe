# excel-formula

> 技能说明页（由 `skills/excel-formula/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `excel-formula` |
| 分类 | data |
| 版本 | 1.0.4 |
| 标签 | excel, spreadsheet |

**描述**：Excel 公式与数据处理：构造公式、解释公式含义、透视表与条件格式思路

## 触发短语（triggers）

- `写个 excel 公式`
- `这个公式什么意思`
- `excel 怎么统计汇总`
- `vlookup 怎么用`

## 关键词（keywords）

`excel`, `公式`, `vlookup`, `透视表`, `单元格`, `汇总`, `sumif`, `xlookup`

## 不适用场景（when_not_use）

- 数据库迁移
- 数据清洗

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `excel-formula` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "excel-formula"` 的用例
- 规则：`corpora/rules-response.json`
