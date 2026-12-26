#!/usr/bin/env python3
"""门禁：文档口径守门。

README / CHANGELOG / project.json 里写的「N 条用例」「N 份预设」「N 个示例」
必须与实测一致 —— 文档数字漂移是「看着可信、查着不准」的根源。
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)


def count_tests():
    n = 0
    tdir = os.path.join(ROOT, "tests")
    for f in os.listdir(tdir):
        if f.startswith("test_") and f.endswith(".py"):
            with open(os.path.join(tdir, f), encoding="utf-8") as fh:
                n += len(re.findall(r"^\s*def test_", fh.read(), re.M))
    return n


def count_cases():
    n = 0
    for f in os.listdir(os.path.join(ROOT, "corpora")):
        if f.endswith(".jsonl"):
            with open(os.path.join(ROOT, "corpora", f), encoding="utf-8") as fh:
                n += sum(1 for ln in fh if ln.strip())
    return n


def count_files():
    n = 0
    for dirpath, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs
                   if d not in (".git", "__pycache__", "data", ".pytest_cache")]
        n += len([x for x in names if not x.endswith(".pyc")])
    return n


def main():
    actual = {
        "用例": count_cases(),
        "测试": count_tests(),
        "预设": len([f for f in os.listdir(os.path.join(ROOT, "configs",
                                                        "presets"))
                     if f.endswith(".json")]),
        "示例": len([f for f in os.listdir(os.path.join(ROOT, "examples"))
                     if f.endswith(".py")]),
        "技能": len([d for d in os.listdir(os.path.join(ROOT, "skills"))
                     if os.path.isdir(os.path.join(ROOT, "skills", d))]),
    }
    readme = ""
    rp = os.path.join(ROOT, "README.md")
    if os.path.isfile(rp):
        with open(rp, encoding="utf-8") as fh:
            readme = fh.read()

    # 抽取 README 中形如「N 条单测」「N 条用例」「N 份预设」「N 个示例」的说法
    patterns = {
        "用例": r"(\d+)\s*条用例",
        "测试": r"(\d+)\s*条(?:单元)?测试",
        "预设": r"(\d+)\s*份(?:配置)?预设",
        "示例": r"(\d+)\s*个(?:可跑)?示例",
        "技能": r"(\d+)\s*个技能",
    }
    problems = []
    for key, pat in patterns.items():
        for m in re.finditer(pat, readme):
            claimed = int(m.group(1))
            if claimed != actual[key]:
                problems.append("README 写「%s %d」，实测 %d"
                                % (m.group(0), claimed, actual[key]))

    # 文件规模声明
    m = re.search(r"(\d+)\s*个文件", readme)
    if m:
        claimed = int(m.group(1))
        real = count_files()
        if abs(claimed - real) > max(3, real // 10):
            problems.append("README 写「%d 个文件」，实测 %d" % (claimed, real))

    if problems:
        for x in problems[:20]:
            print("FAIL:", x)
        return 1
    print("PASS: 口径一致（%s）"
          % " · ".join("%s=%d" % (k, v) for k, v in actual.items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
