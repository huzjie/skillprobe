#!/usr/bin/env python3
"""门禁：文档齐备性（ADR / guides / recipes 数量与索引一致）。"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    docs = os.path.join(ROOT, "docs")
    problems = []

    adr_dir = os.path.join(docs, "adr")
    adrs = sorted(f for f in os.listdir(adr_dir)
                  if f.endswith(".md")) if os.path.isdir(adr_dir) else []
    if len(adrs) < 8:
        problems.append("ADR 只有 %d 篇（要求 >= 8）" % len(adrs))
    for f in adrs:
        with open(os.path.join(adr_dir, f), encoding="utf-8") as fh:
            text = fh.read()
        if not re.search(r"^#\s", text, re.M):
            problems.append("ADR %s 没有标题" % f)
        if "## 决定" not in text:
            problems.append("ADR %s 缺「## 决定」段" % f)

    for sub, min_n in (("guides", 4), ("recipes", 4)):
        d = os.path.join(docs, sub)
        files = sorted(f for f in os.listdir(d)
                       if f.endswith(".md")) if os.path.isdir(d) else []
        if len(files) < min_n:
            problems.append("docs/%s 只有 %d 篇（要求 >= %d）"
                            % (sub, len(files), min_n))

    # 索引文件必须提到每一篇 ADR
    idx = os.path.join(docs, "README.md")
    if not os.path.isfile(idx):
        problems.append("缺 docs/README.md 索引")
    else:
        with open(idx, encoding="utf-8") as fh:
            index = fh.read()
        for f in adrs:
            if f not in index and f[:-3] not in index:
                problems.append("docs/README.md 未索引 ADR %s" % f)

    if problems:
        for x in problems:
            print("FAIL:", x)
        return 1
    print("PASS: %d 篇 ADR / guides+recipes 齐备 / 索引一致" % len(adrs))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
