# ADR-0022 看板只读、无 POST、全字段转义

## 背景
本地看板要能看到最近一次评估结果，但写操作（触发评估、改规则）
会引入鉴权与并发问题。

## 决定
`harness/web.py` 用标准库 `HTTPServer`，只暴露 `GET /` 与 `GET /healthz`，
没有任何 POST 路由。所有动态字段 `html.escape`。

## 后果
- 看板可以安全暴露在内网/反代后
- `/healthz` 内部跑 doctor，可直接当健康检查
