"""L0 contract layer —— 纯数据与纯函数，零 I/O、零内部依赖。

这一层只做两件事：定义形状（数据类/枚举/错误码），以及提供与
形状相关的纯计算（摘要、归一化、规范排序）。任何需要读文件、发
网络、读环境变量的东西都不许出现在这里 —— 否则单测无法在无 I/O
的前提下把语义钉死。
"""

from .errors import (
    ERROR_CODES, ProbeError, bad_input, config_error, eval_error,
    write_error, unknown_id,
)
from .verdict import Verdict, combine, rank, is_blocking
from .ids import kebab, short_hash, canonical_digest, stable_key
from .normalize import (
    normalize_text, normalize_token, split_lines, strip_frontmatter,
    truncate, cjk_ngrams, is_cjk,
)

__all__ = [
    "ERROR_CODES", "ProbeError", "bad_input", "config_error", "eval_error",
    "write_error", "unknown_id", "Verdict", "combine", "rank", "is_blocking",
    "kebab", "short_hash", "canonical_digest", "stable_key",
    "normalize_text", "normalize_token", "split_lines", "strip_frontmatter",
    "truncate", "cjk_ngrams", "is_cjk",
]
