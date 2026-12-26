# 常见问题与排查顺序

## 用例挂了怎么办

1. **先看是不是路由问题**：`run` 的报告里看 `ROUTE-EXPECTED` 那一行
2. **看分数**：`RouteResult.reason` 里会列出每个通道的贡献
3. **看候选列表**：`RouteResult.candidates` 前 5 名谁分高
4. **判断**：
   - 期望技能分高但没被选 → 同名并列，看排序（按名字）
   - 期望技能根本没进候选 → 它的 keywords/description 缺信号
   - 别的技能分高 → 检查它的 keywords 是否含了单字

## 诊断脚本

```python
from skillprobe.fixture.route import build_index, _score_one, _tok_set

skills = load_skills_dir("skills")
idx = build_index(skills)
qt = _tok_set("写一份 OpenAPI 3.1 片段")
for s in skills:
    sc, rs = _score_one(query, qt, s, idx[s.name])
    if sc > 0:
        print(sc, s.name, rs)
```

## 常见错误码

| 错误码 | 含义 | 怎么办 |
|---|---|---|
| SP-BAD-INPUT | 入参不合法 | 检查命令行参数 |
| SP-CONFIG-ERROR | 预设/配置错了 | `validate` 一下 |
| SP-UNKNOWN-ID | 引用了不存在的技能 | `list` 看有哪些 |
| SP-EVAL-ERROR | 断言/规则执行出错 | 看报告的 Finding.kind=ERROR |
| SP-WRITE-ERROR | 写报告/账本失败 | 检查目录权限 |
