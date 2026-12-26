# 预设：ci

> CI 档：通过率 90% + 不判新失败（新加用例失败也拦）

| 字段 | 值 |
|---|---|
| name | `ci` |
| label | `ci` |
| skills | `skills` |
| cases | `corpora/cases.jsonl` |
| rules | `corpora/rules-response.json` |
| journal | `data/journal.jsonl` |
| out | `data/out` |

## policy

```json
{
  "min_pass_rate": 0.9,
  "allow_new_failures": false,
  "require_baseline": false,
  "tolerance": 0.0
}
```

## 怎么用

```bash
python -m skillprobe gate --preset ci --no-write
```
