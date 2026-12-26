"""文本归一化与词元切分（纯函数）。

中文没有空格，不能直接 split：逐字 1-gram 对中文查询召回最好，
但 1-gram 的「太碎」要用「只对 CJK 逐字」来兜住 —— 拉丁词保持整词。
"""

from __future__ import annotations

import re
from typing import List, Sequence

_CJK = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf]")
_WORD = re.compile(r"[A-Za-z0-9_]+")
_SPACE = re.compile(r"\s+")

STOPWORDS = frozenset("""
a an the of to and or in on for with by from at as is are was were be been
this that these those it its i you he she they we my your our their
please can could would should do does did have has had not no
""".split())


def is_cjk(ch: str) -> bool:
    return bool(_CJK.match(ch))


def normalize_text(text: str) -> str:
    """折叠空白（逐行折叠，保留换行）。

    为什么不能把所有空白压成空格：多行响应会被压成一行，`min_lines`
    之类的断言就永远量不到真实行数。
    """
    text = (text or "").replace("\u200b", "").replace("\ufeff", "")
    lines = [" ".join(ln.split()) for ln in text.splitlines()]
    return "\n".join(lines).strip()


def normalize_token(tok: str) -> str:
    return tok.strip().lower()


def strip_frontmatter(md: str) -> str:
    """去掉 SKILL.md 开头的 YAML frontmatter（--- ... ---）。"""
    md = (md or "").lstrip()
    if not md.startswith("---"):
        return md
    # 找第二行 ---
    lines = md.splitlines()
    if not lines or lines[0].strip() != "---":
        return md
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[i + 1:]).lstrip("\n")
    return md                     # 没有闭合 → 原样返回，不做破坏性处理


def split_lines(text: str) -> List[str]:
    return [normalize_text(ln) for ln in (text or "").splitlines()]


def truncate(text: str, n: int, ellipsis: str = "…") -> str:
    if n <= 0:
        return ""
    if len(text) <= n:
        return text
    if n <= len(ellipsis):
        return ellipsis[:n]
    return text[: n - len(ellipsis)] + ellipsis


def _cjk_runs(text: str) -> List[str]:
    """提取连续的 CJK 段（非 CJK 字符充当分隔符）。"""
    runs: List[str] = []
    buf = ""
    for ch in text:
        if is_cjk(ch):
            buf += ch
        elif buf:
            runs.append(buf)
            buf = ""
    if buf:
        runs.append(buf)
    return runs


def cjk_ngrams(text: str, n: int = 1) -> List[str]:
    """CJK 连续段按 n-gram 滑窗；非 CJK 保持整词。用于语料召回/相似度。

    为什么必须按「连续段」滑窗而不是逐字取：逐字 1-gram 会把
    「语义检索」拆成 4 个单字，n-gram 的「语义」「检索」永远出不来。
    """
    base = normalize_text(text).lower()
    # CJK 连续段按 n 滑窗；其余部分（拉丁词）保持整词
    grams: List[str] = []
    for run in re.split(r"([\u4e00-\u9fff\u3400-\u4dbf]+)", base):
        if not run:
            continue
        if all(is_cjk(c) for c in run):
            if len(run) >= n:
                grams.extend(run[i:i + n] for i in range(len(run) - n + 1))
            else:
                grams.extend(run)
        else:
            grams.extend(_split_mixed(run))
    return grams


def _split_mixed(chunk: str) -> List[str]:
    """把中英混排的一段切成「CJK 单字 + 拉丁整词」。"""
    out: List[str] = []
    i, n = 0, len(chunk)
    while i < n:
        ch = chunk[i]
        if is_cjk(ch):
            out.append(ch)
            i += 1
            continue
        m = _WORD.match(chunk, i)
        if m:
            out.append(m.group(0))
            i = m.end()
        else:
            i += 1
    return out


def tokens(text: str) -> List[str]:
    """路由/检索用词元：CJK 1-gram + 拉丁整词，剔除停用词。"""
    return [t for t in _split_mixed(normalize_text(text).lower())
            if t not in STOPWORDS]


def contains_any(haystack: str, needles: Sequence[str]) -> List[str]:
    h = (haystack or "").lower()
    return [n for n in needles if n and n.lower() in h]


def longest_common_substring(a: str, b: str) -> str:
    """最长公共子串（动态规划）。用来做「近义短语」双向匹配。"""
    if not a or not b:
        return ""
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    best = 0
    end = 0
    for i in range(1, len(a) + 1):
        ai = a[i - 1]
        for j in range(1, len(b) + 1):
            if ai == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                if dp[i][j] > best:
                    best = dp[i][j]
                    end = i
    return a[end - best:end]
