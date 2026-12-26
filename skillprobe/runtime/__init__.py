"""L7 runtime 层 —— 账本、门禁编排、导出。

账本（journal）是哈希链：entry_hash = sha256(seq|ts|kind|subject|digest|
verdict|prev_hash)，首条 prev_hash 是 64 个 0。改一条字段、删一行、
换顺序都会断链 —— 这就是「日志能当证据」的原因。
"""

from .journal import (
    Journal, JournalEntry, GENESIS, new_entry, verify_journal,
)
from .gateway import run_gate, GateOutcome
from .exporters import export_report, write_baseline_export

__all__ = [
    "Journal", "JournalEntry", "GENESIS", "new_entry", "verify_journal",
    "run_gate", "GateOutcome", "export_report", "write_baseline_export",
]
