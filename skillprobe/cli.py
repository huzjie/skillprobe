"""CLI 入口：python -m skillprobe <command>。

子命令：
  validate  只做结构校验
  run       跑一次评测（可对比基线、记录账本、出报告）
  gate      跑门禁（等价 run --gate，退出码 1 表示 reject）
  baseline  把当前结果存成基线
  journal   账本查看 / 校验
  doctor    自检套件
  serve     起只读看板
  list      列出配置文件 / 用例 / 规则

退出码：0 成功；1 失败（校验/评测/门禁 reject）；2 用法错误。
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any, Dict, List, Optional, Sequence

from . import __version__
from .contract.models import EvalCase, Rule, Skill
from .contract.errors import ProbeError
from .evals.registry import run_doctor
from .harness.baseline import BaselineStore, baseline_from_summary
from .harness.runner import run_suite
from .metrics.aggregate import aggregate
from .metrics.regression import diff_baseline
from .report.gate import GatePolicy, decide_gate
from .report.render_json import render_json
from .report.render_md import render_markdown
from .report.render_text import render_text
from .runtime.exporters import export_report
from .runtime.gateway import run_gate
from .runtime.journal import Journal
from .spec.loader import (
    load_baseline_file, load_cases_file, load_rules_file, load_skills_dir,
    write_json,
)
from .spec.validate import validate_all

PRESETS_DIR = "configs/presets"


# ---------------------------------------------------------------------------
# 公共加载
# ---------------------------------------------------------------------------

def _common_parent() -> argparse.ArgumentParser:
    """全局选项：写在子命令前后都认（parents=[common] + SUPPRESS）。"""
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("--json", action="store_true", default=argparse.SUPPRESS,
                   help="输出 JSON")
    p.add_argument("--skills", default=argparse.SUPPRESS,
                   help="技能目录（含 SKILL.md）")
    p.add_argument("--cases", default=argparse.SUPPRESS,
                   help="用例文件 .json/.jsonl")
    p.add_argument("--rules", default=argparse.SUPPRESS,
                   help="规则文件 .json")
    p.add_argument("--preset", default=argparse.SUPPRESS,
                   help="配置预设名（configs/presets/*.json）")
    p.add_argument("--quiet", action="store_true", default=argparse.SUPPRESS)
    return p


def _arg(args: argparse.Namespace, name: str, default: Any = None) -> Any:
    return getattr(args, name, default)


def _load_preset(name: str, root: str = "") -> Dict[str, Any]:
    base = os.path.join(root, PRESETS_DIR) if root else PRESETS_DIR
    cands = [os.path.join(base, name + ".json"),
             os.path.join(base, name),
             os.path.join("configs", name + ".json")]
    for p in cands:
        if os.path.isfile(p):
            with open(p, encoding="utf-8") as f:
                return json.load(f)
    raise ProbeError("找不到预设：%s" % name, code="SP-CONFIG-ERROR")


def _resolve_inputs(args: argparse.Namespace) -> Dict[str, Any]:
    """按 「显式参数 > 预设 > 默认」 的优先级解析输入。"""
    cfg: Dict[str, Any] = {}
    preset = _arg(args, "preset")
    if preset:
        cfg = _load_preset(preset)
    skills_dir = _arg(args, "skills") or cfg.get("skills") or "skills"
    cases_path = _arg(args, "cases") or cfg.get("cases") or ""
    rules_path = _arg(args, "rules") or cfg.get("rules") or ""
    out: Dict[str, Any] = {
        "skills_dir": skills_dir, "cases": cases_path,
        "rules": rules_path,
        "policy": GatePolicy.from_dict(cfg.get("policy") or {}),
        "baseline": cfg.get("baseline"),
        "journal": cfg.get("journal") or "data/journal.jsonl",
        "out": cfg.get("out") or "data/out",
        "label": cfg.get("label") or "baseline",
    }
    return out


def _load_all(inp: Dict[str, Any]) -> tuple:
    skills: List[Skill] = []
    if os.path.isdir(inp["skills_dir"]):
        skills = load_skills_dir(inp["skills_dir"])
    cases: List[EvalCase] = []
    if inp["cases"] and os.path.isfile(inp["cases"]):
        cases = load_cases_file(inp["cases"])
    rules: List[Rule] = []
    if inp["rules"] and os.path.isfile(inp["rules"]):
        rules = load_rules_file(inp["rules"])
    return skills, cases, rules


# ---------------------------------------------------------------------------
# 子命令
# ---------------------------------------------------------------------------

def cmd_validate(args: argparse.Namespace) -> int:
    skills, cases, rules = _load_all(_resolve_inputs(args))
    rep = validate_all(skills, cases, rules)
    if _arg(args, "json"):
        print(json.dumps(rep.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(rep.format_text())
        print("技能 %d · 用例 %d · 规则 %d" % (len(skills), len(cases),
                                               len(rules)))
    return 0 if rep.ok else 1


def cmd_run(args: argparse.Namespace) -> int:
    inp = _resolve_inputs(args)
    skills, cases, rules = _load_all(inp)
    baseline = None
    if _arg(args, "baseline") or inp.get("baseline"):
        bpath = _arg(args, "baseline") or inp["baseline"]
        if bpath and os.path.isfile(bpath):
            baseline = load_baseline_file(bpath)
    use_gate = bool(_arg(args, "gate"))
    if use_gate:
        journal = None
        if not _arg(args, "no_journal"):
            journal = Journal(_arg(args, "journal") or inp["journal"])
        outcome = run_gate(
            skills, cases, rules,
            policy=inp["policy"], baseline=baseline, journal=journal,
            router=_resolve_router(args),
        )
        _emit(outcome, args, inp)
        return 0 if outcome.gate.accepted else 1
    # 非门禁：只跑 + 打印
    run = run_suite(skills, cases, rules, router=_resolve_router(args))
    _print_summary(run.summary, args, run.corpus_digest)
    return 0


def cmd_gate(args: argparse.Namespace) -> int:
    # gate 等价于 run --gate
    setattr(args, "gate", True)
    return cmd_run(args)


def cmd_baseline(args: argparse.Namespace) -> int:
    inp = _resolve_inputs(args)
    if not (inp.get("cases") or "").strip():
        # 没给用例时默认用仓库标准语料（否则 0 用例基线，通过率 0）
        inp["cases"] = "corpora/cases.jsonl"
    skills, cases, rules = _load_all(inp)
    run = run_suite(skills, cases, rules)
    label = _arg(args, "label") or inp["label"]
    b = baseline_from_summary(run.summary, run.summary.cases, label=label,
                              skills=skills)
    store = BaselineStore(_arg(args, "store") or "baselines")
    path = store.put(b)
    if _arg(args, "json"):
        print(json.dumps({"ok": True, "path": path, "label": label,
                          "pass_rate": round(run.summary.pass_rate, 4)},
                         ensure_ascii=False))
    else:
        print("基线已保存：%s（label=%s，通过率 %.1f%%）"
              % (path, label, run.summary.pass_rate * 100))
    return 0


def cmd_journal(args: argparse.Namespace) -> int:
    journal = Journal(_arg(args, "journal") or "data/journal.jsonl")
    if _arg(args, "verify"):
        rep = journal.verify()
        if _arg(args, "json"):
            print(json.dumps(rep, ensure_ascii=False))
        else:
            print("账本校验：%s（%d 条）"
                  % ("OK" if rep["ok"] else "FAIL", rep.get("count", 0)))
            if not rep["ok"]:
                print("  首个异常：%s" % rep.get("reason"))
        return 0 if rep["ok"] else 1
    rows = journal.entries()
    if _arg(args, "json"):
        print(json.dumps([e.to_dict() for e in rows], ensure_ascii=False,
                         indent=2))
    else:
        for e in rows:
            print("#%d %s %s %s digest=%s"
                  % (e.seq, e.ts, e.kind, e.verdict, e.digest[:12]))
        print("共 %d 条" % len(rows))
    return 0


def cmd_doctor(args: argparse.Namespace) -> int:
    rep = run_doctor()
    if _arg(args, "json"):
        print(json.dumps(rep, ensure_ascii=False, indent=2))
    else:
        print("doctor：%s（%d 组 / %d 项检查）"
              % ("OK" if rep["ok"] else "FAIL", rep["groups"],
                 rep.get("total", 0)))
        for r in rep["results"]:
            if not r["ok"]:
                print("  ✗ %s — %s" % (r["name"], r.get("detail", "")))
    return 0 if rep["ok"] else 1


def cmd_serve(args: argparse.Namespace) -> int:
    from .harness.web import serve_report
    path = _arg(args, "report") or "data/out/report.json"
    if not os.path.isfile(path):
        print("报告不存在：%s" % path)
        return 1
    with open(path, encoding="utf-8") as f:
        rep = json.load(f)
    serve_report(rep, host=_arg(args, "host") or "127.0.0.1",
                 port=int(_arg(args, "port") or 8765))
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    data: Dict[str, Any] = {
        "presets": sorted(os.path.splitext(f)[0]
                          for f in os.listdir(PRESETS_DIR)
                          if f.endswith(".json"))
        if os.path.isdir(PRESETS_DIR) else [],
        "baselines": BaselineStore("baselines").list(),
    }
    if _arg(args, "json"):
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        for k, v in data.items():
            print("%s: %s" % (k, ", ".join(v) or "(空)"))
    return 0


# ---------------------------------------------------------------------------
# 输出辅助
# ---------------------------------------------------------------------------

def _emit(outcome: Any, args: argparse.Namespace, inp: Dict[str, Any]) -> None:
    if _arg(args, "json"):
        print(json.dumps(outcome.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(render_text(outcome.run.summary, outcome.run.summary.cases))
        for r in outcome.gate.reasons:
            print("  ⚠ %s" % r)
        print("门禁：%s" % ("放行" if outcome.gate.accepted else "拦截"))
    if _arg(args, "out") or (not _arg(args, "no_write")):
        out_dir = _arg(args, "out") or inp.get("out") or "data/out"
        export_report(outcome, out_dir)


def _print_summary(summary: Any, args: argparse.Namespace,
                   digest: str = "") -> None:
    if _arg(args, "json"):
        print(render_json(summary, summary.cases,
                          {"corpus_digest": digest}))
    else:
        print(render_text(summary, summary.cases))


def _resolve_router(args: argparse.Namespace) -> Any:
    path = _arg(args, "router")
    if not path:
        return None
    from .fixture.route import load_plugin
    return load_plugin(path)


# ---------------------------------------------------------------------------
# 主解析器
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    common = _common_parent()
    ap = argparse.ArgumentParser(
        prog="skillprobe",
        description="Agent Skill 回归评估与发布门禁引擎")
    ap.add_argument("--version", action="version",
                    version="skillprobe %s" % __version__)
    sub = ap.add_subparsers(dest="cmd")

    p = sub.add_parser("validate", parents=[common], help="只做结构校验")
    p.set_defaults(func=cmd_validate)

    p = sub.add_parser("run", parents=[common], help="跑一次评测")
    p.add_argument("--gate", action="store_true", default=False)
    p.add_argument("--baseline", default=None)
    p.add_argument("--journal", default=None)
    p.add_argument("--no-journal", action="store_true", default=False)
    p.add_argument("--out", default=None)
    p.add_argument("--no-write", action="store_true", default=False)
    p.add_argument("--router", default=None)
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("gate", parents=[common], help="跑发布门禁")
    p.add_argument("--baseline", default=None)
    p.add_argument("--journal", default=None)
    p.add_argument("--no-journal", action="store_true", default=False)
    p.add_argument("--out", default=None)
    p.add_argument("--no-write", action="store_true", default=False)
    p.add_argument("--router", default=None)
    p.set_defaults(func=cmd_gate)

    p = sub.add_parser("baseline", parents=[common], help="保存基线")
    p.add_argument("--label", default=None)
    p.add_argument("--store", default=None)
    p.set_defaults(func=cmd_baseline)

    p = sub.add_parser("journal", parents=[common], help="账本查看/校验")
    p.add_argument("--journal", default=None)
    p.add_argument("--verify", action="store_true", default=False)
    p.set_defaults(func=cmd_journal)

    p = sub.add_parser("doctor", parents=[common], help="自检套件")
    p.set_defaults(func=cmd_doctor)

    p = sub.add_parser("serve", parents=[common], help="只读看板")
    p.add_argument("--report", default=None)
    p.add_argument("--host", default=None)
    p.add_argument("--port", default=None)
    p.set_defaults(func=cmd_serve)

    p = sub.add_parser("list", parents=[common], help="列出预设/基线")
    p.set_defaults(func=cmd_list)

    return ap


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = build_parser()
    args = ap.parse_args(list(argv) if argv is not None else None)
    if not getattr(args, "cmd", None):
        ap.print_help()
        return 2
    try:
        return int(args.func(args) or 0)
    except ProbeError as exc:
        print("错误 [%s] %s" % (exc.code, exc.message), file=sys.stderr)
        if exc.detail:
            print("  详情：%s" % exc.detail, file=sys.stderr)
        return 1
    except FileNotFoundError as exc:
        print("错误：找不到文件 %s" % exc, file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
