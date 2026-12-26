"""错误码契约：五个工厂函数产出稳定 code，可被调用方分支。"""
import unittest

from skillprobe.contract.errors import (
    ERROR_CODES, ProbeError,
    bad_input, config_error, eval_error, unknown_id, write_error,
)


class TestErrorCodes(unittest.TestCase):
    def test_five_codes_registered(self):
        self.assertEqual(
            set(ERROR_CODES),
            {"SP-BAD-INPUT", "SP-CONFIG-ERROR", "SP-UNKNOWN-ID",
             "SP-EVAL-ERROR", "SP-WRITE-ERROR"})

    def test_factories_set_code(self):
        cases = [
            (bad_input("x"), "SP-BAD-INPUT"),
            (config_error("x"), "SP-CONFIG-ERROR"),
            (unknown_id("skill", "x"), "SP-UNKNOWN-ID"),
            (eval_error("x"), "SP-EVAL-ERROR"),
            (write_error("x"), "SP-WRITE-ERROR"),
        ]
        for exc, code in cases:
            self.assertEqual(exc.code, code)
            self.assertIsInstance(exc, ProbeError)

    def test_message_is_str(self):
        e = bad_input("参数缺失")
        self.assertIn("参数缺失", str(e))

    def test_probe_error_is_exception(self):
        with self.assertRaises(ProbeError):
            raise bad_input("boom")
