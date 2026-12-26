"""连续两次 verify_journal 结果一致。"""
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from skillprobe.runtime.journal import Journal, verify_journal

with tempfile.TemporaryDirectory() as tmp:
    j = Journal(os.path.join(tmp, "journal.jsonl"))
    j.append(kind="run", subject="demo", digest="abc", verdict="PASS")
    a = verify_journal(j.entries())
    b = verify_journal(j.entries())
    assert a["ok"] is True and b["ok"] is True
    assert a == b
print("21 OK")
