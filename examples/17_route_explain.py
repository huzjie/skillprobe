"""看一条查询的词元与每个通道的贡献。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from skillprobe.spec.loader import load_skills_dir
from skillprobe.fixture.route import build_index, _score_one, _tok_set

skills = load_skills_dir(os.path.join(ROOT, "skills"))
idx = build_index(skills)

query = "写一份 OpenAPI 3.1 片段"
qt = _tok_set(query)
print("query:", query)
print("tokens:", list(qt))
rows = []
for s in skills:
    sc, rs = _score_one(query, qt, s, idx[s.name])
    if sc > 0:
        rows.append((sc, s.name, rs))
for sc, name, rs in sorted(rows, reverse=True)[:5]:
    print("%.3f %-18s %s" % (sc, name, "; ".join(rs)))
