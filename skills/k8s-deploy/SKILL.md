---
name: k8s-deploy
description: Kubernetes 部署排障与配置：写 Deployment/Service/Ingress 清单，排查 Pod 不启动
triggers:
  - pod 一直重启怎么办
  - 写个 k8s deployment yaml
  - kubectl 排查
  - 容器起不来
keywords: [kubernetes, k8s, pod, deployment, kubectl, 容器, ingress, 重启]
when_not_use: [镜像构建, 本地开发]
category: ops
tags: [kubernetes, devops]
version: 1.1.1
---

# Kubernetes 部署

## 步骤
1. 先看 Pod 状态：Pending（调度/资源）→ CrashLoopBackOff（启动失败）→ ImagePullBackOff
2. 给到对应的 kubectl describe / logs 命令
3. 写出最小可用清单（Deployment + Service + 探针）
4. 提醒资源 limits 与探针阈值

