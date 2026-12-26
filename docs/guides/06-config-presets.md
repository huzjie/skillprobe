# 6 份配置预设怎么选

| 预设 | 名字 | 谁在用 |
|---|---|---|
| smoke | 冒烟 | pre-commit、本地快速自检 |
| strict | 严格 | PR 门禁 |
| release | 发布 | 发新版前的最终裁决 |
| nightly | 夜间 | 定时全量回归 |
| ci | CI | 流水线里的默认档 |
| canary | 金丝雀 | 新技能试跑，只观察不拦 |

## 三档核心差异

```json
{ "policy": { "min_pass_rate": 0.8, "allow_new_failures": false } }
```

- `min_pass_rate`：通过率门槛
- `allow_new_failures`：出现新失败是否放行
- `require_baseline`：是否必须带基线

## 怎么选

- 本地改一行 description → `smoke`
- 提 PR → `strict`
- 发版本 → `release`（通过率 100% + 基线）
- 定时回归 → `nightly`

## 加一份自己的预设

在 `configs/presets/` 下放一个 json，然后：

```bash
python tools/check_presets.py
```
