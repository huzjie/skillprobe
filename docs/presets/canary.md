# 预设：canary

> 金丝雀档：宽松门槛 + 允许新失败，仅记录不拦（观察期用）

| 字段 | 值 |
|---|---|
| name | `canary` |
| label | `canary` |
| skills | `skills` |
| cases | `corpora/cases.jsonl` |
| rules | `` |
| journal | `data/journal.jsonl` |
| out | `data/out` |

## policy

```json
{
  "min_pass_rate": 0.5,
  "allow_new_failures": true,
  "require_baseline": false,
  "tolerance": 0.3
}
```

## 怎么用

```bash
python -m skillprobe gate --preset canary --no-write
```
