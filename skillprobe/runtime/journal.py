"""哈希链账本（JSONL）。

entry_hash = sha256("seq|ts|kind|subject|digest|verdict|prev_hash")
GENESIS   = "0" * 64

verify_journal 逐条重算 entry_hash 并比对 prev_hash 连续 —— 只比对
entry_hash 不够：删一行或换顺序，剩下的哈希还能各自对得上。
"""

from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, Iterable, List, Optional, Sequence

GENESIS = "0" * 64


@dataclass
class JournalEntry:
    seq: int
    ts: str
    kind: str
    subject: str
    digest: str
    verdict: str
    prev_hash: str
    entry_hash: str = ""
    meta: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "seq": self.seq, "ts": self.ts, "kind": self.kind,
            "subject": self.subject, "digest": self.digest,
            "verdict": self.verdict, "prev_hash": self.prev_hash,
            "entry_hash": self.entry_hash, "meta": self.meta,
        }


def _entry_hash(seq: int, ts: str, kind: str, subject: str, digest: str,
                verdict: str, prev_hash: str) -> str:
    payload = "|".join([str(seq), ts, kind, subject, digest, verdict,
                        prev_hash])
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def new_entry(seq: int, kind: str, subject: str, digest: str,
              verdict: str, prev_hash: str = GENESIS,
              ts: Optional[str] = None,
              meta: Optional[Dict[str, Any]] = None) -> JournalEntry:
    ts = ts or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    e = JournalEntry(seq=seq, ts=ts, kind=kind, subject=subject,
                     digest=digest, verdict=verdict, prev_hash=prev_hash,
                     meta=dict(meta or {}))
    e.entry_hash = _entry_hash(seq, ts, kind, subject, digest, verdict,
                               prev_hash)
    return e


class Journal:
    """append-only JSONL 账本。"""

    def __init__(self, path: str) -> None:
        self.path = path

    def entries(self) -> List[JournalEntry]:
        if not os.path.isfile(self.path):
            return []
        out: List[JournalEntry] = []
        with open(self.path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                d = json.loads(line)
                out.append(JournalEntry(
                    seq=int(d.get("seq", len(out) + 1)),
                    ts=str(d.get("ts", "")),
                    kind=str(d.get("kind", "")),
                    subject=str(d.get("subject", "")),
                    digest=str(d.get("digest", "")),
                    verdict=str(d.get("verdict", "")),
                    prev_hash=str(d.get("prev_hash", "")),
                    entry_hash=str(d.get("entry_hash", "")),
                    meta=dict(d.get("meta") or {}),
                ))
        return out

    def tail_hash(self) -> str:
        rows = self.entries()
        return rows[-1].entry_hash if rows else GENESIS

    def next_seq(self) -> int:
        return len(self.entries()) + 1

    def append(self, kind: str, subject: str, digest: str, verdict: str,
               meta: Optional[Dict[str, Any]] = None) -> JournalEntry:
        e = new_entry(seq=self.next_seq(), kind=kind, subject=subject,
                      digest=digest, verdict=verdict,
                      prev_hash=self.tail_hash(), meta=meta)
        d = os.path.dirname(os.path.abspath(self.path))
        if d:
            os.makedirs(d, exist_ok=True)
        with open(self.path, "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(e.to_dict(), ensure_ascii=False,
                               sort_keys=True) + "\n")
        return e

    def verify(self) -> Dict[str, Any]:
        return verify_journal(self.entries())


def verify_journal(entries: Sequence[JournalEntry]) -> Dict[str, Any]:
    """逐条重算 + 比对 prev_hash 连续。返回 {ok, first_bad, reason}。"""
    prev = GENESIS
    for i, e in enumerate(entries):
        if e.prev_hash != prev:
            return {"ok": False, "first_bad": i,
                    "reason": "prev_hash 不连续（seq=%s）" % e.seq}
        expect = _entry_hash(e.seq, e.ts, e.kind, e.subject, e.digest,
                             e.verdict, e.prev_hash)
        if e.entry_hash != expect:
            return {"ok": False, "first_bad": i,
                    "reason": "entry_hash 被改（seq=%s）" % e.seq}
        prev = e.entry_hash
    return {"ok": True, "count": len(entries), "tail": prev}
