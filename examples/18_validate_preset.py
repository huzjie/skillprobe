"""校验一份预设是否合法。"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

p = os.path.join(ROOT, "configs", "presets", "release.json")
with open(p, encoding="utf-8") as fh:
    d = json.load(fh)
assert d["name"] == "release"
assert "policy" in d and "min_pass_rate" in d["policy"]
print("18 OK", d["name"], d["policy"])
