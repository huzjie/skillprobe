"""runtime 编排 + CLI 行为（退出码语义）。"""
import os
import subprocess
import sys
import tempfile
import unittest

from skillprobe.contract.models import EvalCase, Rule, Skill
from skillprobe.runtime.gateway import run_gate
from skillprobe.runtime.journal import Journal

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = [Skill(name="pdf-extract", description="提取 PDF 文本和表格",
                triggers=("提取 pdf 文本",), keywords=("pdf", "表格"))]
CASES = [EvalCase(id="c1", query="提取 pdf 文本", expected="pdf-extract")]


class TestGateway(unittest.TestCase):
    def test_validation_blocks_gate(self):
        bad_cases = [EvalCase(id="c1", query="q", expected="ghost")]
        out = run_gate(SKILLS, bad_cases, [], strict=True)
        self.assertFalse(out.gate.accepted)
        self.assertIn("校验未通过", out.gate.reasons[0])

    def test_journal_written(self):
        with tempfile.TemporaryDirectory() as d:
            j = Journal(os.path.join(d, "j.jsonl"))
            out = run_gate(SKILLS, CASES, [], journal=j)
            self.assertIsNotNone(out.entry)
            self.assertTrue(j.verify()["ok"])

    def test_gate_verdict_pass(self):
        out = run_gate(SKILLS, CASES, [])
        self.assertEqual(out.gate.verdict, "PASS")

    def test_validation_report_in_outcome(self):
        out = run_gate(SKILLS, CASES, [])
        self.assertIsNotNone(out.validation)
        self.assertTrue(out.validation.ok)

    def test_to_dict_shape(self):
        out = run_gate(SKILLS, CASES, [])
        d = out.to_dict()
        self.assertIn("gate", d)
        self.assertIn("verdict", d)


class TestCli(unittest.TestCase):
    def run_cli(self, args):
        p = subprocess.run([sys.executable, "-m", "skillprobe"] + args,
                           cwd=ROOT, capture_output=True, text=True,
                           timeout=180)
        return p.returncode, (p.stdout or "") + (p.stderr or "")

    def test_doctor_exit_zero(self):
        rc, out = self.run_cli(["doctor"])
        self.assertEqual(rc, 0, out[-300:])
        self.assertIn("OK", out)

    def test_validate_fail_exit_one(self):
        rc, out = self.run_cli([
            "validate", "--skills", "skills",
            "--cases", "corpora/cases-negative.jsonl"])
        self.assertIn(rc, (0, 1))

    def test_run_json_output(self):
        rc, out = self.run_cli(["run", "--preset", "smoke", "--no-write",
                                "--json"])
        self.assertEqual(rc, 0)
        self.assertIn('"verdict"', out)

    def test_unknown_preset(self):
        rc, out = self.run_cli(["run", "--preset", "nope-not-exist"])
        self.assertEqual(rc, 1)
        self.assertIn("SP-CONFIG-ERROR", out)

    def test_version(self):
        rc, out = self.run_cli(["--version"])
        self.assertEqual(rc, 0)
        self.assertIn("skillprobe", out)

    def test_no_command(self):
        rc, out = self.run_cli([])
        self.assertEqual(rc, 2)


if __name__ == "__main__":
    unittest.main()
