---
name: code-review
description: 对代码变更做评审：找 bug、风险点、缺失的边界条件与测试覆盖，给出可执行的修改建议
triggers:
  - 帮我评审这段代码
  - review this pull request
  - code review
  - 这个函数有什么问题
keywords: [code_review, review, diff, pr, bug, 评审, 边界条件]
when_not_use: [写新功能, 设计架构]
category: code
tags: [code-review, quality]
version: 1.3.0
---

# 代码评审

## 步骤
1. 先确认变更范围（diff 行数与涉及文件）
2. 按「正确性 → 安全性 → 可维护性 → 测试覆盖」四层逐项过
3. 每条问题给出行号、现象、为什么是问题、建议怎么改
4. 明确区分「阻断」与「建议」两类意见

