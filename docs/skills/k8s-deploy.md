# k8s-deploy

> 技能说明页（由 `skills/k8s-deploy/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `k8s-deploy` |
| 分类 | ops |
| 版本 | 1.1.1 |
| 标签 | kubernetes, devops |

**描述**：Kubernetes 部署排障与配置：写 Deployment/Service/Ingress 清单，排查 Pod 不启动

## 触发短语（triggers）

- `pod 一直重启怎么办`
- `写个 k8s deployment yaml`
- `kubectl 排查`
- `容器起不来`

## 关键词（keywords）

`kubernetes`, `k8s`, `pod`, `deployment`, `kubectl`, `容器`, `ingress`, `重启`

## 不适用场景（when_not_use）

- 镜像构建
- 本地开发

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `k8s-deploy` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "k8s-deploy"` 的用例
- 规则：`corpora/rules-response.json`
