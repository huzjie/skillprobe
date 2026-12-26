# translate

> 技能说明页（由 `skills/translate/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `translate` |
| 分类 | writing |
| 版本 | 1.0.0 |
| 标签 | translate, i18n |

**描述**：中英互译，保留术语表与原始格式（代码块、Markdown 标题不翻译）

## 触发短语（triggers）

- `翻译这段`
- `translate to english`

## 关键词（keywords）

`翻译`, `中译英`, `术语`, `本地化`

## 不适用场景（when_not_use）

- 总结
- 改写

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `translate` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "translate"` 的用例
- 规则：`corpora/rules-response.json`
