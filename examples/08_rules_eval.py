#!/usr/bin/env python3
"""08 规则求值：12 种 kind 的行为快照。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skillprobe.contract.models import Rule  # noqa: E402
from skillprobe.fixture.facts import FixtureFacts  # noqa: E402
from skillprobe.metrics.rules import evaluate_rule  # noqa: E402

facts = FixtureFacts("c1", {
    "case_id": "c1",
    "response": "routed=pdf-extract score=1.00 reasons=trigger:pdf",
    "response_len": 52, "response_lines": 1, "query": "提取 PDF 文本",
    "routed_skill": "pdf-extract", "error": "", "empty": False,
})

table = [
    (Rule("r1", "must_contain", "routed="), True),
    (Rule("r2", "must_not_contain", ["Traceback", "Exception"]), True),
    (Rule("r3", "regex", r"score=\d"), True),
    (Rule("r4", "not_regex", r"secret|password"), True),
    (Rule("r5", "min_len", 10), True),
    (Rule("r6", "max_len", 1000), True),
    (Rule("r7", "min_lines", 1), True),
    (Rule("r8", "max_lines", 5), True),
    (Rule("r9", "must_start_with", "routed="), True),
    (Rule("r10", "must_end_with", "trigger:pdf"), True),
    (Rule("r11", "one_of", ["routed=", "x"]), True),
    (Rule("r12", "not_one_of", ["error"]), True),
]
for rule, want in table:
    f = evaluate_rule(rule, facts)
    print("  %-14s %-20s ok=%s  %s" % (rule.id, rule.kind, f.ok, f.detail))
    assert f.ok is want, "%s 期望 %s" % (rule.id, want)

# 未知 kind → ERROR
bad = evaluate_rule(Rule("rb", "no_such_kind", "x"), facts)
assert bad.kind == "ERROR" and not bad.ok
print("08 OK：12 种规则 kind 行为符合预期")
