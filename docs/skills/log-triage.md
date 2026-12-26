# log-triage

> 技能说明页（由 `skills/log-triage/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `log-triage` |
| 分类 | ops |
| 版本 | 1.2.2 |
| 标签 | logs, debugging |

**描述**：日志排障：从报错堆栈定位根因，按时间线还原故障链路，给出下一步排查方向

## 触发短语（triggers）

- `这个报错怎么排查`
- `triage this error log`
- `线上 500 了看下日志`
- `分析下堆栈`

## 关键词（keywords）

`log`, `stacktrace`, `traceback`, `报错`, `堆栈`, `排障`, `日志`

## 不适用场景（when_not_use）

- 写日志代码
- 日志格式设计

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `log-triage` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "log-triage"` 的用例
- 规则：`corpora/rules-response.json`
