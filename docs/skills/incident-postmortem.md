# incident-postmortem

> 技能说明页（由 `skills/incident-postmortem/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `incident-postmortem` |
| 分类 | ops |
| 版本 | 1.0.2 |
| 标签 | incident, postmortem |

**描述**：故障复盘：按时间线还原事件、区分直接原因与根因、给改进项与复盘结论

## 触发短语（triggers）

- `写这次故障的复盘`
- `incident postmortem`
- `故障根因怎么写`
- `事故报告`

## 关键词（keywords）

`postmortem`, `复盘`, `故障`, `事故`, `根因`, `时间线`, `改进项`

## 不适用场景（when_not_use）

- 日志排障
- 发布说明

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `incident-postmortem` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "incident-postmortem"` 的用例
- 规则：`corpora/rules-response.json`
