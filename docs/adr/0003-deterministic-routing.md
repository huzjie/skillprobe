# ADR-0003 路由必须确定性：同输入同输出

## 背景
门禁要做回归对比，「这次比上次差」必须能归因到输入变化
（技能描述、用例、规则），而不是模型抽风。真实 LLM 路由做不到。

## 决定
内置 fixture 路由是纯函数：`route(query, skills) -> RouteResult`。
分数 = trigger(1.0) + keyword(0.60×overlap) + desc(0.55×overlap)
+ category(0.35) + tag(0.12) − negative(0.30)，再乘 anchor 倍率。
排序 `(-score, name)` 保证平局也确定。

## 后果
- 40 条语料可以逐条复算，回归 diff 才有意义
- 真实模型接入走插件路由（`examples/12_plugin_router.py` 的约定），
  但那时的结论只能当「参考」，不能当门禁
- 代价：fixture 路由是关键词路由，做不到语义泛化；要靠语料覆盖
