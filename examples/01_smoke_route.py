#!/usr/bin/env python3
"""01 冒烟：加载 7 个技能样例，跑「路由命中」这一件事。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skillprobe.spec.loader import load_skills_dir  # noqa: E402
from skillprobe.fixture.route import route_fixture  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
skills = load_skills_dir(os.path.join(ROOT, "skills"))
print("技能数：%d" % len(skills))

cases = [
    ("帮我提取这个 PDF 里的文本", "pdf-extract"),
    ("这条 SQL 为什么慢", "sql-optimize"),
    ("对代码库做安全审计", "security-audit"),
    ("翻译这段话到英文", "translate"),
    ("清洗这份 CSV 数据", "data-clean"),
    ("设计一个 REST API", "api-design"),
    ("生成发布说明", "release-notes"),
]
ok = 0
for query, want in cases:
    r = route_fixture(query, skills)
    hit = r.skill == want
    ok += hit
    print("%s %-40s → %-14s (%.2f) %s"
          % ("✓" if hit else "✗", query, r.skill or "(空)", r.score,
             r.reason[:2]))
assert ok == len(cases), "路由冒烟未全过"
print("01 OK：%d/%d 命中" % (ok, len(cases)))
