# mcp-server

> 技能说明页（由 `skills/mcp-server/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `mcp-server` |
| 分类 | ai |
| 版本 | 1.0.0 |
| 标签 | mcp, tools |

**描述**：编写与调试 MCP 服务：定义 tool 的输入输出 schema、错误处理、权限与调用约束

## 触发短语（triggers）

- `写个 mcp server`
- `mcp tool 怎么定义`
- `mcp 协议调试`
- `把接口包成 mcp`

## 关键词（keywords）

`mcp`, `tool`, `schema`, `协议`, `server`, `工具调用`, `stdio`

## 不适用场景（when_not_use）

- 设计 REST 接口
- 提示词优化

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `mcp-server` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "mcp-server"` 的用例
- 规则：`corpora/rules-response.json`
