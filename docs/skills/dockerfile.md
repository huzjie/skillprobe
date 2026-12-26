# dockerfile

> 技能说明页（由 `skills/dockerfile/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `dockerfile` |
| 分类 | ops |
| 版本 | 1.2.0 |
| 标签 | docker, devops |

**描述**：编写与优化 Dockerfile：多阶段构建、层缓存利用、非 root 运行、镜像瘦身

## 触发短语（triggers）

- `写个 Dockerfile`
- `镜像太大怎么瘦身`
- `optimize dockerfile`
- `多阶段构建怎么写`

## 关键词（keywords）

`docker`, `dockerfile`, `image`, `镜像`, `多阶段`, `layer`, `构建`

## 不适用场景（when_not_use）

- k8s 部署清单
- 运行时性能调优

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `dockerfile` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "dockerfile"` 的用例
- 规则：`corpora/rules-response.json`
