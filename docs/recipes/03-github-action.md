# 配方 03 · 接进 GitHub Actions 当 PR 门禁

`.github/workflows/ci.yml` 里已经有：

```yaml
- name: skillprobe gate
  run: python -m skillprobe gate --preset ci --no-write
```

PR 里技能改了 `SKILL.md`，这条 gate 会：

1. 用 40 条用例跑确定性路由
2. 与 `baselines/v1.json` 对比
3. reject 则退出码 1 → CI 变红

## 想让门禁更硬

- `--preset strict` 要求必须带基线（`require_baseline: true`）
- 把 `baselines/v1.json` 提交进仓库，PR 里改技能就必须同步改基线

## 想看报告

`data/out/report.json` 里 `cases[].findings[]` 有每条失败的原因，
可以贴到 PR 评论里。
