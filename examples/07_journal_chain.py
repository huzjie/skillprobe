#!/usr/bin/env python3
"""07 哈希链账本：追加三条 → 校验通过 → 改一条 → 校验失败。"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skillprobe.runtime.journal import Journal, verify_journal  # noqa: E402

with tempfile.TemporaryDirectory() as d:
    j = Journal(os.path.join(d, "journal.jsonl"))
    j.append("run", "cases", "digest-a", "PASS", {"pass_rate": 1.0})
    j.append("run", "cases", "digest-b", "FAIL", {"pass_rate": 0.5})
    j.append("run", "cases", "digest-c", "PASS", {"pass_rate": 1.0})

    rep = j.verify()
    print("校验：", rep)
    assert rep["ok"] and rep["count"] == 3

    # 篡改第 2 条：改 verdict
    entries = j.entries()
    entries[1].verdict = "PASS"
    tampered = verify_journal(entries)
    print("篡改后：", tampered)
    assert not tampered["ok"] and tampered["first_bad"] == 1

    # 删掉第 2 条：链断在 prev_hash
    deleted = verify_journal([entries[0], entries[2]])
    print("删行后：", deleted)
    assert not deleted["ok"]

print("07 OK：哈希链能抓改字段与删行")
