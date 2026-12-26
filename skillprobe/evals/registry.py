"""自检套件注册表。

发现机制：扫描本包下的 *.py，把带 __SP_CHECKS__ 属性的模块函数
收进来。为什么不用装饰器全局注册表 + import 顺序 —— 因为直接跑
`python -m skillprobe doctor` 时，如果模块没被 import 就「零组」，
医生看着全绿其实什么都没查。扫描目录不依赖 import 顺序。
"""

from __future__ import annotations

import importlib
import os
import pkgutil
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Sequence


class CheckError(ValueError):
    pass


@dataclass
class CheckResult:
    name: str
    ok: bool
    detail: str = ""

    def to_dict(self) -> Dict[str, object]:
        return {"name": self.name, "ok": self.ok, "detail": self.detail}


@dataclass
class CheckGroup:
    name: str
    fn: Callable[[], List[CheckResult]]
    description: str = ""


def group(name: str, description: str = "") -> Callable:
    def deco(fn: Callable) -> Callable:
        fn.__sp_group__ = (name, description)
        return fn
    return deco


def load_all_groups() -> List[CheckGroup]:
    """扫描本包所有模块，收集带 __sp_group__ 的函数。"""
    pkg_dir = os.path.dirname(os.path.abspath(__file__))
    found: List[CheckGroup] = []
    for mod_info in pkgutil.iter_modules([pkg_dir]):
        if not mod_info.name.startswith("g_"):
            continue
        mod = importlib.import_module(
            "%s.%s" % (__name__.rsplit(".", 1)[0], mod_info.name))
        for attr in dir(mod):
            obj = getattr(mod, attr)
            meta = getattr(obj, "__sp_group__", None)
            if meta and callable(obj):
                found.append(CheckGroup(name=meta[0], fn=obj,
                                        description=meta[1]))
    found.sort(key=lambda g: g.name)
    return found


def run_group(g: CheckGroup) -> List[CheckResult]:
    try:
        return list(g.fn() or [])
    except Exception as exc:            # noqa: BLE001
        return [CheckResult(g.name, False,
                            "组内异常：%s: %s" % (type(exc).__name__, exc))]


def run_doctor(selected: Optional[Sequence[str]] = None
               ) -> Dict[str, object]:
    groups = load_all_groups()
    if selected:
        want = set(selected)
        groups = [g for g in groups if g.name in want]
    if not groups:
        # 沉默失效的检查器比没有更糟：一组都没找到必须报错
        return {"ok": False, "groups": 0,
                "results": [CheckResult("registry", False,
                                        "没有发现任何自检组").to_dict()]}
    results: List[CheckResult] = []
    for g in groups:
        results.extend(run_group(g))
    ok = all(r.ok for r in results) and len(results) > 0
    return {"ok": ok, "groups": len(groups),
            "passed": sum(1 for r in results if r.ok),
            "total": len(results),
            "results": [r.to_dict() for r in results]}
