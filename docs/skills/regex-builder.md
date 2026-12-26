# regex-builder

> 技能说明页（由 `skills/regex-builder/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `regex-builder` |
| 分类 | code |
| 版本 | 1.0.3 |
| 标签 | regex, text |

**描述**：构造并解释正则表达式：给定样例串验证匹配与不匹配，解释每个分组的含义

## 触发短语（triggers）

- `帮我写个正则`
- `build a regex for this`
- `这个正则什么意思`
- `匹配邮箱的正则`

## 关键词（keywords）

`regex`, `regexp`, `正则`, `匹配`, `分组`, `pattern`, `提取`

## 不适用场景（when_not_use）

- 全文搜索
- 字符串替换批处理

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `regex-builder` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "regex-builder"` 的用例
- 规则：`corpora/rules-response.json`
