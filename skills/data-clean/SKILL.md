---
name: data-clean
description: 清洗表格数据：去重、缺失值填充、类型规范化、异常值检测
triggers:
  - 清洗这份数据
  - clean csv data
keywords: [数据清洗, 清洗, 字段画像, 去重, 缺失值, 异常值, 清洗策略]
when_not_use: [可视化, 建模]
category: data
tags: [data, csv]
version: 1.0.0
---

# 表格数据清洗

## 步骤
1. 先列字段画像：类型、空值率、唯一值数
2. 去重（整行 + 主键）
3. 缺失值：按业务规则填，不瞎填默认值
4. 异常值：给阈值与判定理由
5. 输出清洗报告 + 清洗后的数据
