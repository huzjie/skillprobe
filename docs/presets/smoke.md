# 预设：smoke

> 冒烟档：5 条代表用例 + 严格门槛，适合 pre-commit

| 字段 | 值 |
|---|---|
| name | `smoke` |
| label | `smoke` |
| skills | `skills` |
| cases | `corpora/cases.jsonl` |
| rules | `corpora/rules-response.json` |
| journal | `data/journal.jsonl` |
| out | `data/out` |

## policy

```json
{
  "min_pass_rate": 0.8,
  "allow_new_failures": false,
  "require_baseline": false,
  "tolerance": 0.0
}
```

## 怎么用

```bash
python -m skillprobe gate --preset smoke --no-write
```
