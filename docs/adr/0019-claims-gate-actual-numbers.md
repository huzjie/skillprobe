# ADR-0019 口径门禁：文档数字必须与实测一致

## 背景
README 写「7 个技能」「43 条用例」，实际已经是 26 个技能、92 条用例 ——
「看着可信、查着不准」比没文档更糟。

## 决定
`tools/check_claims.py` 从 tests/、corpora/、configs/presets/、
examples/、skills/ 真实统计，与 README 里的「N 条用例 / N 条测试 /
N 份预设 / N 个示例 / N 个技能」逐条比对，不一致即 FAIL。

## 后果
- 改数字必须改到一致，否则门禁拦下
- 「全仓 N 个文件」这类声明也会校验（容差 10%）
