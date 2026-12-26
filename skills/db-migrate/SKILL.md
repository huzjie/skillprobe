---
name: db-migrate
description: 数据库结构变更与迁移：写迁移脚本、回滚方案、兼容旧版本的数据回填步骤
triggers:
  - 写个数据库迁移脚本
  - alter table 加字段
  - migration script
  - 数据迁移怎么做
keywords: [migration, alter table, schema, 迁移, 回滚, 加字段, 索引变更]
when_not_use: [查询优化, 数据清洗]
category: data
tags: [database, migration]
version: 1.0.1
---

# 数据库迁移

## 步骤
1. 先确认变更是否可在线执行（锁表风险评估）
2. 给出「向前迁移 + 回滚脚本」成对写出
3. 有数据回填时拆成「加列 → 回填 → 加约束」三步
4. 标注执行窗口与注意事项

