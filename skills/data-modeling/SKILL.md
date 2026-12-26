---
name: data-modeling
description: 数据建模：从需求抽实体关系，设计表结构、范式取舍与索引策略
triggers:
  - 帮我设计表结构
  - 数据建模怎么做
  - ER 图怎么画
  - 实体关系
keywords: [表结构, er 图, 实体, 关系, 范式, 建模, 主键, 外键]
when_not_use: [查询优化, 数据清洗]
category: data
tags: [database, modeling]
version: 1.0.0
---

# 数据建模

## 步骤
1. 先列实体与关系（1:1 / 1:N / N:M）
2. 给主键与外键，标注唯一约束
3. 范式化到 3NF 后按查询场景有选择地反范式
4. 为高频查询列索引策略

