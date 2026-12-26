"""零依赖 YAML frontmatter 解析器（SKILL.md 用）。

为什么不用 PyYAML：整个项目承诺零第三方依赖，SKILL.md 的 frontmatter
只是 YAML 的极小真子集：标量 + 列表 + dict 列表 + 少量多行字符串。

结构解析用缩进栈而不是「逐行 if-else 拼状态」—— 后者很容易在
「列表项里的 dict 续行」这种地方拼错（同类项目真实翻车过：required
字段丢失、dump 出 str(dict)）。这里统一走一个递归下降，边界更硬。
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Tuple


class FrontmatterError(ValueError):
    pass


_IDENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*$")
_TRUE = {"true", "yes", "on"}
_FALSE = {"false", "no", "off"}


def parse_frontmatter(text: str) -> Tuple[Dict[str, Any], str]:
    """返回 (frontmatter dict, 正文)。无 frontmatter 返回 ({}, 全文)。"""
    lines = (text or "").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text or ""
    end = -1
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end < 0:
        raise FrontmatterError("frontmatter 没有闭合的 --- 分隔线")
    body = "\n".join(lines[end + 1:])
    block = lines[1:end]
    rows = _rows(block)
    data, _ = _parse_block(rows, 0, 0)
    if not isinstance(data, dict):
        raise FrontmatterError("frontmatter 顶层必须是 mapping")
    return data, body


# ---------------------------------------------------------------------------
# 行预处理
# ---------------------------------------------------------------------------

def _rows(lines: List[str]) -> List[Tuple[int, str]]:
    out: List[Tuple[int, str]] = []
    for raw in lines:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        out.append((indent, raw.strip()))
    return out


# ---------------------------------------------------------------------------
# 递归下降
# ---------------------------------------------------------------------------

def _parse_block(rows: List[Tuple[int, str]], i: int,
                 base_indent: int) -> Tuple[Any, int]:
    """解析从 i 开始、缩进 >= base_indent 的块。返回 (value, next_i)。"""
    if i >= len(rows):
        return None, i
    indent, text = rows[i]
    if _is_item(text):
        return _parse_list(rows, i, indent)
    return _parse_map(rows, i, indent)


def _is_item(text: str) -> bool:
    return text == "-" or text.startswith("- ")


def _parse_map(rows: List[Tuple[int, str]], i: int,
               indent: int) -> Tuple[Dict[str, Any], int]:
    out: Dict[str, Any] = {}
    while i < len(rows):
        cur_indent, text = rows[i]
        if cur_indent != indent:
            break
        if _is_item(text):
            break                      # 交还给上层（列表属于上层 key）
        if ":" not in text:
            raise FrontmatterError("frontmatter 无法解析的行：%r" % text)
        key, rest = text.split(":", 1)
        key = key.strip()
        if not _IDENT.match(key):
            raise FrontmatterError("非法 key：%r" % key)
        rest = rest.strip()
        i += 1
        if rest == "":
            # 值在下一行（列表/嵌套块/多行字符串）
            if i < len(rows) and rows[i][0] > indent:
                value, i = _parse_block(rows, i, rows[i][0])
                out[key] = value
            else:
                out[key] = ""
            continue
        value, i = _parse_scalar(rest, rows, i, indent)
        out[key] = value
    return out, i


def _parse_list(rows: List[Tuple[int, str]], i: int,
                indent: int) -> Tuple[List[Any], int]:
    out: List[Any] = []
    while i < len(rows):
        cur_indent, text = rows[i]
        if cur_indent != indent:
            break
        if not _is_item(text):
            break
        rest = text[1:].strip()
        i += 1
        if rest == "":
            # 空列表项：可能是下一层嵌套
            if i < len(rows) and rows[i][0] > indent:
                value, i = _parse_block(rows, i, rows[i][0])
                out.append(value)
            else:
                out.append(None)
            continue
        if ":" in rest and _is_ident(rest.split(":", 1)[0]):
            # 列表项是 dict：inline 第一个 key/value，续行（缩进更深）补字段
            k, v = rest.split(":", 1)
            item: Dict[str, Any] = {k.strip(): _scalar_value(v.strip())}
            while i < len(rows) and rows[i][0] > indent:
                cont_indent, cont_text = rows[i]
                if _is_item(cont_text):
                    break              # 下一个列表项
                if ":" not in cont_text:
                    raise FrontmatterError(
                        "dict 列表项的续行无法解析：%r" % cont_text)
                k2, v2 = cont_text.split(":", 1)
                if not _is_ident(k2.strip()):
                    raise FrontmatterError("非法 key：%r" % k2)
                item[k2.strip()] = _scalar_value(v2.strip())
                i += 1
            out.append(item)
            continue
        out.append(_scalar_value(rest))
    return out, i


def _parse_scalar(rest: str, rows: List[Tuple[int, str]], i: int,
                  indent: int) -> Tuple[Any, int]:
    # 多行字符串：| 或 >
    if rest in ("|", ">", "|-", ">-", "|+", ">+"):
        lines: List[str] = []
        while i < len(rows) and rows[i][0] > indent:
            lines.append(rows[i][1])
            i += 1
        if rest.startswith(">"):
            joined = " ".join(lines)
        else:
            joined = "\n".join(lines)
        if rest.endswith("-"):
            joined = joined.rstrip("\n")
        return joined, i
    return _scalar_value(rest), i


def _is_ident(text: str) -> bool:
    return bool(_IDENT.match(text))


# ---------------------------------------------------------------------------
# 标量
# ---------------------------------------------------------------------------

def _scalar_value(text: str) -> Any:
    text = text.strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in ("'", '"'):
        inner = text[1:-1]
        if text[0] == '"':
            inner = inner.replace('\\"', '"').replace("\\n", "\n")
        return inner
    if text.startswith("[") and text.endswith("]"):
        inner = text[1:-1].strip()
        if not inner:
            return []
        return [_scalar_value(x) for x in _split_commas(inner)]
    low = text.lower()
    if low in _TRUE:
        return True
    if low in _FALSE:
        return False
    if low in ("null", "~", ""):
        return None
    try:
        return int(text)
    except ValueError:
        pass
    try:
        return float(text)
    except ValueError:
        pass
    return text


def _split_commas(text: str) -> List[str]:
    """按逗号切，但不切引号里的逗号。"""
    out: List[str] = []
    buf = ""
    quote = ""
    for ch in text:
        if quote:
            buf += ch
            if ch == quote:
                quote = ""
            continue
        if ch in ("'", '"'):
            quote = ch
            buf += ch
            continue
        if ch == ",":
            out.append(buf.strip())
            buf = ""
            continue
        buf += ch
    if buf.strip():
        out.append(buf.strip())
    return out


# ---------------------------------------------------------------------------
# 写回
# ---------------------------------------------------------------------------

def dump_frontmatter(data: Dict[str, Any]) -> str:
    """把 dict 写回 frontmatter 文本。

    列表里的 dict 必须逐 key 缩进输出，不能 str(dict)——那样产出的
    不是合法 YAML（同类项目真实踩过）。
    """
    lines: List[str] = ["---"]
    for k, v in data.items():
        if isinstance(v, list):
            if not v:
                lines.append("%s: []" % k)
                continue
            lines.append("%s:" % k)
            for item in v:
                if isinstance(item, dict):
                    first = True
                    for k2, v2 in item.items():
                        prefix = "  - " if first else "    "
                        lines.append("%s%s: %s" % (prefix, k2, _fmt(v2)))
                        first = False
                else:
                    lines.append("  - %s" % _fmt(item))
        elif isinstance(v, dict):
            lines.append("%s:" % k)
            for k2, v2 in v.items():
                lines.append("  %s: %s" % (k2, _fmt(v2)))
        else:
            lines.append("%s: %s" % (k, _fmt(v)))
    lines.append("---")
    return "\n".join(lines) + "\n"


def _fmt(v: Any) -> str:
    if v is True:
        return "true"
    if v is False:
        return "false"
    if v is None:
        return "null"
    if isinstance(v, str) and (v == "" or any(c in v for c in ":#")):
        return '"%s"' % v.replace('"', '\\"')
    return str(v)
