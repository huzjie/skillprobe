# 指南 04 · 基线、回归与门禁

## 三步

```bash
# 1) 存基线（当前结果作为下一轮的对比基准）
python -m skillprobe baseline --label v1

# 2) 跑门禁并对比基线
python -m skillprobe gate --preset strict --baseline baselines/v1.json

# 3) 如果放行，把新基线覆盖掉（技能发版时）
cp baselines/v1.json baselines/v2.json
```

## 门禁的五个条件（全满足才 accept）

1. 套件裁决不是 FAIL / ERROR
2. 通过率 ≥ `policy.min_pass_rate`
3. 没有 `new_failures`（基线过、现在挂）
4. 没有 `missing`（基线有用例、现在没了）
5. 若 `require_baseline=true`，必须给了基线

## 回归 diff 四类差异

| 字段 | 含义 | 是否拦 |
|---|---|---|
| `new_failures` | 基线过 → 现在挂 | 拦（除非 allow_new_failures） |
| `fixed` | 基线挂 → 现在过 | 不拦 |
| `missing` | 用例消失 | 拦 |
| `added` | 新加用例（自己挂也算 new_failures） | 视情况 |

## tolerance：允许的通过率跌幅

`policy.tolerance = 0.05` 表示通过率跌 5% 以内不拦（但仍会拦 new_failures）。
