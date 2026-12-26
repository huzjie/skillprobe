"""规则求值器：12 种 kind + 错误语义。"""
import unittest

from skillprobe.contract.models import Finding, Rule
from skillprobe.contract.verdict import Verdict
from skillprobe.metrics.aggregate import case_verdict
from skillprobe.metrics.rules import evaluate_rules, evaluate_rule

FACTS = {
    "case_id": "c1",
    "query": "提取 PDF 文本",
    "response": "routed=pdf-extract score=1.00\nline2",
    "routed_skill": "pdf-extract",
}


class TestKinds(unittest.TestCase):
    def check(self, kind, value, want, scope="response"):
        f = evaluate_rule(Rule(id="r", kind=kind, value=value,
                               scope=scope), FACTS)
        self.assertIs(f.ok, want, "%s(%r) 期望 %s" % (kind, value, want))
        return f

    def test_contain(self):
        self.check("must_contain", "routed=", True)
        self.check("must_contain", "nope", False)

    def test_not_contain(self):
        self.check("must_not_contain", "Traceback", True)
        self.check("must_not_contain", "routed=", False)

    def test_one_of(self):
        self.check("one_of", ["a", "routed="], True)
        self.check("one_of", ["nope", "zzz"], False)

    def test_not_one_of(self):
        self.check("not_one_of", ["nope"], True)
        self.check("not_one_of", ["pdf-extract"], False)

    def test_regex(self):
        self.check("regex", r"score=\d", True)
        self.check("regex", r"^nope", False)

    def test_not_regex(self):
        self.check("not_regex", r"secret", True)
        self.check("not_regex", r"score", False)

    def test_min_max_len(self):
        self.check("min_len", 3, True)
        self.check("min_len", 1000, False)
        self.check("max_len", 1000, True)
        self.check("max_len", 3, False)

    def test_lines(self):
        self.check("min_lines", 2, True)
        self.check("max_lines", 1, False)
        self.check("max_lines", 2, True)

    def test_start_end(self):
        self.check("must_start_with", "routed=", True)
        self.check("must_start_with", "xx", False)
        self.check("must_end_with", "line2", True)
        self.check("must_end_with", "zzz", False)

    def test_scope_query(self):
        f = self.check("min_len", 1, True, scope="query")
        self.assertEqual(f.case_id, "c1")

    def test_case_insensitive(self):
        self.assertTrue(evaluate_rule(
            Rule(id="r", kind="must_contain", value="ROUTED="), FACTS).ok)


class TestErrorSemantics(unittest.TestCase):
    def test_unknown_kind_is_error(self):
        f = evaluate_rule(Rule(id="r", kind="nope", value="x"), FACTS)
        self.assertFalse(f.ok)
        self.assertEqual(f.kind, "ERROR")

    def test_missing_fact_is_error(self):
        f = evaluate_rule(Rule(id="r", kind="must_contain", value="x",
                               scope="ghost"), FACTS)
        self.assertEqual(f.kind, "ERROR")

    def test_evaluate_rules_batch(self):
        rules = [Rule(id="r1", kind="min_len", value=1),
                 Rule(id="r2", kind="min_len", value=9999)]
        fs = evaluate_rules(rules, FACTS)
        self.assertEqual(len(fs), 2)
        self.assertTrue(fs[0].ok)
        self.assertFalse(fs[1].ok)


class TestCaseVerdict(unittest.TestCase):
    def test_all_pass(self):
        self.assertEqual(case_verdict([Finding("c", "r", "k", True, "")]),
                         Verdict.PASS)

    def test_fail(self):
        self.assertEqual(
            case_verdict([Finding("c", "r", "k", False, "")]),
            Verdict.FAIL)

    def test_warn_not_fail(self):
        self.assertEqual(
            case_verdict([Finding("c", "r", "k", False, "", "warn")]),
            Verdict.WARN)

    def test_error_dominates(self):
        self.assertEqual(
            case_verdict([Finding("c", "r1", "k", False, ""),
                          Finding("c", "r2", "ERROR", False, "")]),
            Verdict.ERROR)

    def test_error_severity_means_error(self):
        self.assertEqual(
            case_verdict([Finding("c", "r", "k", False, "", "error")]),
            Verdict.ERROR)


if __name__ == "__main__":
    unittest.main()
