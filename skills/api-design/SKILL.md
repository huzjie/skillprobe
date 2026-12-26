---
name: api-design
description: 设计 REST API：资源建模、分页、错误码、版本化与 OpenAPI 描述
triggers:
  - 设计 API
  - design rest api
keywords: [api, 接口, openapi, 资源建模, 建模, 分页, 错误码, 版本, 片段]
when_not_use: [前端页面, 数据库选型]
category: engineering
tags: [api, rest]
version: 1.0.0
---

# REST API 设计

## 步骤
1. 资源与关系建模（名词复数）
2. 每个端点：方法 + 路径 + 入参 + 响应 + 错误码
3. 分页统一 cursor 或 offset
4. 给 OpenAPI 3.1 片段
