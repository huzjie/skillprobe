# ADR-0001 分层单向依赖（contract 零 I/O）

## 背景
评测引擎最容易糊成一锅：路由、断言、报告、账本互相调用，
最后没人能说清「改一条规则」会波及哪些模块。

## 决定
按 9 层单向依赖组织：contract(0) → spec(1) → fixture(2) → metrics(3)
→ report(4) → harness(5) → runtime(6) → evals(7) / cli(8)。
低层不许 import 高层，`tools/check_layers.py` 在 CI 里强制检查。
`contract` 层零 I/O、零内部依赖 —— 它是可以被单测钉死语义的部分。

## 后果
- 新增 rule kind 只动 metrics，不碰报告与账本
- 换路由实现只动 fixture，fixture 只认 `(query, skills) -> RouteResult`
- 代价：某些「顺手调用」要多绕一层，必须显式传递数据
