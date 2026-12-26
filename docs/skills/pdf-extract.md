# pdf-extract

> 技能说明页（由 `skills/pdf-extract/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `pdf-extract` |
| 分类 | docs |
| 版本 | 1.4.0 |
| 标签 | pdf, text |

**描述**：从 PDF 文档里提取正文文本、表格和元数据，支持按页范围抽取与编码修复

## 触发短语（triggers）

- `提取 PDF 里的文本`
- `extract text from pdf`
- `pdf parse tables`

## 关键词（keywords）

`pdf`, `parse`, `text`, `tables`, `解析`

## 不适用场景（when_not_use）

- 生成 PDF
- 排版

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `pdf-extract` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "pdf-extract"` 的用例
- 规则：`corpora/rules-response.json`
