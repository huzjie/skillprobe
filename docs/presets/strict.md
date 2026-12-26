# 预设：strict

> 严格档：全量用例 + 响应/查询双向规则 + 必须带基线

| 字段 | 值 |
|---|---|
| name | `strict` |
| label | `strict` |
| skills | `skills` |
| cases | `corpora/cases.jsonl` |
| rules | `corpora/rules-response.json` |
| journal | `data/journal.jsonl` |
| out | `data/out` |

## policy

```json
{
  "min_pass_rate": 0.95,
  "allow_new_failures": false,
  "require_baseline": true,
  "tolerance": 0.0
}
```

## 怎么用

```bash
python -m skillprobe gate --preset strict --no-write
```
