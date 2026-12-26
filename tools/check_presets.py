#!/usr/bin/env python3
"""门禁：配置预设可用性 + 规则文件合法性。"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from skillprobe.contract.models import Rule  # noqa: E402
from skillprobe.report.gate import GatePolicy  # noqa: E402
from skillprobe.spec.validate import validate_rule  # noqa: E402


def main():
    presets_dir = os.path.join(ROOT, "configs", "presets")
    files = sorted(f for f in os.listdir(presets_dir) if f.endswith(".json"))
    if not files:
        print("FAIL: 没有任何预设")
        return 1
    problems = []
    for f in files:
        p = os.path.join(presets_dir, f)
        try:
            with open(p, encoding="utf-8") as fh:
                d = json.load(fh)
        except json.JSONDecodeError as exc:
            problems.append("%s: JSON 解析失败 %s" % (f, exc))
            continue
        for key in ("name", "skills", "policy"):
            if key not in d:
                problems.append("%s: 缺字段 %s" % (f, key))
        pol = GatePolicy.from_dict(d.get("policy") or {})
        if not 0.0 <= pol.min_pass_rate <= 1.0:
            problems.append("%s: min_pass_rate 越界 %r"
                            % (f, pol.min_pass_rate))
        if d.get("rules"):
            rp = os.path.join(ROOT, d["rules"])
            if not os.path.isfile(rp):
                problems.append("%s: rules 文件不存在 %s" % (f, d["rules"]))
            else:
                with open(rp, encoding="utf-8") as fh:
                    rules = json.load(fh)
                for i, row in enumerate(rules):
                    r = Rule(id=str(row.get("id") or "r%d" % i),
                             kind=str(row.get("kind") or ""),
                             value=row.get("value"),
                             severity=str(row.get("severity") or "fail"),
                             scope=str(row.get("scope") or "response"))
                    rep = validate_rule(r)
                    if not rep.ok:
                        problems.append("%s: 规则 %s 非法（%s）"
                                        % (f, r.id, rep.errors[0].message))
    if problems:
        for x in problems:
            print("FAIL:", x)
        return 1
    print("PASS: %d 份预设全部合法" % len(files))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
