# skillprobe 文档索引

## 架构决策记录（ADR）

| 编号 | 决定 |
|---|---|
| [0001](adr/0001-layer-architecture.md) | 分层单向依赖（contract 零 I/O） |
| [0002](adr/0002-four-value-verdict.md) | 四值裁决 PASS / WARN / FAIL / ERROR |
| [0003](adr/0003-deterministic-routing.md) | 路由必须确定性 |
| [0004](adr/0004-overlap-not-hit-count.md) | 覆盖度用 overlap 而不是命中数 |
| [0005](adr/0005-anchor-and-threshold.md) | anchor 倍率 + 最低分阈值（无信号拒答） |
| [0006](adr/0006-hash-chain-journal.md) | 哈希链账本 |
| [0007](adr/0007-zero-dependency.md) | 零第三方依赖 |
| [0008](adr/0008-frontmatter-parser.md) | frontmatter 递归下降解析 |
| [0009](adr/0009-registry-discovery.md) | 自检组按目录扫描发现 |
| [0010](adr/0010-baseline-regression.md) | 回归对比四类差异分开记 |
| [0011](adr/0011-fact-model.md) | 规则看「事实」而不是看原始文本 |
| [0012](adr/0012-plugin-router.md) | 路由可插拔 |
| [0013](adr/0013-idf-discount-for-cheap-tokens.md) | 廉价词元必须按 IDF 折价 |
| [0014](adr/0014-whole-keyword-match.md) | 关键词整词命中额外加分 |
| [0015](adr/0015-category-channel-weight.md) | category 只认整词、权重压到 0.18 |
| [0016](adr/0016-anchor-diminishing-returns.md) | anchor 倍率收益递减 |
| [0017](adr/0017-negative-corpus-covers-all-skills.md) | 负向用例 forbidden 覆盖全部技能 |
| [0018](adr/0018-corpus-as-regression-suite.md) | 语料即回归集，不是示例数据 |
| [0019](adr/0019-claims-gate-actual-numbers.md) | 口径门禁：文档数字必须与实测一致 |
| [0020](adr/0020-verify-all-single-entry.md) | 一键验收脚本作为唯一入口 |
| [0021](adr/0021-report-three-renderers.md) | 报告三渲染共用同一份摘要对象 |
| [0022](adr/0022-web-dashboard-readonly.md) | 看板只读、无 POST、全字段转义 |
| [0023](adr/0023-journal-append-only-verify.md) | 账本只追加，校验靠逐条重算 |
| [0024](adr/0024-three-new-skills-expansion.md) | 技能扩到 26 个的扩法 |

## 指南（guides）

| 文件 | 讲什么 |
|---|---|
| [01-quickstart.md](guides/01-quickstart.md) | 五分钟跑通一次评测 |
| [02-writing-cases.md](guides/02-writing-cases.md) | 用例怎么写才有效（含负向） |
| [03-writing-rules.md](guides/03-writing-rules.md) | 12 种断言 kind 的用法 |
| [04-baseline-and-gate.md](guides/04-baseline-and-gate.md) | 基线、回归与门禁三件套 |
| [05-routing-weights.md](guides/05-routing-weights.md) | 路由打分公式怎么调 |
| [06-config-presets.md](guides/06-config-presets.md) | 6 份配置预设怎么选 |
| [07-journal-and-audit.md](guides/07-journal-and-audit.md) | 哈希链账本：怎么读、怎么验 |
| [08-custom-router-plugin.md](guides/08-custom-router-plugin.md) | 写一个自定义路由插件 |
| [09-negative-cases.md](guides/09-negative-cases.md) | 负向用例怎么写才有效 |
| [10-troubleshooting.md](guides/10-troubleshooting.md) | 常见问题与排查顺序 |

## 配方（recipes）

| 文件 | 场景 |
|---|---|
| [01-add-a-skill.md](recipes/01-add-a-skill.md) | 新增一个技能并让它能被路由到 |
| [02-add-a-rule.md](recipes/02-add-a-rule.md) | 新增一条断言规则 |
| [03-github-action.md](recipes/03-github-action.md) | 接进 GitHub Actions 当 PR 门禁 |
| [04-debug-a-failure.md](recipes/04-debug-a-failure.md) | 用例挂了怎么定位 |
| [05-ship-a-new-version.md](recipes/05-ship-a-new-version.md) | 技能发新版前的检查清单 |
| [06-add-a-preset.md](recipes/06-add-a-preset.md) | 新增一份配置预设 |
| [07-add-a-skill-and-cases.md](recipes/07-add-a-skill-and-cases.md) | 新增技能并写 3 条路由用例 |
| [08-ci-gate.md](recipes/08-ci-gate.md) | 把门禁接进 CI |
| [09-migrate-rule-set.md](recipes/09-migrate-rule-set.md) | 规则集迁移：从旧版本升到新版本 |
| [10-export-and-archive.md](recipes/10-export-and-archive.md) | 导出报告并归档 |

## 更多

- [skills/](skills/) — 26 个技能说明页（含按分类索引 `_cat_*.md`）
- [rules/](rules/) — 规则集说明页
- [stats/](stats/) — 语料统计
- [api/](api/) — API 参考
- [facts/](facts/) — 事实表
- [presets/](presets/) — 6 份预设说明
- [changelog/](changelog/) — 版本变更日志
- [faq/](faq/) — 50 条常见问题
- [runbook/](runbook/) — 运维手册
- [zh/](zh/) — 中文手册
