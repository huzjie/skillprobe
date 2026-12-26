# ADR-0002 四值裁决：PASS / WARN / FAIL / ERROR

## 背景
早期只有 pass/fail 两值。结果「评测自己坏了」（正则非法、
事实缺失）也被记成 FAIL，门禁上看不出该改谁。

## 决定
四值 + 合并律 `ERROR > FAIL > WARN > PASS`：
- `ERROR` 表示评测不可信（求值异常、未知 kind、事实缺失）
- `FAIL` 表示评测可信且不合格
- `WARN` 表示不合格但不阻断
`is_blocking()` 只拦 FAIL 与 ERROR。

## 后果
- CI 里能区分「代码有问题」和「评测有问题」
- 未知 kind 不再静默通过（沉默失效比没有检查器更糟）
- 代价：所有聚合路径都必须走 `combine()`，不能随意 `any()`
