# 指南 01 · 五分钟跑通

```bash
cd skillprobe
python -m skillprobe doctor          # 自检 41 项
python -m skillprobe validate --skills skills --cases corpora/cases.jsonl
python -m skillprobe run --preset smoke
python -m skillprobe baseline --label v1
python -m skillprobe gate --preset strict --baseline baselines/v1.json
```

每一步在干什么：

| 命令 | 做的事 | 失败时退出码 |
|---|---|---|
| `doctor` | 跑 5 组自检（contract/metrics/fixture/gate/report） | 1 |
| `validate` | 结构校验：技能/用例/规则能不能用 | 1 |
| `run` | 跑评测打分，出报告 | 0（评测挂也是 0，门禁才是 1） |
| `baseline` | 把这次结果存成基线 | 0 |
| `gate` | 评测 + 基线对比 + 门禁裁决 | 1（reject） |

产物在 `data/out/`：`report.txt`、`report.md`、`report.json`。
账本在 `data/journal.jsonl`（哈希链）。
