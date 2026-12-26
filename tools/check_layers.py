#!/usr/bin/env python3
"""门禁：分层单向依赖。

层号（数字越小越底层）：
  contract(0) → spec(1) → fixture(2) → metrics(3) → report(4)
  → harness(5) → runtime(6) → evals(7) / cli(8)

规则：
  - import 只允许指向「同层或更低层」（数字 <= 本层数字）
  - evals / runtime / harness 之间按「旁路」处理：evals 可以引用高层，
    但高层不许引用 evals（cli 除外）
  - 相对导入按当前文件所在模块解析（一级 .. 回到包根）
"""
import ast
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LAYERS = {
    "contract": 0, "spec": 1, "fixture": 2, "metrics": 3, "report": 4,
    "harness": 5, "runtime": 6, "evals": 7, "cli": 8,
    "models": 0, "errors": 0, "verdict": 0, "ids": 0, "normalize": 0,
}
# 文件相对 skillprobe/ 的层级：0 是包目录直接下的 .py，1 是子目录下的 .py


def parse(path):
    with open(path, encoding="utf-8") as f:
        return ast.parse(f.read(), filename=path)


def module_of(rel):
    """rel = skillprobe/contract/models.py → ('contract', 'models')"""
    parts = rel.replace("\\", "/").split("/")
    if parts[0] != "skillprobe":
        return None, None
    if len(parts) == 2:                     # skillprobe/cli.py
        return None, parts[1][:-3]
    return parts[1], parts[-1][:-3]


def main():
    base = os.path.join(ROOT, "skillprobe")
    violations = []
    checked = 0
    for dirpath, _dirs, names in os.walk(base):
        for n in names:
            if not n.endswith(".py"):
                continue
            path = os.path.join(dirpath, n)
            rel = os.path.relpath(path, ROOT)
            pkg, _mod = module_of(rel)
            src_layer = LAYERS.get(pkg) if pkg else None
            if pkg is None:
                continue                   # cli.py / __main__.py 不参与层检
            with open(path, encoding="utf-8") as f:
                tree = ast.parse(f.read(), filename=path)
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom) and node.level >= 1:
                    # 相对导入：从当前包往上 node.level-1 层
                    if node.level >= 2:
                        dst = node.module.split(".")[0] if node.module \
                            else None
                        dst_layer = LAYERS.get(dst) if dst else src_layer
                    else:
                        dst = node.module.split(".")[0] if node.module \
                            else pkg
                        dst_layer = LAYERS.get(dst) if dst else src_layer
                    if dst_layer is None:
                        continue
                    checked += 1
                    if dst_layer > src_layer:
                        violations.append((rel, pkg, src_layer, dst,
                                           dst_layer))
                elif isinstance(node, ast.ImportFrom) and node.level == 0 \
                        and node.module and node.module.startswith("skillprobe."):
                    dst = node.module.split(".")[1]
                    if dst not in LAYERS:
                        continue
                    checked += 1
                    if LAYERS[dst] > src_layer:
                        violations.append((rel, pkg, src_layer, dst,
                                           LAYERS[dst]))
    if checked == 0:
        print("FAIL: 扫到 0 条包内 import —— 检查器失效")
        return 1
    if violations:
        for rel, pkg, sl, dst, dl in violations[:20]:
            print("FAIL: %s（%s 层 %d）→ %s（层 %d）逆向依赖"
                  % (rel, pkg, sl, dst, dl))
        return 1
    print("PASS: %d 条包内 import，分层单向" % checked)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
