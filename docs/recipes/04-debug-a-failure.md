# 配方 04 · 用例挂了怎么定位

## 第 1 步：看谁说挂的

```bash
python -m skillprobe run --preset smoke --json | python -c "
import json,sys
d=json.load(sys.stdin)
for c in d['cases']:
    if c['verdict']!='PASS':
        print(c['case_id'], [f['rule_id'] for f in c['findings'] if not f['ok']])
"
```

- `ROUTE-EXPECTED` / `ROUTE-FORBIDDEN` → 路由问题
- 其他 rule_id → 断言问题

## 第 2 步：看候选分

```python
from skillprobe.spec.loader import load_skills_dir
from skillprobe.fixture.route import route_fixture
skills = load_skills_dir("skills")
r = route_fixture("你的查询", skills)
print(r.skill, r.score, r.reason, r.candidates)
```

`reason` 会说明每个通道加了多少分，一眼看出是谁抢的。

## 第 3 步：最常见的三种修法

| 症状 | 修法 |
|---|---|
| 期望技能没被选中 | 给它的 `keywords` 补一个能命中查询的词 |
| 被别的技能抢走 | 那个技能的关键词太泛 / `when_not_use` 该加 |
| 判成了 ERROR | 规则的 `scope` 写错了，或 `kind` 拼错了 |
