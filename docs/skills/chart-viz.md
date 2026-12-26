# chart-viz

> 技能说明页（由 `skills/chart-viz/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `chart-viz` |
| 分类 | data |
| 版本 | 1.0.0 |
| 标签 | visualization, chart |

**描述**：数据可视化选型与实现：根据数据特征选 Chart.js/ECharts 图表、配色与可读性要点

## 触发短语（triggers）

- `这个数据用什么图展示`
- `画个折线图`
- `echarts 配置怎么写`
- `图表怎么选`

## 关键词（keywords）

`chart`, `图表`, `可视化`, `echarts`, `chart.js`, `折线图`, `柱状图`, `配色`

## 不适用场景（when_not_use）

- 数据清洗
- 文档排版

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `chart-viz` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "chart-viz"` 的用例
- 规则：`corpora/rules-response.json`
