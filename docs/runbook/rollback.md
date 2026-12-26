# 回滚到上一版基线

```bash
git checkout HEAD~1 -- baselines/v1.json
python -m skillprobe gate --preset release --baseline baselines/v1.json --strict
```

## 注意
账本（`data/journal.jsonl`）**只能追加**，回滚基线不要删账本。
