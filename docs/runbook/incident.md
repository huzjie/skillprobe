# 门禁误拦怎么办

## 症状
CI 门禁返回 1，但本地 `run --preset release` 全过。

## 排查
1. 看是不是基线漂移：`gate --baseline` 用的是 CI 上的旧基线
2. 看是不是环境差异：`python -V`、`uname -a`
3. 看是不是新增了技能：`list --what skills`

## 解决
- 漂移 → 重新生成基线并提交
- 环境差异 → 固定 python 版本
- 新增技能 → 补 3 条用例（见 recipes/07）
