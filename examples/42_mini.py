"""mini example 12：最小可跑片段（验证 verdict 取值与合并）。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from skillprobe.contract.verdict import Verdict, combine, is_blocking

assert combine([Verdict.PASS, Verdict.WARN]) == Verdict.WARN
assert combine([Verdict.PASS, Verdict.FAIL]) == Verdict.FAIL
assert combine([Verdict.FAIL, Verdict.ERROR]) == Verdict.ERROR
assert is_blocking(Verdict.FAIL) and not is_blocking(Verdict.WARN)
print("example 42 OK")
