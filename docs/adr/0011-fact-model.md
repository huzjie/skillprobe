# ADR-0011 规则看「事实」而不是看原始文本

## 背景
如果规则引擎直接 regex 原始响应，那么每加一种断言都要改求值器；
而且「事实缺失」和「事实为空」没法区分。

## 决定
`fixture/facts.py` 把一次观测展开成事实表：
`response / response_len / response_lines / words / routed_skill /
routed_score / routed_reason / query / error / empty / has_error`。
规则通过 `scope` 选事实（response / query / routed）。
**事实缺失 ≠ 断言失败**：缺失直接给 ERROR（不猜、不当假）。

## 后果
- 新增断言类型 = 新增一个 kind 求值器（在 rules.py），不用动事实层
- 引用不存在的 scope 会明确报 ERROR，而不是静默当通过
- 代价：事实表要跟着观测模型一起演进
