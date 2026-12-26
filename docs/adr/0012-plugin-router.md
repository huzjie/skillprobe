# ADR-0012 路由可插拔：fixture 是默认，插件是扩展

## 背景
fixture 路由是关键词路由，做不到语义泛化；但真实模型路由
不确定、要做回归对比。两者都需要。

## 决定
路由签名固定为 `(query, skills) -> RouteResult`：
- 默认 `route_fixture`（确定性，用于门禁）
- 插件 `load_plugin(path)` 加载 `route(query, skills)` 函数，
  返回 dict / RouteResult / str 都做形状归一化
- 插件路由得到的结果可以跑评测，但**不能替代门禁基线**

## 后果
- 想接真实模型/人工标注，写一个 .py 插件即可
- 门禁永远基于确定性路由，避免「模型抽风导致门禁抖动」
- 代价：插件返回形状要归一化，脏返回值会被统一成 RouteResult
