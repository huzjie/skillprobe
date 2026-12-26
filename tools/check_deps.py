#!/usr/bin/env python3
"""门禁：零第三方依赖（stdlib only）。

扫描 skillprobe/ 与 tools/ 下所有 import，白名单 = sys.stdlib_module_names
+ 本包 skillprobe。扫到 0 个 import 必须 FAIL（沉默失效的检查器比没有更糟）。
"""
import ast
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

STDLIB = set(sys.stdlib_module_names)
LOCAL = {"skillprobe"}


def scan(path):
    out = []
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                out.append(a.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            if node.level == 0 and node.module:
                out.append(node.module.split(".")[0])
    return out


def main():
    files = []
    for base in ("skillprobe", "tools"):
        for dirpath, _dirs, names in os.walk(os.path.join(ROOT, base)):
            for n in names:
                if n.endswith(".py"):
                    files.append(os.path.join(dirpath, n))
    files.sort()
    bad = []
    total = 0
    for p in files:
        mods = scan(p)
        total += len(mods)
        for m in mods:
            if m not in STDLIB and m not in LOCAL:
                bad.append((os.path.relpath(p, ROOT), m))
    if total == 0:
        print("FAIL: 扫到 0 条 import —— 检查器失效")
        return 1
    if bad:
        for f, m in bad:
            print("FAIL: %s 引入第三方模块 %s" % (f, m))
        return 1
    print("PASS: %d 个文件 %d 条 import，全部标准库/本地" % (len(files), total))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
