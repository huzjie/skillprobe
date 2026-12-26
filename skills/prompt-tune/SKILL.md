---
name: prompt-tune
description: 优化提示词：拆解角色/任务/约束/输出格式，给出可复用的提示词模板与评测用例
triggers:
  - 帮我优化提示词
  - prompt 怎么写更好
  - 把这段 prompt 改一下
  - 提示词模板
keywords: [prompt, 提示词, 角色, 约束, 输出格式, 模板, 指令]
when_not_use: [代码评审, 文档翻译]
category: ai
tags: [prompt-engineering, llm]
version: 1.3.1
---

# 提示词优化

## 步骤
1. 先明确目标：模型要产出什么、给谁看、怎么判断好坏
2. 四段式骨架：角色 → 任务 → 约束 → 输出格式
3. 给出正反例（few-shot）而不是空说「要准确」
4. 附 3 条评测用例，改完要能验证

