# perf-profile

> 技能说明页（由 `skills/perf-profile/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `perf-profile` |
| 分类 | code |
| 版本 | 1.1.0 |
| 标签 | performance, profiling |

**描述**：性能剖析：找热点函数、分析火焰图与耗时分布，给出可验证的优化优先级

## 触发短语（triggers）

- `程序太慢了怎么优化`
- `性能剖析怎么做`
- `火焰图怎么看`
- `profile this`

## 关键词（keywords）

`profile`, `perf`, `火焰图`, `热点`, `耗时`, `基准`, `benchmark`, `性能`

## 不适用场景（when_not_use）

- 功能开发
- 代码评审

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `perf-profile` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "perf-profile"` 的用例
- 规则：`corpora/rules-response.json`
