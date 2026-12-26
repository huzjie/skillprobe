# 贡献指南

欢迎提 PR。这个项目有两条**不可退让**的底线：

1. **零第三方依赖** —— `tools/check_deps.py` 扫 AST，出现任何非标准库 `import` 即 FAIL。
2. **分层单向依赖** —— `contract(0) → spec(1) → fixture(2) → metrics(3) → report(4)
   → harness(5) → runtime(6) → evals(7) / cli(8)`，`tools/check_layers.py` 强制。

## 开发环境

```bash
git clone https://github.com/huzjie/skillprobe && cd skillprobe
python -m unittest discover -s tests -q     # 150 条单测
python -m skillprobe doctor                 # 5 组 41 项自检
python scripts/verify_all.py               # 一键验收
```

无需 `pip install`。

## 提交前必须跑

```bash
python scripts/verify_all.py
```

它会依次跑：单元测试 → doctor → 8 道门禁 → 门禁模拟 → 41 个示例，末尾打印 `ALL PASS`。

## 改动约定

- **数字口径**：README / CHANGELOG / `project.json` 里写的「N 条用例 / N 条测试 / N 份预设 /
  N 个示例」必须与实测一致，`tools/check_claims.py` 会校验。改数字前先重新统计。
- **新增规则类型**：在 `metrics/rules.py` 的 `RULE_KINDS` 注册，并在
  `spec/validate.py` 的校验分支里放行；否则 schema 校验会判非法。
- **新增自检项**：写 `evals/g_*.py`，用 `@group("名字")` 装饰，必须带 `__sp_group__`，
  否则注册表扫不到 → `run_doctor` 直接 `ok=False`。
- **新增 ADR**：放到 `docs/adr/NNNN-标题.md`，必须含 `## 决定` 段（`check_docs.py` 检查），
  并在 `docs/README.md` 索引里补一行。
- **改动路由权重**：先跑 `corpora` 里的 101 条用例，确认 98/98 正例 + 3/3 负向仍然全过。

## 提交信息

用语义化前缀：`feat:` / `fix:` / `docs:` / `test:` / `chore:` / `refactor:`。
示例：`fix: _overlap 去重后不足 2 命中不计分`。
