# 新增一份配置预设

## 步骤

1. 在 `configs/presets/` 新建 `mygate.json`：

```json
{
  "name": "mygate",
  "description": "我的门禁档",
  "skills": "skills",
  "cases": "corpora/cases.jsonl",
  "rules": "corpora/rules-response.json",
  "policy": {"min_pass_rate": 0.95, "allow_new_failures": true},
  "journal": "data/journal.jsonl",
  "out": "data/out",
  "label": "mygate"
}
```

2. 校验：

```bash
python tools/check_presets.py
```

3. 跑一次：

```bash
python -m skillprobe gate --preset mygate --no-write
```

## 注意

- `name` 必须与文件名一致
- `policy` 里未知字段会被拒绝（防拼错）
