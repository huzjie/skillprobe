---
name: log-triage
description: 日志排障：从报错堆栈定位根因，按时间线还原故障链路，给出下一步排查方向
triggers:
  - 这个报错怎么排查
  - triage this error log
  - 线上 500 了看下日志
  - 分析下堆栈
keywords: [log, stacktrace, traceback, 报错, 堆栈, 500, 排障, 日志]
when_not_use: [写日志代码, 日志格式设计]
category: ops
tags: [logs, debugging]
version: 1.2.2
---

# 日志排障

## 步骤
1. 先定位首个异常（不是最后一个），找最早出现的错误行
2. 按时间线串起：触发请求 → 依赖调用 → 失败点
3. 给出「最可能根因」与「次可能根因」，并说明如何验证
4. 列出下一步要拉取的证据（哪个指标、哪个日志字段）

