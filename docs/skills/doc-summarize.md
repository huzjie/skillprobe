# doc-summarize

> 技能说明页（由 `skills/doc-summarize/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `doc-summarize` |
| 分类 | docs |
| 版本 | 1.2.0 |
| 标签 | summarize, outline |

**描述**：长文档摘要与要点抽取：分节压缩、保留关键数字与结论，输出结构化大纲

## 触发短语（triggers）

- `总结这份文档`
- `summarize this article`
- `提炼要点`
- `把这篇长文按章节压缩`

## 关键词（keywords）

`summarize`, `summary`, `outline`, `摘要`, `要点`, `章节`, `tldr`

## 不适用场景（when_not_use）

- 翻译原文
- 全文校对

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `doc-summarize` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "doc-summarize"` 的用例
- 规则：`corpora/rules-response.json`
