# 导出报告并归档

## 三种格式

```bash
python -m skillprobe run --preset release --out data/out
# data/out/report.txt
# data/out/report.md
# data/out/report.json
```

## 归档到 git

```bash
git add data/out/report.md data/out/report.json
git commit -m "chore: 归档 2026-12-26 评估报告"
```

## 归档到 CI

```yaml
- uses: actions/upload-artifact@v4
  with:
    name: skillprobe-report
    path: data/out
```

## 用 json 做二次分析

```python
import json
d = json.load(open("data/out/report.json", encoding="utf-8"))
for c in d["cases"]:
    if c["verdict"] != "PASS":
        print(c["case_id"], c["verdict"], c.get("notes"))
```

## 保留策略

- 报告可以归档；账本（`journal.jsonl`）**只能追加**，不要覆盖
- 基线（`baselines/*.json`）每次发版生成一份新文件，不要改旧的
