"""fixture 路由：确定性、覆盖度、锚点、拒答。"""
import unittest

from skillprobe.contract.models import Skill
from skillprobe.fixture.route import (
    MIN_SCORE, build_index, coverage, route_fixture,
)

SKILLS = [
    Skill(name="pdf-extract", description="提取 PDF 文本和表格",
          triggers=("提取 pdf 文本",), keywords=("pdf", "表格", "解析"),
          category="docs", tags=("pdf",)),
    Skill(name="sql-optimize", description="优化 SQL 慢查询",
          triggers=("优化 sql 慢查询",), keywords=("sql", "慢查询", "索引"),
          category="data", tags=("sql",)),
    Skill(name="security-audit", description="代码库安全审计",
          triggers=("安全审计",), keywords=("安全", "审计", "注入"),
          category="security", tags=("security",)),
]


class TestRouteDeterminism(unittest.TestCase):
    def test_same_input_same_output(self):
        a = route_fixture("帮我提取 pdf 文本和表格", SKILLS)
        b = route_fixture("帮我提取 pdf 文本和表格", SKILLS)
        self.assertEqual(a.skill, b.skill)
        self.assertEqual(a.score, b.score)
        self.assertEqual(a.reason, b.reason)

    def test_index_reuse(self):
        idx = build_index(SKILLS)
        a = route_fixture("提取 pdf 文本", SKILLS, index=idx)
        b = route_fixture("提取 pdf 文本", SKILLS)
        self.assertEqual(a.skill, b.skill)


class TestRouteBehavior(unittest.TestCase):
    def test_hits_right_skill(self):
        self.assertEqual(route_fixture("提取 pdf 文本和表格", SKILLS).skill,
                         "pdf-extract")
        self.assertEqual(route_fixture("优化 sql 慢查询", SKILLS).skill,
                         "sql-optimize")
        self.assertEqual(route_fixture("对这个代码库做安全审计", SKILLS).skill,
                         "security-audit")

    def test_empty_query(self):
        self.assertEqual(route_fixture("", SKILLS).skill, "")

    def test_no_skills(self):
        self.assertEqual(route_fixture("提取 pdf", []).skill, "")

    def test_no_signal_returns_empty(self):
        r = route_fixture("今天天气怎么样", SKILLS)
        self.assertEqual(r.skill, "")

    def test_negative_channel_blocks(self):
        skills = [Skill(name="gen-pdf", description="生成 PDF 文档",
                        triggers=("生成 pdf",), keywords=("pdf", "生成"),
                        when_not_use=("提取 PDF 文本",))]
        r = route_fixture("提取 pdf 文本", skills)
        # 负向扣分后仍可能没分，但绝不能因为负面词反而得分更高
        self.assertLess(r.score, 1.0)

    def test_score_below_min_excluded(self):
        r = route_fixture("嗯", SKILLS)
        self.assertEqual(r.skill, "")
        self.assertGreaterEqual(MIN_SCORE, 0.0)

    def test_coverage_uses_query_as_denominator(self):
        self.assertAlmostEqual(coverage(["a", "b", "c"], ["a", "b"]),
                               2 / 3)

    def test_candidates_sorted_desc(self):
        r = route_fixture("提取 pdf 文本", SKILLS)
        vals = [float(x.split("=")[1]) for x in r.candidates]
        self.assertEqual(vals, sorted(vals, reverse=True))


if __name__ == "__main__":
    unittest.main()
