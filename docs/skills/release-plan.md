# release-plan

> 技能说明页（由 `skills/release-plan/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `release-plan` |
| 分类 | ops |
| 版本 | 1.0.1 |
| 标签 | release, planning |

**描述**：制定发布计划：灰度批次、回滚点、验证清单与风险预案，按依赖排期

## 触发短语（triggers）

- `排一下发布计划`
- `release plan`
- `上线步骤怎么写`
- `灰度发布怎么安排`

## 关键词（keywords）

`release`, `灰度`, `上线`, `回滚`, `批次`, `计划`, `验证`

## 不适用场景（when_not_use）

- 生成发布说明
- 项目排期

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `release-plan` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "release-plan"` 的用例
- 规则：`corpora/rules-response.json`
