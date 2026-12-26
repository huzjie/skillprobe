# 指南 05 · 路由打分公式

```
score = trigger(1.00, 多命中上限 1.0)
      + keyword(0.60 × overlap)
      + desc(0.55 × max(desc_overlap, trigger_overlap))
      + category(0.35)
      + tag(0.12, 多命中 ×1.15, 上限 0.20)
      - negative(0.30, 每个负向词最多扣一次)
      × anchor_multiplier(2 命中 ×1.2 / 3+ 命中 ×1.35)
      × low_desc(desc_overlap < 0.10 时 ×0.85)
```

`overlap` = 查询的信息词元中落在技能词元集里的比例（分母是查询）。
**去重后至少命中 2 个不同词元**，否则比例算 0。

## 三个旋钮

| 想解决的问题 | 调什么 |
|---|---|
| 什么都敢选（噪音） | 提高 `MIN_SCORE`，或加负向用例 |
| 该选的没选（拒答过头） | 给技能补 keyword/trigger，或降 `MIN_SCORE` |
| 长描述占便宜 | 确认 `overlap` 的分母是查询，不是技能 |

## 经验数字

- `MIN_SCORE = 0.10` 时，40 条正向 + 3 条负向全通
- 降到 0.05：负向用例开始挂（「今天天气」被误选）
- 升到 0.15：「EXPLAIN 显示全表扫描，怎么改」被误拒
