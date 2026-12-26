# ADR-0021 报告三渲染共用同一份摘要对象

## 背景
text / markdown / json 三种报告容易各算一套数，导致「txt 说 89 通过、
json 说 88」这种不一致。

## 决定
三个渲染函数只接受同一个 `SuiteSummary` 对象，不重新计算。
json 带 `schema: skillprobe.report/1` 版本号，便于后续演进。

## 后果
- 三份报告数字永远一致
- json 有 schema 版本，消费方可按版本分支
