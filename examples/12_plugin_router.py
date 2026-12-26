#!/usr/bin/env python3
"""12 插件路由：用外部脚本替换内置路由（对接真实模型/人工标注）。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
plugin_dir = os.path.join(ROOT, "examples", "_plugins")
os.makedirs(plugin_dir, exist_ok=True)
plugin_path = os.path.join(plugin_dir, "always_first.py")

with open(plugin_path, "w", encoding="utf-8") as f:
    f.write('''"""示例插件：永远选名字字典序最小的技能（用于验证插件机制）。"""


def route(query, skills):
    if not skills:
        return {"skill": "", "score": 0.0, "reason": ["no skills"]}
    pick = sorted(skills, key=lambda s: s.name)[0]
    return {"skill": pick.name, "score": 1.0,
            "reason": ["plugin:alphabetical"], "candidates": [pick.name]}
''')

from skillprobe.fixture.route import load_plugin, route_plugin  # noqa: E402
from skillprobe.spec.loader import load_cases_file, load_skills_dir  # noqa: E402
from skillprobe.harness.runner import run_suite  # noqa: E402

skills = load_skills_dir(os.path.join(ROOT, "skills"))
cases = load_cases_file(os.path.join(ROOT, "corpora", "cases.jsonl"))
fn = load_plugin(plugin_path)
res = route_plugin(fn, "任意查询", skills)
print("插件选出：%s（%s）" % (res.skill, res.reason))
assert res.skill == sorted(s.name for s in skills)[0]

# 插件路由跑评测：必然大面积失败（因为不是真路由）—— 但机制通了
run = run_suite(skills, cases[:3], router=fn)
print("插件路由通过率：%.0f%%" % (run.summary.pass_rate * 100))
assert run.summary.total == 3
print("12 OK：插件路由机制可用")
