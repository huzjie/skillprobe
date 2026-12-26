---
name: openapi-doc
description: 根据接口代码生成 OpenAPI / Swagger 描述，补全请求响应示例与错误码说明
triggers:
  - 生成 openapi 文档
  - 写个 swagger 描述
  - 接口文档怎么生成
  - openapi schema
keywords: [openapi, swagger, 接口文档, schema, 参数, 响应, paths]
when_not_use: [设计新接口, 接口性能优化]
category: docs
tags: [api, documentation]
version: 1.0.2
---

# OpenAPI 文档

## 步骤
1. 先抽取路由表：path、method、参数、返回类型
2. 每个接口写清请求体与响应体示例
3. 错误码统一列出（4xx / 5xx 各覆盖哪些场景）
4. 用 $ref 复用公共 schema

