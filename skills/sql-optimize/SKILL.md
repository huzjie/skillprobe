---
name: sql-optimize
description: 分析并优化 SQL 慢查询：读执行计划 EXPLAIN、给出索引建议、重写子查询
triggers:
  - 优化 sql 慢查询
  - 这条 SQL 为什么慢
  - explain 执行计划
  - subquery slow
keywords: [sql, 慢查询, 索引, 执行计划, explain, subquery, 全表扫描]
when_not_use: [建表, 数据迁移]
category: data
tags: [sql, performance]
version: 1.2.1
---

# SQL 慢查询优化

## 步骤
1. 先要 EXPLAIN 计划（没有就说明如何生成）
2. 指出瓶颈算子：全表扫描 / 嵌套循环 / 排序溢出
3. 给索引建议，注明选择性估计
4. 给重写方案并解释为什么更快
