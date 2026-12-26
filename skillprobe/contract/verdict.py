"""四值裁决：PASS / WARN / FAIL / ERROR。

合并律 ERROR > FAIL > WARN > PASS —— ERROR 必须独立于 FAIL：
「评测说你不合格」和「评测自己坏了」是两件事，CI 里前者该拦发布、
后者该修评测。把它们并成一个值，门禁就失去了诊断意义。
"""

from __future__ import annotations

from enum import Enum
from typing import Iterable


class Verdict(str, Enum):
    PASS = "PASS"
    WARN = "WARN"
    FAIL = "FAIL"
    ERROR = "ERROR"

    def __str__(self) -> str:  # 让 f-string / print 输出干净
        return self.value


_ORDER = {Verdict.PASS: 0, Verdict.WARN: 1, Verdict.FAIL: 2, Verdict.ERROR: 3}


def rank(v: Verdict) -> int:
    return _ORDER[v]


def combine(verdicts: Iterable[Verdict]) -> Verdict:
    """多个裁决取最严；空集合返回 PASS（没有失败就是通过）。"""
    out = Verdict.PASS
    for v in verdicts:
        if _ORDER[v] > _ORDER[out]:
            out = v
    return out


def is_blocking(v: Verdict) -> bool:
    """阻断语义：FAIL 与 ERROR 拦发布，WARN 只提示。"""
    return v in (Verdict.FAIL, Verdict.ERROR)


def severity(v: Verdict) -> str:
    return {Verdict.PASS: "通过", Verdict.WARN: "提醒",
            Verdict.FAIL: "不通过", Verdict.ERROR: "评测错误"}[v]
