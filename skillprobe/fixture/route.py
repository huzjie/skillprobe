"""确定性路由：把 query 打分成候选技能，给出分数与理由。

通道权重（与 skillmesh 的经验一致：coverage 而不是命中数 —— 命中
数多的长描述会占便宜，必须按「命中数 / 查询词元数」归一）：
  trigger   1.00
  keyword   0.55 × coverage
  when_not  0.20
  negative -0.45
  category  0.35（仅当分类被显式请求时）

排序规则：(-score, name) —— 分数相同按名称，保证可复算。
"""

from __future__ import annotations

import importlib.util
import os
import re
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

from ..contract.models import Skill
from ..contract.normalize import (
    longest_common_substring, tokens as _tokens,
)

NEG_THRESHOLD = 3           # 负向通道最长公共子串阈值
MIN_SCORE = 0.10            # 低于此分视为「无信号」，返回空结果


@dataclass
class RouteResult:
    skill: str = ""
    score: float = 0.0
    reason: Tuple[str, ...] = ()
    candidates: Tuple[str, ...] = ()

    def to_dict(self) -> Dict[str, Any]:
        return {"skill": self.skill, "score": round(self.score, 4),
                "reason": list(self.reason),
                "candidates": list(self.candidates)}


# 路由函数签名：f(query, skills) -> RouteResult
RouteFn = Callable[[str, Sequence[Skill]], RouteResult]


# ---------------------------------------------------------------------------
# 词元与索引
# ---------------------------------------------------------------------------

def _tok_set(text: str) -> Tuple[str, ...]:
    return tuple(_tokens(text))


def coverage(needle: Sequence[str], hay: Sequence[str]) -> float:
    """needle 被 hay 覆盖的比例。分母是 needle（查询），不是 hay。"""
    if not needle:
        return 0.0
    hay_set = set(hay)
    hit = sum(1 for n in needle if n in hay_set)
    return hit / len(needle)


def _phrase_hit(query: str, phrase: str) -> bool:
    """短语是否命中：整串包含，或词元全覆盖。"""
    q = query.lower()
    p = phrase.lower()
    if not p:
        return False
    if p in q:
        return True
    pt = set(_tok_set(p))
    if not pt:
        return False
    return pt <= set(_tok_set(query))


# 词元覆盖的通用停用词：需求描述里的高频虚词不构成任何技能的信号
_STOP_TOKENS = frozenset("""
的 了 是 在 我 你 他 它 这 那 有 和 与 就 都 也 很 要 把 被 给 让 对 从 到
吗 呢 吧 啊 里 上 说 帮 请 一下 一个 什么 怎么 为什么 哪些 有没有 能不能
么 什 怎 样 今 天 气 去 来 张 个 位 些 点 儿 下 中 后 前 内 外 时 会 能 可
想 需 需 用 找 求 试 看 听 讲 问 答 做 作 成 为 于 及 或 但 而 则 若 如
the a an of to and or in on for with by is are be this that it my your
please can could would should some any do does did have has had not no
""".split())


def _overlap(q_tokens: Sequence[str], pool: set) -> float:
    """查询词元里落在 pool 中的「信息词」比例（剔除停用词）。

    要求去重后至少命中 2 个不同词元：单个汉字的偶然重合（「么」）
    不应构成信号 —— 否则「今天天气怎么样」会被判给 sql-optimize。

    """
    info = [t for t in q_tokens if t not in _STOP_TOKENS]
    if not info:
        info = list(q_tokens)
    if not info:
        return 0.0
    hits = {t for t in info if t in pool}
    if len(hits) < 2:
        return 0.0
    return len(hits) / len(info)


def build_index(skills: Sequence[Skill]) -> Dict[str, Any]:
    """预计算每个技能的词元集与短语表（同 query 多次路由时复用）。"""
    idx: Dict[str, Any] = {}
    # 文档频次：一个词元被越多个技能拥有，它作为「信号」就越廉价。
    # 26 个技能里「的」「天」「样」几乎人人都有 —— 它们不能证明任何事。
    df: Dict[str, int] = {}
    for s in skills:
        owned = set(_tok_set(s.description))
        owned |= set(_tok_set(" ".join(list(s.keywords) + list(s.triggers))))
        for t in owned:
            df[t] = df.get(t, 0) + 1
    total = max(1, len(skills))

    for s in skills:
        desc_tokens = set(_tok_set(s.description))
        kw_text = " ".join(list(s.keywords) + list(s.triggers))
        kw_tokens = set(_tok_set(kw_text))
        trig_tokens = set(_tok_set(" ".join(s.triggers)))
        idx[s.name] = {
            "tokens": desc_tokens,
            "stem_tokens": desc_tokens - _STOP_TOKENS,
            "trigger_tokens": trig_tokens,
            "keyword_tokens": kw_tokens,
            "anchor_tokens": (kw_tokens | trig_tokens) - _STOP_TOKENS,
            "desc_anchors": desc_tokens - _STOP_TOKENS,
            "triggers": [t.lower() for t in s.triggers],
            "keywords": [k.lower() for k in s.keywords],
            "negatives": [t.lower() for t in s.when_not_use],
            "category": s.category.lower(),
            "tags": [t.lower() for t in s.tags],
            # 该技能「独占」的词元：只有它自己有的词，才配当信号。
            # df == 1 的是强信号；df > total/2 的是噪声（「的」「天」这种）。
            "idf": {t: (total / df.get(t, 1)) for t in (kw_tokens | desc_tokens)},
        }
    return idx


# ---------------------------------------------------------------------------
# 打分
# ---------------------------------------------------------------------------

def _idf_discount(q_tokens: Sequence[str], info: Dict[str, Any],
                  field: str) -> float:
    """按命中的词元有多「独占」给一个折扣系数（1.0 = 全是独占词）。

    为什么需要：中文切成 1-gram 后，「今天天气怎么样」里的「天」「样」
    会在 20 多个技能的描述里出现，让所有技能都拿到 0.279 分 —— 于是
    首个按名字排序的技能（chart-viz）被选中。命中的词若是「人人都有的」，
    它证明不了什么，必须折价。
    """
    pool = info.get(field, set()) or set()
    hits = [t for t in q_tokens if t in pool]
    if not hits:
        return 0.0
    idf = info.get("idf", {})
    if not idf:
        return 1.0
    vals = [idf.get(t, 1.0) for t in hits]
    # 用命中的「最大 idf」做折扣：只要有一个独占词命中就该拿满分；
    # 全是大众词时 max 也很小 → 分数被压下去。
    return min(1.0, max(vals) / 3.0)


def _score_one(query: str, q_tokens: Sequence[str], skill: Skill,
               info: Dict[str, Any]) -> Tuple[float, List[str]]:
    score = 0.0
    reasons: List[str] = []

    hit_triggers = [t for t in info["triggers"] if _phrase_hit(query, t)]
    if hit_triggers:
        # 命中多个 trigger 加 15%，但上限 1.0
        s = 1.0 * (1.0 + 0.15 * (len(hit_triggers) - 1))
        score += min(s, 1.0)
        reasons.append("trigger:%s(+%.2f)"
                       % (",".join(hit_triggers[:3]), min(s, 1.0)))

    kw_overlap = _overlap(q_tokens, info.get("keyword_tokens", set()))
    if kw_overlap > 0:
        s = 0.60 * kw_overlap * _idf_discount(q_tokens, info, "keyword_tokens")
        score += s
        reasons.append("keyword:overlap=%.2f(+%.2f)" % (kw_overlap, s))

    # 整词命中：关键词表里的多字词「整串」出现在 query 里 —— 这是最强信号。
    # 为什么单靠 overlap 不够：中文被切成 1-gram 后，关键词表里的
    # 「提示词」会变成「提」「示」「词」，于是「写一份片段」的「份」「写」
    # 也能混进任何技能的关键词表。整串命中才配拿这份加分。
    whole = [k for k in info.get("keywords", ())
             if len(k) >= 2 and k in query.lower()]
    if whole:
        s = min(0.45, 0.30 * len(whole))
        score += s
        reasons.append("kw-whole:%s(+%.2f)" % (",".join(whole[:3]), s))

    # 描述/触发短语的词元覆盖（兜底通道：没有关键词也有分）
    desc_overlap = _overlap(q_tokens, info.get("stem_tokens", set()))
    trig_overlap = _overlap(q_tokens, info.get("trigger_tokens", set()))
    cov = max(desc_overlap, trig_overlap)
    if cov > 0:
        s = 0.55 * cov * _idf_discount(q_tokens, info, "stem_tokens")
        score += s
        reasons.append("desc:overlap=%.2f(+%.2f)" % (cov, s))

    # category 只在「整词命中」时给分：子串匹配会让 ai 命中 explain 里的 ai；
    # 且权重必须低（0.35 时「ai/code」这类宽分类会直接压过真正的关键词信号）
    cat = info["category"]
    if cat and cat in set(t.lower() for t in q_tokens):
        score += 0.18
        reasons.append("category:%s(+0.18)" % cat)

    hit_tags = [t for t in info["tags"] if t and t in query.lower()]
    if hit_tags:
        # tag 是弱信号：只做加权，直接 +0.30 会把「SQL 注入」判给 sql-optimize
        s = 0.12 * (1.0 + 0.15 * (len(hit_tags) - 1))
        score += min(s, 0.20)
        reasons.append("tag:%s(+%.2f)" % (",".join(hit_tags[:3]),
                                          min(s, 0.20)))

    # 负向：when_not_use 与 query 的最长公共子串 >= 3 才扣分
    neg_hits = []
    for n in info["negatives"]:
        ics = longest_common_substring(query.lower(), n)
        if len(ics) >= NEG_THRESHOLD:
            neg_hits.append("%s(%s)" % (n[:12], ics))
    if neg_hits:
        score -= 0.30 * min(len(neg_hits), 1)
        reasons.append("negative:%s(-0.30)" % ",".join(neg_hits[:2]))

    # anchor 倍率：技能声明过的关键词/触发词才配拿高分。
    # 没有 anchor 的技能只能靠描述词元蹭分 —— 这是「无信号拒答」的关键。
    # 收益递减：3 个 anchor 命中就 ×1.35 会让「只是撞了 3 个常见词」的技能
    # 追平真正命中的技能，所以超过 3 个之后每多一个只再给一点点。
    anchor_hits = _anchor_hit_count(q_tokens, info.get("anchor_tokens", set()))
    if anchor_hits >= 2:
        mult = 1.0 + min(0.35, 0.12 * anchor_hits)
        score *= mult
        reasons.append("anchor×%d(×%.2f)" % (anchor_hits, mult))

    # 描述词元覆盖低 → 挤压一点（避免「碰巧一个词一样」就拿到高门槛分）
    if desc_overlap < 0.10:
        score *= 0.85
        reasons.append("low-desc(×0.85)")

    return max(score, 0.0), reasons


def _anchor_hit_count(q_tokens: Sequence[str], anchors: set) -> int:
    return len({t for t in q_tokens if t in anchors})


def route_fixture(query: str, skills: Sequence[Skill],
                  index: Optional[Dict[str, Any]] = None) -> RouteResult:
    """内置确定性路由。query 为空时返回空结果（不抛异常）。"""
    q = (query or "").strip()
    if not q or not skills:
        return RouteResult()
    q_tokens = _tok_set(q)
    idx = index or build_index(skills)
    scored: List[Tuple[float, str, List[str]]] = []
    for s in skills:
        sc, reasons = _score_one(q, q_tokens, s, idx.get(s.name, {}))
        if sc >= MIN_SCORE:
            scored.append((sc, s.name, reasons))
    if not scored:
        return RouteResult()
    scored.sort(key=lambda x: (-x[0], x[1]))
    top = scored[0]
    cands = tuple("%s=%.3f" % (n, sc) for sc, n, _ in scored[:5])
    return RouteResult(skill=top[1], score=top[0], reason=tuple(top[2]),
                       candidates=cands)


# ---------------------------------------------------------------------------
# 插件路由：外部脚本实现 route(query, skills) -> dict
# ---------------------------------------------------------------------------

def load_plugin(path: str) -> RouteFn:
    """从 .py 插件加载路由函数。约定模块里有 route(query, skills)。"""
    path = os.path.abspath(path)
    if not os.path.isfile(path):
        raise FileNotFoundError("路由插件不存在：%s" % path)
    spec = importlib.util.spec_from_file_location("skillprobe_plugin", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("无法加载插件：%s" % path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fn = getattr(mod, "route", None)
    if not callable(fn):
        raise RuntimeError("插件 %s 缺少 route(query, skills) 函数" % path)
    return fn


def route_plugin(fn: RouteFn, query: str,
                 skills: Sequence[Skill]) -> RouteResult:
    """调用插件路由并做形状归一化。"""
    out = fn(query, skills)
    if isinstance(out, RouteResult):
        return out
    if isinstance(out, dict):
        return RouteResult(
            skill=str(out.get("skill") or out.get("name") or ""),
            score=float(out.get("score") or 0.0),
            reason=tuple(str(x) for x in (out.get("reason") or ())),
            candidates=tuple(str(x) for x in (out.get("candidates") or ())),
        )
    if isinstance(out, str):
        return RouteResult(skill=out)
    raise TypeError("插件 route() 必须返回 dict/RouteResult/str，"
                    "实际 %r" % type(out).__name__)
