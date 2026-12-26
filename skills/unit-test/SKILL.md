---
name: unit-test
description: 为函数或模块生成单元测试：边界值、异常路径、等价类划分与断言设计
triggers:
  - 给这个函数写单测
  - write unit tests for this
  - 补一下测试用例
  - 边界条件怎么测
keywords: [unit test, pytest, coverage, 单测, 测试用例, 断言, 边界值]
when_not_use: [性能测试, 压测]
category: code
tags: [testing, unit-test]
version: 1.1.0
---

# 单元测试生成

## 步骤
1. 先列出被测函数的输入域与等价类
2. 每条用例只断言一件事，命名写清「输入_条件_期望」
3. 必须覆盖：正常路径、边界值、异常路径、空输入
4. 给出运行命令，保证可直接复制执行

