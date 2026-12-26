"""自检组：contract 层语义（纯函数零依赖，不需要外部资源）。"""

from __future__ import annotations

from typing import List

from ..contract.ids import canonical_digest, kebab, short_hash
from ..contract.normalize import (
    cjk_ngrams, longest_common_substring, normalize_text, strip_frontmatter,
    tokens,
)
from ..contract.verdict import Verdict, combine, is_blocking
from .registry import CheckResult, group


@group("contract", "contract 层纯函数的语义不变量")
def check_contract() -> List[CheckResult]:
    out: List[CheckResult] = []

    out.append(CheckResult(
        "verdict.combine 取最严",
        combine([Verdict.PASS, Verdict.WARN, Verdict.FAIL]) == Verdict.FAIL))

    out.append(CheckResult(
        "verdict.ERROR 独立于 FAIL",
        combine([Verdict.FAIL, Verdict.ERROR]) == Verdict.ERROR))

    out.append(CheckResult(
        "is_blocking 只拦 FAIL/ERROR",
        is_blocking(Verdict.FAIL) and is_blocking(Verdict.ERROR)
        and not is_blocking(Verdict.WARN) and not is_blocking(Verdict.PASS)))

    out.append(CheckResult(
        "空集合合并为 PASS",
        combine([]) == Verdict.PASS))

    d1 = canonical_digest({"b": 1, "a": 2})
    d2 = canonical_digest({"a": 2, "b": 1})
    out.append(CheckResult("canonical_digest 顺序无关", d1 == d2))

    out.append(CheckResult(
        "kebab 归一化",
        kebab("PDF Processing!") == "pdf-processing"))

    out.append(CheckResult(
        "short_hash 稳定", short_hash("abc") == short_hash("abc")
        and len(short_hash("abc", 8)) == 8))

    out.append(CheckResult(
        "strip_frontmatter 去头留正文",
        strip_frontmatter("---\na: 1\n---\nbody\n").strip() == "body"))

    out.append(CheckResult(
        "tokens 中文逐字 + 拉丁整词",
        tokens("提取 PDF 文本") == ["提", "取", "pdf", "文", "本"]))

    out.append(CheckResult(
        "最长公共子串能抓近义短语",
        longest_common_substring("语义检索", "我需要语义检索能力") == "语义检索"))

    out.append(CheckResult(
        "cjk_ngrams 产生连续汉字 gram",
        "语义" in cjk_ngrams("语义检索", 2)))

    out.append(CheckResult(
        "normalize_text 折叠空白",
        normalize_text(" a  \t b ") == "a b"))

    return out
