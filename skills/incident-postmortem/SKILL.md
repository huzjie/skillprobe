---
name: incident-postmortem
description: 故障复盘：按时间线还原事件、区分直接原因与根因、给改进项与复盘结论
triggers:
  - 写这次故障的复盘
  - incident postmortem
  - 故障根因怎么写
  - 事故报告
keywords: [postmortem, 复盘, 故障, 事故, 根因, 时间线, 改进项]
when_not_use: [日志排障, 发布说明]
category: ops
tags: [incident, postmortem]
version: 1.0.2
---

# 故障复盘

## 步骤
1. 时间线只写「发生了什么」，判断放后面
2. 区分：直接原因（触发点）→ 根本原因（为什么没被挡住）→ 放大因素
3. 改进项必须可验证：谁、做什么、什么时候算完成
4. 全文不追责，只讲机制缺了什么

