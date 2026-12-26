# sla-slo

> 技能说明页（由 `skills/sla-slo/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `sla-slo` |
| 分类 | ops |
| 版本 | 1.0.0 |
| 标签 | sre, reliability |

**描述**：定义服务水平目标：把可靠性诉求写成 SLI/SLO/错误预算，并给出观测与告警口径

## 触发短语（triggers）

- `怎么定 SLO`
- `错误预算怎么算`
- `SLA 怎么写`
- `服务水平目标`

## 关键词（keywords）

`sla`, `slo`, `sli`, `错误预算`, `可用性`, `可靠性`, `指标`

## 不适用场景（when_not_use）

- 容量规划
- 故障复盘

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `sla-slo` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "sla-slo"` 的用例
- 规则：`corpora/rules-response.json`
