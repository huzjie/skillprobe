# 配方 05 · 技能发新版前的检查清单

- [ ] 改了 `SKILL.md` 的 frontmatter（version 升了吗）
- [ ] `python -m skillprobe validate` 无 error
- [ ] `python -m skillprobe run --preset smoke` 通过率 100%
- [ ] `python -m skillprobe gate --preset release --baseline baselines/v1.json`
      放行
- [ ] 跑负向用例 `corpora/cases-negative.jsonl` 全过（不能误选）
- [ ] 跑 `python -m unittest discover -s tests`（118 条）
- [ ] 跑 `python -m skillprobe doctor`（41 项）
- [ ] 跑 `python tools/verify_all.py`

发版后：

```bash
python -m skillprobe baseline --label v1.2.0
python -m skillprobe journal --verify     # 账本没断链
```
