# openapi-doc

> 技能说明页（由 `skills/openapi-doc/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `openapi-doc` |
| 分类 | docs |
| 版本 | 1.0.2 |
| 标签 | api, documentation |

**描述**：根据接口代码生成 OpenAPI / Swagger 描述，补全请求响应示例与错误码说明

## 触发短语（triggers）

- `生成 openapi 文档`
- `写个 swagger 描述`
- `接口文档怎么生成`
- `openapi schema`

## 关键词（keywords）

`openapi`, `swagger`, `接口文档`, `schema`, `参数`, `响应`, `paths`

## 不适用场景（when_not_use）

- 设计新接口
- 接口性能优化

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `openapi-doc` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "openapi-doc"` 的用例
- 规则：`corpora/rules-response.json`
