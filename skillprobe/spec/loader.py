"""文件加载：SKILL.md / 用例 / 规则 / 基线 → contract 模型（带 IO）。"""

from __future__ import annotations

import json
import os
from typing import Any, Dict, Iterable, List, Optional, Tuple

from ..contract.errors import config_error, bad_input
from ..contract.models import Baseline, EvalCase, Rule, Skill
from .frontmatter import FrontmatterError, parse_frontmatter


# ---------------------------------------------------------------------------
# 通用读写
# ---------------------------------------------------------------------------

def read_json(path: str) -> Any:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path: str, obj: Any) -> None:
    d = os.path.dirname(os.path.abspath(path))
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")


def read_jsonl(path: str) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    with open(path, encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise config_error(
                    "%s 第 %d 行不是合法 JSON" % (os.path.basename(path), i),
                    detail=str(exc)) from None
    return out


def write_jsonl(path: str, rows: Iterable[Dict[str, Any]]) -> None:
    d = os.path.dirname(os.path.abspath(path))
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


# ---------------------------------------------------------------------------
# SKILL.md
# ---------------------------------------------------------------------------

def _str_tuple(v: Any) -> Tuple[str, ...]:
    if v is None:
        return ()
    if isinstance(v, str):
        return (v,) if v.strip() else ()
    if isinstance(v, (list, tuple)):
        out: List[str] = []
        for x in v:
            if isinstance(x, str) and x.strip():
                out.append(x.strip())
            elif isinstance(x, dict):
                # dict 项：取 name / text 字段
                for k in ("name", "text", "value", "trigger", "keyword"):
                    if isinstance(x.get(k), str):
                        out.append(x[k].strip())
                        break
        return tuple(out)
    return ()


def load_skill_md(path: str) -> Skill:
    with open(path, encoding="utf-8") as f:
        text = f.read()
    try:
        meta, body = parse_frontmatter(text)
    except FrontmatterError as exc:
        raise config_error("SKILL.md frontmatter 解析失败：%s" % path,
                           detail=str(exc)) from None
    name = str(meta.get("name") or os.path.basename(os.path.dirname(path)))
    description = str(meta.get("description") or "").strip()
    if not description:
        # 退回正文首段作为描述（容错：手写 SKILL.md 常忘写 description）
        description = " ".join(
            ln.strip() for ln in body.splitlines() if ln.strip())[:200]
    return Skill(
        name=name.strip(),
        description=description,
        triggers=_str_tuple(meta.get("triggers")),
        keywords=_str_tuple(meta.get("keywords")),
        when_not_use=_str_tuple(meta.get("when_not_use")
                               or meta.get("when-not-use")),
        category=str(meta.get("category") or ""),
        tags=_str_tuple(meta.get("tags")),
        version=str(meta.get("version") or ""),
        source=path,
    )


def load_skills_dir(root: str) -> List[Skill]:
    """扫描目录下所有 SKILL.md（含子目录），按 name 排序。"""
    found: List[str] = []
    for dirpath, _dirnames, filenames in os.walk(root):
        for fn in filenames:
            if fn.lower() == "skill.md":
                found.append(os.path.join(dirpath, fn))
    found.sort()
    return [load_skill_md(p) for p in found]


# ---------------------------------------------------------------------------
# 用例
# ---------------------------------------------------------------------------

def load_cases_file(path: str) -> List[EvalCase]:
    ext = os.path.splitext(path)[1].lower()
    if ext == ".jsonl":
        raw = read_jsonl(path)
    elif ext == ".json":
        data = read_json(path)
        raw = data if isinstance(data, list) else data.get("cases", [])
        if not isinstance(raw, list):
            raise config_error("用例文件必须是数组：%s" % path)
    else:
        raise config_error("用例文件只支持 .json / .jsonl：%s" % path)
    out: List[EvalCase] = []
    for i, row in enumerate(raw):
        if not isinstance(row, dict):
            raise config_error("用例第 %d 条不是对象" % (i + 1))
        cid = str(row.get("id") or "case-%03d" % (i + 1))
        out.append(EvalCase(
            id=cid,
            query=str(row.get("query") or ""),
            expected=str(row.get("expected") or ""),
            forbidden=tuple(_str_tuple(row.get("forbidden"))),
            difficulty=str(row.get("difficulty") or "normal"),
            tags=_str_tuple(row.get("tags")),
            note=str(row.get("note") or ""),
        ))
    return out


# ---------------------------------------------------------------------------
# 规则
# ---------------------------------------------------------------------------

def load_rules_file(path: str) -> List[Rule]:
    data = read_json(path)
    if isinstance(data, dict):
        data = data.get("rules", [])
    if not isinstance(data, list):
        raise config_error("规则文件必须是数组或 {rules:[...]}：%s" % path)
    out: List[Rule] = []
    for i, row in enumerate(data):
        if not isinstance(row, dict):
            raise config_error("规则第 %d 条不是对象" % (i + 1))
        out.append(Rule(
            id=str(row.get("id") or "rule-%03d" % (i + 1)),
            kind=str(row.get("kind") or ""),
            value=row.get("value"),
            message=str(row.get("message") or ""),
            severity=str(row.get("severity") or "fail"),
            scope=str(row.get("scope") or "response"),
        ))
    return out


# ---------------------------------------------------------------------------
# 基线
# ---------------------------------------------------------------------------

def load_baseline_file(path: str) -> Baseline:
    data = read_json(path)
    if not isinstance(data, dict):
        raise config_error("基线文件必须是对象：%s" % path)
    return Baseline(
        label=str(data.get("label") or "baseline"),
        digest=str(data.get("digest") or ""),
        pass_rate=float(data.get("pass_rate") or 0.0),
        case_verdicts=dict(data.get("case_verdicts") or {}),
        skill_digests=dict(data.get("skill_digests") or {}),
        created=str(data.get("created") or ""),
        meta=dict(data.get("meta") or {}),
    )
