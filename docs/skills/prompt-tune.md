# prompt-tune

> 技能说明页（由 `skills/prompt-tune/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `prompt-tune` |
| 分类 | ai |
| 版本 | 1.3.1 |
| 标签 | prompt-engineering, llm |

**描述**：优化提示词：拆解角色/任务/约束/输出格式，给出可复用的提示词模板与评测用例

## 触发短语（triggers）

- `帮我优化提示词`
- `prompt 怎么写更好`
- `把这段 prompt 改一下`
- `提示词模板`

## 关键词（keywords）

`prompt`, `提示词`, `角色`, `约束`, `输出格式`, `模板`, `指令`

## 不适用场景（when_not_use）

- 代码评审
- 文档翻译

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `prompt-tune` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "prompt-tune"` 的用例
- 规则：`corpora/rules-response.json`
