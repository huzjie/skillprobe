"""基线存取：BaselineStore 的 put/get/list/latest 闭环。"""
import os
import tempfile
import unittest

from skillprobe.harness.baseline import (
    BaselineStore, baseline_from_summary, write_baseline,
)
from skillprobe.spec.loader import load_cases_file, load_skills_dir
from skillprobe.harness.runner import run_suite

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestBaselineStore(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skills = load_skills_dir(os.path.join(ROOT, "skills"))
        cls.cases = load_cases_file(os.path.join(ROOT, "corpora",
                                                "cases.jsonl"))
        cls.result = run_suite(cls.skills, cls.cases, ())

    def _baseline(self, label="v1"):
        return baseline_from_summary(self.result.summary, self.result.summary.cases,
                                     label=label, skills=self.skills)

    def test_put_get(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = BaselineStore(tmp)
            b = self._baseline("v1")
            store.put(b)
            got = store.get("v1")
            self.assertIsNotNone(got)
            self.assertEqual(got.label, "v1")
            self.assertAlmostEqual(got.pass_rate, self.result.summary.pass_rate)

    def test_get_missing_returns_none(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = BaselineStore(tmp)
            self.assertIsNone(store.get("nope"))

    def test_list_and_latest(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = BaselineStore(tmp)
            store.put(self._baseline("a"))
            store.put(self._baseline("b"))
            self.assertEqual(store.list(), ["a", "b"])
            self.assertEqual(store.latest().label, "b")

    def test_write_baseline_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, "x.json")
            write_baseline(p, self._baseline("x"))
            self.assertTrue(os.path.isfile(p))

    def test_store_on_missing_dir_lists_empty(self):
        store = BaselineStore(os.path.join(ROOT, "no-such-dir-xyz"))
        self.assertEqual(store.list(), [])
