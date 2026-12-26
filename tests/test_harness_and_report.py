"""harness 层 + 报告渲染。"""
import json
import unittest

from skillprobe.contract.models import CaseResult, EvalCase, Finding, Skill
from skillprobe.harness.baseline import baseline_from_summary
from skillprobe.harness.runner import run_suite
from skillprobe.metrics.aggregate import aggregate
from skillprobe.report.render_json import render_json
from skillprobe.report.render_md import render_markdown
from skillprobe.report.render_text import render_text

SKILLS = [Skill(name="pdf-extract", description="提取 PDF 文本和表格",
                triggers=("提取 pdf 文本",), keywords=("pdf", "表格")),
          Skill(name="sql-optimize", description="优化 SQL 慢查询",
                triggers=("优化 sql 慢查询",), keywords=("sql", "索引"))]


class TestRunner(unittest.TestCase):
    def test_route_expected_pass(self):
        cases = [EvalCase(id="c1", query="提取 pdf 文本", expected="pdf-extract")]
        run = run_suite(SKILLS, cases)
        self.assertEqual(run.summary.verdict, "PASS")
        self.assertEqual(run.summary.passed, 1)

    def test_route_expected_fail(self):
        cases = [EvalCase(id="c1", query="提取 pdf 文本", expected="sql-optimize")]
        run = run_suite(SKILLS, cases)
        self.assertEqual(run.summary.verdict, "FAIL")

    def test_route_forbidden(self):
        cases = [EvalCase(id="c1", query="提取 pdf 文本",
                          forbidden=("pdf-extract",))]
        run = run_suite(SKILLS, cases)
        self.assertEqual(run.summary.verdict, "FAIL")

    def test_rules_applied(self):
        from skillprobe.contract.models import Rule
        cases = [EvalCase(id="c1", query="提取 pdf 文本",
                          expected="pdf-extract")]
        rules = [Rule(id="r", kind="must_contain", value="routed=")]
        run = run_suite(SKILLS, cases, rules)
        self.assertEqual(run.summary.verdict, "PASS")

    def test_corpus_digest_stable(self):
        cases = [EvalCase(id="c1", query="q", expected="pdf-extract")]
        self.assertEqual(run_suite(SKILLS, cases).corpus_digest,
                         run_suite(SKILLS, cases).corpus_digest)

    def test_timing_and_meta(self):
        cases = [EvalCase(id="c1", query="提取 pdf 文本")]
        run = run_suite(SKILLS, cases)
        self.assertGreaterEqual(run.elapsed_ms, 0)
        self.assertEqual(run.meta["corpus"]["cases"], 1)


class TestReport(unittest.TestCase):
    def setUp(self):
        self.summary = aggregate([
            CaseResult("c1", "PASS"),
            CaseResult("c2", "FAIL", [Finding("c2", "R1", "must_contain",
                                              False, "<b>bad</b>")]),
        ])

    def test_text(self):
        txt = render_text(self.summary, self.summary.cases)
        self.assertIn("skillprobe 评测报告", txt)
        self.assertIn("✗ c2", txt)

    def test_markdown_escape(self):
        md = render_markdown(self.summary, self.summary.cases)
        self.assertNotIn("<b>bad</b>", md)
        self.assertIn("&lt;b&gt;bad&lt;/b&gt;", md)

    def test_json_roundtrip(self):
        js = render_json(self.summary, self.summary.cases)
        d = json.loads(js)
        self.assertEqual(d["schema"], "skillprobe.report/1")
        self.assertEqual(d["total"], 2)

    def test_md_header(self):
        md = render_markdown(self.summary, self.summary.cases)
        self.assertTrue(md.startswith("# skillprobe 评测报告"))

    def test_extra_merged_in_json(self):
        js = render_json(self.summary, self.summary.cases,
                         {"corpus_digest": "abc"})
        self.assertEqual(json.loads(js)["corpus_digest"], "abc")

    def test_baseline_serialization(self):
        b = baseline_from_summary(self.summary, self.summary.cases,
                                  label="now", skills=SKILLS)
        d = b.to_dict()
        self.assertEqual(d["label"], "now")
        self.assertEqual(d["case_verdicts"], {"c1": "PASS", "c2": "FAIL"})
        self.assertIn("pdf-extract", d["skill_digests"])


if __name__ == "__main__":
    unittest.main()
