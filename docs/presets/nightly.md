# 预设：nightly

> 夜间档：全量 + 负向用例 + 允许轻微通过率波动（tolerance 5%）

| 字段 | 值 |
|---|---|
| name | `nightly` |
| label | `nightly` |
| skills | `skills` |
| cases | `corpora/cases.jsonl` |
| rules | `corpora/rules-response.json` |
| journal | `data/journal.jsonl` |
| out | `data/out` |

## policy

```json
{
  "min_pass_rate": 0.85,
  "allow_new_failures": true,
  "require_baseline": false,
  "tolerance": 0.05
}
```

## 怎么用

```bash
python -m skillprobe gate --preset nightly --no-write
```
