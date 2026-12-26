---
name: dockerfile
description: 编写与优化 Dockerfile：多阶段构建、层缓存利用、非 root 运行、镜像瘦身
triggers:
  - 写个 Dockerfile
  - 镜像太大怎么瘦身
  - optimize dockerfile
  - 多阶段构建怎么写
keywords: [docker, dockerfile, image, 镜像, 多阶段, layer, 构建]
when_not_use: [k8s 部署清单, 运行时性能调优]
category: ops
tags: [docker, devops]
version: 1.2.0
---

# Dockerfile 优化

## 步骤
1. 先数镜像层次，合并无关 RUN，把 COPY 放最后利用缓存
2. 多阶段构建：builder 层安装依赖，runtime 层只拷贝产物
3. 非 root 用户运行，声明 HEALTHCHECK
4. 给出 .dockerignore 建议

