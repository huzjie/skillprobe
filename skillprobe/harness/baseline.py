"""基线存取：把一次被接受的评测固化成 Baseline，供下次回归对比。

store 用「按 label 存放的 JSON 文件」—— 不引数据库。BaselineStore
只做增/取/列，不做比较逻辑（比较在 metrics.regression）。
"""

from __future__ import annotations

import os
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from ..contract.ids import canonical_digest
from ..contract.models import Baseline, CaseResult, Skill
from ..spec.loader import read_json, write_json


def baseline_from_summary(summary: Any, cases: Sequence[CaseResult],
                          label: str = "baseline",
                          skills: Sequence[Skill] = ()) -> Baseline:
    verdicts = {r.case_id: r.verdict for r in cases}
    skill_digests = {s.name: canonical_digest(s.to_dict())
                     for s in skills}
    return Baseline(
        label=label,
        digest=canonical_digest(verdicts),
        pass_rate=round(float(summary.pass_rate), 4),
        case_verdicts=verdicts,
        skill_digests=skill_digests,
        created=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        meta={"total": summary.total, "verdict": str(summary.verdict)},
    )


def write_baseline(path: str, b: Baseline) -> None:
    out = b.to_dict()
    out = dict(out, pass_rate=b.pass_rate,
               case_verdicts=dict(b.case_verdicts),
               skill_digests=dict(b.skill_digests))
    write_json(path, out)


class BaselineStore:
    """一个目录下的多个基线（label → Baseline）。"""

    def __init__(self, root: str = "baselines") -> None:
        self.root = root

    def _path(self, label: str) -> str:
        safe = "".join(c if c.isalnum() or c in "-_." else "_"
                       for c in label)
        return os.path.join(self.root, safe + ".json")

    def put(self, b: Baseline) -> str:
        p = self._path(b.label)
        write_baseline(p, b)
        return p

    def get(self, label: str) -> Optional[Baseline]:
        p = self._path(label)
        if not os.path.isfile(p):
            return None
        from ..spec.loader import load_baseline_file
        return load_baseline_file(p)

    def list(self) -> List[str]:
        if not os.path.isdir(self.root):
            return []
        return sorted(os.path.splitext(f)[0]
                      for f in os.listdir(self.root) if f.endswith(".json"))

    def latest(self) -> Optional[Baseline]:
        labels = self.list()
        if not labels:
            return None
        return self.get(labels[-1])
