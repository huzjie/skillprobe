# 事实表（Facts）

规则引擎不直接看原始文本，而是看**事实**。这层解耦让「新增一种规则」
变成「新增一个事实」，不用改求值器。

## 事实从哪里来

`fixture/facts.py` 的 `collect_facts(obs)` 把一次 `Observation` 展开成
`FixtureFacts.values`（一个 dict）。

## 事实清单

| 事实名 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `case_id` | str | obs.case_id | 用例 id |
| `query` | str | obs.query | 查询原文 |
| `response` | str | obs.response | 响应文本（路由结果序列化） |
| `routed_skill` | str | obs.routed_skill | 命中的技能名 |
| `routed_score` | float | obs.routed_score | 路由分数 |
| `routed_reason` | list[str] | obs.routed_reason | 理由列表 |
| `latency_ms` | int | obs.latency_ms | 耗时 |
| `tokens` | int | obs.tokens | token 数（无则 0） |
| `error` | str | obs.error | 错误信息（无则空串） |
| `response_len` | int | len(text) | 响应字符数 |
| `response_lines` | int | 非空行数 | 行数 |
| `words` | int | len(tokens(text)) | 词元数 |
| `empty` | bool | 是否空白 | 是否空响应 |
| `has_error` | bool | bool(obs.error) | 是否出错 |

## 缺失即 ERROR

规则引用的事实不存在时 → `Finding(kind="ERROR")`，**不是静默通过**。
见 `metrics/rules.py` 的 `evaluate_rule`。

## 新增一个事实

1. 在 `collect_facts` 的 `values` 里加一项
2. 在 `docs/facts/README.md` 本表里补一行
3. 写一条用到它的规则验证
