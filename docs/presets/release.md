# 预设：release

> 发布档：基线对比 + 通过率 100% 才放行（技能要发版本）

| 字段 | 值 |
|---|---|
| name | `release` |
| label | `release` |
| skills | `skills` |
| cases | `corpora/cases.jsonl` |
| rules | `corpora/rules-response.json` |
| journal | `data/journal.jsonl` |
| out | `data/out` |

## policy

```json
{
  "min_pass_rate": 1.0,
  "allow_new_failures": false,
  "require_baseline": false,
  "tolerance": 0.0
}
```

## 怎么用

```bash
python -m skillprobe gate --preset release --no-write
```
