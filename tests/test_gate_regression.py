"""门禁 + 回归 + 账本。"""
import os
import tempfile
import unittest

from skillprobe.contract.models import Baseline, CaseResult
from skillprobe.metrics.aggregate import aggregate
from skillprobe.metrics.regression import diff_baseline
from skillprobe.report.gate import GatePolicy, decide_gate
from skillprobe.runtime.journal import Journal, verify_journal


def _cases(*verdicts):
    return [CaseResult(case_id="c%d" % i, verdict=v)
            for i, v in enumerate(verdicts, 1)]


class TestGatePolicy(unittest.TestCase):
    def test_min_pass_rate(self):
        s = aggregate(_cases("PASS", "FAIL"))
        g = decide_gate(s, None, GatePolicy(min_pass_rate=0.9))
        self.assertFalse(g.accepted)
        self.assertTrue(any("通过率" in r for r in g.reasons))

    def test_pass_at_threshold(self):
        s = aggregate(_cases("PASS", "PASS"))
        g = decide_gate(s, None, GatePolicy(min_pass_rate=1.0))
        self.assertTrue(g.accepted)

    def test_require_baseline(self):
        s = aggregate(_cases("PASS"))
        g = decide_gate(s, None, GatePolicy(require_baseline=True))
        self.assertFalse(g.accepted)
        self.assertTrue(any("基线" in r for r in g.reasons))

    def test_error_verdict_blocks(self):
        s = aggregate(_cases("ERROR"))
        g = decide_gate(s, None, GatePolicy(min_pass_rate=0.0))
        self.assertFalse(g.accepted)


class TestRegression(unittest.TestCase):
    def setUp(self):
        self.base = Baseline(label="b", digest="d", pass_rate=1.0,
                             case_verdicts={"c1": "PASS", "c2": "PASS"})

    def test_new_failure(self):
        cur = [CaseResult("c1", "FAIL"), CaseResult("c2", "PASS")]
        d = diff_baseline(cur, self.base, pass_rate=0.5)
        self.assertEqual(d.new_failures, ["c1"])
        self.assertEqual(d.verdict, "FAIL")

    def test_fixed(self):
        self.base.case_verdicts["c1"] = "FAIL"
        cur = [CaseResult("c1", "PASS"), CaseResult("c2", "PASS")]
        d = diff_baseline(cur, self.base, pass_rate=1.0)
        self.assertEqual(d.fixed, ["c1"])
        self.assertEqual(d.verdict, "PASS")

    def test_missing_case_blocks(self):
        d = diff_baseline([CaseResult("c1", "PASS")], self.base, pass_rate=1.0)
        self.assertEqual(d.missing, ["c2"])
        self.assertEqual(d.verdict, "FAIL")

    def test_added_case_failing_counts(self):
        cur = [CaseResult("c1", "PASS"), CaseResult("c2", "PASS"),
               CaseResult("c3", "FAIL")]
        d = diff_baseline(cur, self.base, pass_rate=2 / 3)
        self.assertIn("c3", d.new_failures)

    def test_added_case_passing_ok(self):
        cur = [CaseResult("c1", "PASS"), CaseResult("c2", "PASS"),
               CaseResult("c3", "PASS")]
        d = diff_baseline(cur, self.base, pass_rate=1.0)
        self.assertIn("c3", d.added)
        self.assertEqual(d.new_failures, [])

    def test_tolerance_allows_small_drop(self):
        cur = [CaseResult("c1", "PASS"), CaseResult("c2", "WARN")]
        d = diff_baseline(cur, self.base, pass_rate=0.5, tolerance=0.5)
        self.assertEqual(d.verdict, "PASS")


class TestJournal(unittest.TestCase):
    def test_chain_valid(self):
        with tempfile.TemporaryDirectory() as d:
            j = Journal(os.path.join(d, "j.jsonl"))
            for i in range(5):
                j.append("run", "s%d" % i, "dg%d" % i, "PASS")
            rep = j.verify()
            self.assertTrue(rep["ok"])
            self.assertEqual(rep["count"], 5)

    def test_tamper_detected(self):
        with tempfile.TemporaryDirectory() as d:
            j = Journal(os.path.join(d, "j.jsonl"))
            j.append("run", "s", "dg", "PASS")
            e = j.entries()
            e[0].verdict = "FAIL"
            rep = verify_journal(e)
            self.assertFalse(rep["ok"])
            self.assertEqual(rep["first_bad"], 0)

    def test_delete_detected(self):
        with tempfile.TemporaryDirectory() as d:
            j = Journal(os.path.join(d, "j.jsonl"))
            j.append("run", "a", "d1", "PASS")
            j.append("run", "b", "d2", "PASS")
            j.append("run", "c", "d3", "PASS")
            rows = j.entries()
            rep = verify_journal([rows[0], rows[2]])
            self.assertFalse(rep["ok"])

    def test_reorder_detected(self):
        with tempfile.TemporaryDirectory() as d:
            j = Journal(os.path.join(d, "j.jsonl"))
            j.append("run", "a", "d1", "PASS")
            j.append("run", "b", "d2", "PASS")
            rows = j.entries()
            rep = verify_journal([rows[1], rows[0]])
            self.assertFalse(rep["ok"])

    def test_genesis_first(self):
        with tempfile.TemporaryDirectory() as d:
            j = Journal(os.path.join(d, "j.jsonl"))
            e = j.append("run", "a", "d", "PASS")
            self.assertEqual(e.prev_hash, "0" * 64)


if __name__ == "__main__":
    unittest.main()
