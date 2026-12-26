#!/usr/bin/env python3
"""11 结构校验：抓「expected 指向不存在的技能」「id 重复」「未知 kind」。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skillprobe.contract.models import EvalCase, Rule, Skill  # noqa: E402
from skillprobe.spec.validate import validate_all  # noqa: E402

skills = [Skill(name="pdf-extract", description="提取 PDF 文本",
                triggers=("提取 pdf",), keywords=("pdf",))]
ok = validate_all(skills, [EvalCase(id="c1", query="提取 PDF 文本",
                                    expected="pdf-extract")],
                  [Rule(id="r1", kind="must_contain", value="x")])
print("正常集：ok=%s" % ok.ok)
assert ok.ok

bad = validate_all(
    skills,
    [EvalCase(id="c1", query="q", expected="ghost-skill"),
     EvalCase(id="c1", query="q2", expected="pdf-extract")],
    [Rule(id="r1", kind="no_such_kind", value="x"),
     Rule(id="r1", kind="regex", value="[unclosed")],
)
print("异常集：%d 个错误" % len(bad.errors))
for e in bad.errors:
    print("  - %s.%s %s" % (e.where, e.field, e.message))
msgs = " ".join(e.message for e in bad.errors)
assert "未注册技能" in msgs and "id 重复" in msgs
assert "未知 kind" in msgs and "正则非法" in msgs
assert not bad.ok
print("11 OK：校验器抓住了 4 类结构性错误")
