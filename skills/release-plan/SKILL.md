---
name: release-plan
description: 制定发布计划：灰度批次、回滚点、验证清单与风险预案，按依赖排期
triggers:
  - 排一下发布计划
  - release plan
  - 上线步骤怎么写
  - 灰度发布怎么安排
keywords: [release, 灰度, 上线, 回滚, 批次, 计划, 验证]
when_not_use: [生成发布说明, 项目排期]
category: ops
tags: [release, planning]
version: 1.0.1
---

# 发布计划

## 步骤
1. 先列变更项与依赖关系（谁必须先发）
2. 分批：金丝雀 → 小比例 → 全量，每批给放量条件
3. 每批写回滚点与触发条件
4. 上线后验证清单：接口、指标、日志关键词

