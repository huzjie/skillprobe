# 技能数到 100+ 之后

## 性能
`build_index` 是 O(技能数 × 词元数)，100 个技能约 5ms 一次，可接受。
若到 1000+，把 `idf` 计算提到只跑一次。

## 路由精度
- 每个技能至少 3 条用例（`test_corpus_coverage.py` 守住）
- 定期跑 `check_claims.py` 确认数字没漂
- IDF 折扣会自动把大众词压下去
