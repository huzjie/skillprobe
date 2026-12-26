---
name: regex-builder
description: 构造并解释正则表达式：给定样例串验证匹配与不匹配，解释每个分组的含义
triggers:
  - 帮我写个正则
  - build a regex for this
  - 这个正则什么意思
  - 匹配邮箱的正则
keywords: [regex, regexp, 正则, 匹配, 分组, pattern, 提取]
when_not_use: [全文搜索, 字符串替换批处理]
category: code
tags: [regex, text]
version: 1.0.3
---

# 正则构造

## 步骤
1. 先要 2-3 条「必须匹配」与 2-3 条「必须不匹配」的样例
2. 写出正则后逐条回测样例
3. 逐段解释每个分组的含义（用到什么量词、是否贪婪）
4. 提醒潜在的灾难性回溯点

