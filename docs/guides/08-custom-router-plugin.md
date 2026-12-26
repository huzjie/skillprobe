# 写一个自定义路由插件

默认路由是确定性的词元打分。想换成本地小模型、或按你自己的规则打分，
写一个插件即可。

## 插件契约

```python
# my_router.py
def route(query: str, skills) -> dict:
    for s in skills:
        if "sql" in query and s.name == "sql-optimize":
            return {"skill": s.name, "score": 0.9, "reason": ["规则命中"]}
    return {"skill": "", "score": 0.0, "reason": ["无规则命中"]}
```

## 怎么用

```python
from skillprobe.fixture.route import load_plugin, route_plugin

fn = load_plugin("my_router.py")
r = route_plugin(fn, "这条 SQL 为什么慢", skills)
print(r.skill, r.score)
```

## 返回值形状

- `dict`：`{"skill", "score", "reason", "candidates"}`
- `RouteResult`
- `str`（直接当 skill 名）

## 注意

- 插件在 `run`/`gate` 里会被 `RunOptions(router=fn)` 接收
- 插件抛异常 → 该用例记为 ERROR（阻断）
