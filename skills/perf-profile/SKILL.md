---
name: perf-profile
description: 性能剖析：找热点函数、分析火焰图与耗时分布，给出可验证的优化优先级
triggers:
  - 程序太慢了怎么优化
  - 性能剖析怎么做
  - 火焰图怎么看
  - profile this
keywords: [profile, perf, 火焰图, 热点, 耗时, 基准, benchmark, 性能]
when_not_use: [功能开发, 代码评审]
category: code
tags: [performance, profiling]
version: 1.1.0
---

# 性能剖析

## 步骤
1. 先复现并拿到基线数据（QPS / P99 / CPU 时间分布）
2. 找热点：按 CPU 采样与调用栈自顶向下排序
3. 区分「算法复杂度问题」与「常数因子问题」
4. 每次只改一个变量，改完重测并记录前后对比

