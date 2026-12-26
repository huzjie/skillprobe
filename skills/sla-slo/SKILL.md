---
name: sla-slo
description: 定义服务水平目标：把可靠性诉求写成 SLI/SLO/错误预算，并给出观测与告警口径
triggers:
  - 怎么定 SLO
  - 错误预算怎么算
  - SLA 怎么写
  - 服务水平目标
keywords: [sla, slo, sli, 错误预算, 可用性, 可靠性, 指标]
when_not_use: [容量规划, 故障复盘]
category: ops
tags: [sre, reliability]
version: 1.0.0
---

# SLO 定义

## 步骤
1. 先选 SLI：延迟、错误率、可用性、吞吐
2. 把 SLI 写成「好事件 / 总事件」的比例
3. 定 SLO 与错误预算，并说明超预算后怎么办
4. 给出观测口径与告警阈值

