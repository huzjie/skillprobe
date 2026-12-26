---
name: mcp-server
description: 编写与调试 MCP 服务：定义 tool 的输入输出 schema、错误处理、权限与调用约束
triggers:
  - 写个 mcp server
  - mcp tool 怎么定义
  - mcp 协议调试
  - 把接口包成 mcp
keywords: [mcp, tool, schema, 协议, server, 工具调用, stdio]
when_not_use: [设计 REST 接口, 提示词优化]
category: ai
tags: [mcp, tools]
version: 1.0.0
---

# MCP 服务开发

## 步骤
1. 先列工具清单：每个 tool 的 name / 入参 / 出参 / 何时该被调用
2. 入参用 JSON Schema 严格定义，必填项要标 required
3. 错误返回结构化信息，别把异常直接抛给模型
4. 给「不调用」的负向说明，避免模型滥用工具

