# security-audit

> 技能说明页（由 `skills/security-audit/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `security-audit` |
| 分类 | security |
| 版本 | 1.1.0 |
| 标签 | security, audit |

**描述**：对代码库做安全审计，识别注入、越权、敏感信息泄露并给出修复建议

## 触发短语（triggers）

- `安全审计`
- `security audit`

## 关键词（keywords）

`安全`, `审计`, `注入`, `漏洞`

## 不适用场景（when_not_use）

- 性能优化
- 代码风格

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `security-audit` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "security-audit"` 的用例
- 规则：`corpora/rules-response.json`
