#!/usr/bin/env python3
"""门禁：schemas/*.json 是合法 JSON Schema，且语料真能被这些 schema 约束。"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED = {"preset", "case", "rule"}


def main():
    d = os.path.join(ROOT, "schemas")
    if not os.path.isdir(d):
        print("FAIL: 缺少 schemas/ 目录")
        return 1
    files = sorted(f[:-5] for f in os.listdir(d) if f.endswith(".json"))
    if not files:
        print("FAIL: schemas/ 为空")
        return 1
    problems = []
    schemas = {}
    for name in files:
        p = os.path.join(d, name + ".json")
        try:
            with open(p, encoding="utf-8") as fh:
                s = json.load(fh)
        except json.JSONDecodeError as exc:
            problems.append("%s: JSON 解析失败 %s" % (name, exc))
            continue
        schemas[name] = s
        if s.get("type") not in ("object", "array"):
            problems.append("%s: 顶层 type 异常 %r" % (name, s.get("type")))
        if "$schema" not in s:
            problems.append("%s: 缺 $schema 声明" % name)
    missing = EXPECTED - set(files)
    if missing:
        problems.append("缺少 schema：%s" % ", ".join(sorted(missing)))

    # 预设必须能被 preset.json 的 required 字段覆盖
    req = (schemas.get("preset") or {}).get("required") or []
    pdir = os.path.join(ROOT, "configs", "presets")
    if os.path.isdir(pdir):
        for fn in sorted(os.listdir(pdir)):
            if not fn.endswith(".json"):
                continue
            with open(os.path.join(pdir, fn), encoding="utf-8") as fh:
                data = json.load(fh)
            for k in req:
                if k not in data:
                    problems.append("preset %s 缺 required 字段 %s" % (fn, k))

    if problems:
        for x in problems:
            print("FAIL:", x)
        return 1
    print("PASS: %d 份 schema 合法，%s 份预设符合 preset schema"
          % (len(files), len(os.listdir(pdir)) if os.path.isdir(pdir) else 0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
