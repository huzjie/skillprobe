# 把门禁接进 CI

## 最小配置

```yaml
# .github/workflows/ci.yml
- name: skillprobe gate
  run: python -m skillprobe gate --preset strict --baseline baselines/v1.json --strict
```

## 三步走

1. **准备基线**：`python -m skillprobe baseline --preset release --out baselines/v1.json`
2. **CI 里跑门禁**：`gate --preset strict --baseline baselines/v1.json --strict`
3. **留报告**：`run --out data/out`，用 `actions/upload-artifact` 上传

## 退出码

- `0` 放行
- `1` 拒绝（有 FAIL/ERROR）
- `2` 配置错误

CI 可以直接用退出码判断，不需要解析输出。

## PR 里的用法

```yaml
- name: gate
  run: python -m skillprobe gate --preset strict --strict
```
