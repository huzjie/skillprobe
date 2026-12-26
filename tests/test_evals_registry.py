"""自检注册表：发现机制 + 空组保护 + 异常兜底。"""
import unittest

from skillprobe.evals.registry import (
    CheckResult, load_all_groups, run_doctor, run_group,
)


class TestRegistry(unittest.TestCase):
    def test_discovers_groups(self):
        names = [g.name for g in load_all_groups()]
        for want in ("contract", "metrics", "fixture", "gate", "report"):
            self.assertIn(want, names)

    def test_doctor_all_pass(self):
        rep = run_doctor()
        self.assertTrue(rep["ok"], rep)
        self.assertGreaterEqual(rep["groups"], 5)
        self.assertEqual(rep["passed"], rep["total"])

    def test_doctor_selected_group(self):
        rep = run_doctor(["contract"])
        self.assertTrue(rep["ok"])
        self.assertEqual(rep["groups"], 1)

    def test_doctor_unknown_group_empty(self):
        self.assertFalse(run_doctor(["no-such-group"])["ok"])

    def test_group_exception_becomes_failure(self):
        def boom():
            raise RuntimeError("x")

        out = run_group(type("G", (), {"name": "boom", "fn": boom})())
        self.assertFalse(out[0].ok)
        self.assertIn("组内异常", out[0].detail)

    def test_checkresult_shape(self):
        r = CheckResult("n", True, "d")
        self.assertEqual(r.to_dict(), {"name": "n", "ok": True, "detail": "d"})


if __name__ == "__main__":
    unittest.main()
