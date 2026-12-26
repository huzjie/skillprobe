---
name: chart-viz
description: 数据可视化选型与实现：根据数据特征选 Chart.js/ECharts 图表、配色与可读性要点
triggers:
  - 这个数据用什么图展示
  - 画个折线图
  - echarts 配置怎么写
  - 图表怎么选
keywords: [chart, 图表, 可视化, echarts, chart.js, 折线图, 柱状图, 配色]
when_not_use: [数据清洗, 文档排版]
category: data
tags: [visualization, chart]
version: 1.0.0
---

# 数据可视化

## 步骤
1. 先判断数据维度：时间序列 / 类别对比 / 占比 / 分布
2. 按维度选图：折线→趋势，柱状→对比，饼图只用于「极少类别占比」
3. 给出最小可用配置（数据 + 轴 + 图例）
4. 提醒：双轴慎用、配色对比度、移动端可读性

