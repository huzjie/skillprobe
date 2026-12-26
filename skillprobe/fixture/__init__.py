"""L2 fixture 层 —— 评测的执行模型（可插拔）。

评测的核心不是「跑得多好看」，而是「同一份输入能不能得到同一份
结果」。所以这一层的每个路由函数都必须是**确定性**的：同输入
同输出，可复算。真实模型的调用被隔离在 harness 层，这里只定义
「接入协议」与「内置的几种确定性路由」。

路由是对「Agent 选哪个技能」的判定，不是模型的替代品 —— 但它足够
用来做门禁里的回归测试：技能描述改了一个词、触发词换了一个说法，
分数立刻会变。
"""

from .route import (
    RouteResult, RouteFn, build_index, route_fixture, route_plugin,
    load_plugin,
)
from .facts import FixtureFacts, collect_facts
from .corpus import build_corpus, CorpusStats

__all__ = [
    "RouteResult", "RouteFn", "build_index", "route_fixture",
    "route_plugin", "load_plugin", "FixtureFacts", "collect_facts",
    "build_corpus", "CorpusStats",
]
