"""把「技能 + 用例」拼成可复算的语料指纹。

语料指纹是回归对比的锚：技能描述改一个字、用例加一条，指纹就变。
这不是为了好看 —— 门禁里「基线对不上」必须能解释成「输入变了」，
否则「结果变了」是没意义的。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Sequence, Tuple

from ..contract.ids import canonical_digest
from ..contract.models import EvalCase, Skill


@dataclass
class CorpusStats:
    skills: int = 0
    cases: int = 0
    tags: int = 0
    difficulties: int = 0
    skill_chars: int = 0
    case_chars: int = 0
    digest: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "skills": self.skills, "cases": self.cases, "tags": self.tags,
            "difficulties": self.difficulties,
            "skill_chars": self.skill_chars, "case_chars": self.case_chars,
            "digest": self.digest,
        }


def build_corpus(skills: Sequence[Skill],
                 cases: Sequence[EvalCase]) -> CorpusStats:
    """统计 + 指纹。字段顺序固定，保证跨平台一致。"""
    skill_blob = "\n".join(s.to_dict().__repr__() if False else
                           _skill_key(s) for s in skills)
    case_blob = "\n".join(_case_key(c) for c in cases)
    digest = canonical_digest({
        "skills": [_skill_key(s) for s in skills],
        "cases": [_case_key(c) for c in cases],
    })
    tags = set()
    diffs = set()
    for c in cases:
        tags.update(c.tags)
        diffs.add(c.difficulty)
    return CorpusStats(
        skills=len(skills), cases=len(cases), tags=len(tags),
        difficulties=len(diffs),
        skill_chars=len(skill_blob), case_chars=len(case_blob),
        digest=digest,
    )


def _skill_key(s: Skill) -> str:
    return "|".join([
        s.name, s.description, ",".join(s.triggers),
        ",".join(s.keywords), ",".join(s.when_not_use),
        s.category, ",".join(s.tags), s.version,
    ])


def _case_key(c: EvalCase) -> str:
    return "|".join([
        c.id, c.query, c.expected, ",".join(c.forbidden),
        c.difficulty, ",".join(c.tags),
    ])
