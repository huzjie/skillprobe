"""标识符与规范摘要。

摘要要跨平台一致：路径一律 POSIX、键排序、紧凑分隔 —— 否则 Windows
上算出的 digest 和 Linux CI 上对不上，「同一份输入同一份结果」就成了
空话。这也是哈希链账本能当证据的前提。
"""

from __future__ import annotations

import hashlib
import json
import re
from typing import Any, Iterable, Mapping, Sequence


def kebab(text: str) -> str:
    """把任意文本归一化成 kebab-case 标识符。"""
    text = text.strip().lower()
    text = re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "-", text)
    text = re.sub(r"-{2,}", "-", text).strip("-")
    return text or "unnamed"


def short_hash(data: str, n: int = 12) -> str:
    return hashlib.sha256(data.encode("utf-8")).hexdigest()[:n]


def canonical_digest(obj: Any) -> str:
    """对任意 JSON 值做规范化摘要：顺序无关、紧凑分隔、UTF-8 稳定。"""
    blob = json.dumps(obj, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), default=str)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def stable_key(items: Iterable[Sequence[Any]]) -> list:
    """把嵌套序列转成可比较的稳定键（不依赖 dict 的顺序）。"""
    return [tuple(i) for i in items]


def posix(path: str) -> str:
    """统一用 POSIX 分隔符，保证跨平台摘要一致。"""
    return path.replace("\\", "/")
