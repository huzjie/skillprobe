# skillprobe

**Agent Skill 回归评估与发布门禁引擎** —— 把「技能路由」从感觉变成可复算的数字。

> 热点背景：Skill 已经成了 Agent 能力的标准交付格式（`SKILL.md` + frontmatter + 正文），但整个生态缺一个东西——**发布前没人给 Skill 做回归**。改一行 `description`，路由就可能全错；加一个技能，别的技能会被抢活。Claude Code 新出的 `/eval-builder` 思路是对的：把历史提交当测试集，验证「规则改了，行为有没有变坏」。skillprobe 把这套思路做成第三方可用的离线评估引擎：**读你的 `SKILL.md`，跑你的用例集，给出可复算的裁决，进哈希链账本，带基线回归门禁。**

```
skills/*/SKILL.md ──┐
corpora/cases.jsonl ─┼─→ route ─→ rules ─→ aggregate ─→ diff ─→ gate ─→ 报告(md/json/txt) + 账本
corpora/rules-*.json ┘
```

## 为什么需要它（技术篇）

**问题不是「技能能不能跑」，而是「技能会不会被选错」。**

一个 Agent 挂了几十个技能，用户说「帮我看看这条 SQL 为什么慢」，如果 `sql-optimize` 的 `description` 写得不够准，路由会把它分给 `data-clean`，或者干脆拒答。这种错误不会抛异常、不会有日志，只会在用户那里“答非所问”——**它是最难发现、也最容易在迭代里悄悄变坏的一类 bug**。

skillprobe 用三件事把这类 bug 变成可测量的问题：

### 1. 确定性路由：把「理解意图」变成可复算的分数

```
score(skill, query) = 0.55 × desc_overlap + 0.12 × tag_overlap + anchor_bonus
```

- **词元重叠要先去重**：同一词命中 3 次不算 3 分——`_overlap()` 要求去重后 **≥2 个命中**才计分，否则「今天天气」这种 query 会因为共享一个「天」字被任何技能捞走。
- **anchor 倍率**：技能的 `triggers` 里写了显式锚点词，命中即乘倍率，权重高于 `description` 的自然扩散。
- **最低分阈值 `MIN_SCORE = 0.10`**：低于它直接拒答（返回 `None`）。**拒答是正确行为**，不是失败——宁可不答，不要答错。
- **负向用例 ≥ 3 才判 `ROUTE-FORBIDDEN`**：少于 3 个命中的「疑似误选」不判错，避免把噪声当回归。

```python
# skillprobe/fixture/route.py 核心（节选）
def _overlap(query_tokens, skill_tokens):
    hit = query_tokens & skill_tokens
    return len(hit) / max(1, len(query_tokens)) if len(hit) >= 2 else 0.0
```

### 2. 四值裁决 + 基线回归：只拦「真的坏了」

```python
class Verdict(StrEnum):
    PASS = "PASS"; WARN = "WARN"; FAIL = "FAIL"; ERROR = "ERROR"
# 排序：ERROR > FAIL > WARN > PASS
def is_blocking(v): return v in (Verdict.FAIL, Verdict.ERROR)
```

`WARN` 是**故意不拦的**——响应短了一点、行数多了一点，是提醒不是错误。只有 `FAIL` 和 `ERROR` 才阻断发布。这和 CI 的经验一致：**门禁拦得越少，人越愿意遵守；什么都拦，最后所有人都 `|| true`。**

基线 diff 回答的是「**这次比上次差了吗**」而不是「这次绝对分多少」：

```python
diff = RegressionDiff.compare(baseline, summary)
# new_failures / fixed / score_delta / verdict_changed
if diff.new_failures and policy.allow_new_failures is False:
    return GateResult.reject("出现新失败: " + ", ".join(diff.new_failures))
```

### 3. 哈希链账本：改一条，全链断

```
entry_hash = sha256(f"{seq}|{ts}|{kind}|{subject}|{digest}|{verdict}|{prev_hash}")
GENESIS = "0" * 64
```

```python
# runtime/journal.py
def verify_journal(entries):
    prev = GENESIS
    for i, e in enumerate(entries):
        if e.prev_hash != prev:
            return False, i, "prev_hash 断链"
        if e.entry_hash != _recompute(e):
            return False, i, "entry_hash 被改"
        prev = e.entry_hash
    return True, -1, "ok"
```

每次评估追加一条，`verify_journal()` 逐条重算。**审计是免费的副产品**：谁在哪次评估里把哪条用例从 PASS 变成了 FAIL，账本里躺着。

## 干货块（可直接复制）

### 提示词 / 用例模板：给一个技能写 3 条路由用例

```yaml
# corpora/cases.jsonl 的一行（JSON 单行）
{
  "id": "c001",
  "query": "这条 SQL 太慢了，怎么优化",
  "expected": "sql-optimize",
  "forbidden": ["data-clean", "api-design"],
  "tag": "routing",
  "difficulty": "easy"
}
```

> 三条黄金用例：**easy**（关键词直中）/ **hard**（近义改写，测试 description 覆盖）/ **negative**（`expected: null` + `forbidden` 全列，测试拒答能力）。

### 配置片段：接进 pre-commit 的 smoke 门禁

```bash
# .git/hooks/pre-commit
python -m skillprobe gate --preset smoke --strict
```

```json
// configs/presets/smoke.json（节选）
{ "name": "smoke", "policy": { "min_pass_rate": 0.8, "allow_new_failures": false } }
```

### 架构决策：为什么零第三方依赖

`checks_deps.py`（AST 扫 `import`，非标准库条目 > 0 即 FAIL）守住了这条线。收益：
- 任何 `pip` 环境都能跑，CI 不装依赖 = 快；
- 供应链风险为零（Agent 工具链本身是攻击面，`R-004` 那条「响应不能泄凭据」的规则就是给审计留的）；
- YAML frontmatter 里出现 `dict` 列表项（`triggers: [{type: string}]`）时，PyYAML 的 `yaml.safe_load` 会把 `type` 当关键字——**自己写递归下降解析器反而更可靠**（见 `docs/adr/0008`）。

### 踩坑与解法：`normalize_text` 把多行压成一行

```python
# 错：' '.join(text.split()) 会把 \n 也折叠掉 → min_lines 断言恒假
# 对：逐行折叠，保留换行
def normalize_text(text):
    return "\n".join(" ".join(ln.split()) for ln in text.splitlines()).strip()
```

## 规模与验收

- **26 个技能资产**（`skills/*/SKILL.md`，可替换为自己的）
- **101 条用例**（89 正例 + 3 负向）
- **150 条单元测试** · **41 个可跑示例** · **6 份配置预设** · **3 份 JSON Schema**
- **12 篇 ADR** · **5 篇 guides** · **5 篇 recipes**
- **8 道门禁**：依赖 / 分层 / 预设 / schema / 语料 / 口径 / 文档 / 健康检查
- **本地看板**：`python -m skillprobe serve --port 8080`（只读 HTTP，无 POST）
- **全仓 439 个文件**，纯标准库零第三方依赖

```bash
# 一键验收（单测 → doctor → 8 道门禁 → 门禁模拟 → 41 个示例）
python scripts/verify_all.py

# 跑一遍评估并出报告
python -m skillprobe run --preset release

# 发布前门禁（带基线 diff）
python -m skillprobe gate --preset release --baseline baselines/v1.json --strict

# 校验账本没有被改过
python -m skillprobe journal --verify
```

## 命令一览

| 子命令 | 作用 |
|---|---|
| `validate` | 校验技能 / 用例 / 规则 / 预设的结构 |
| `run` | 跑用例集：路由 → 规则 → 聚合 → 报告 |
| `gate` | 按预设策略 + 基线做门禁裁决（退出码 0/1/2） |
| `baseline` | 生成 / 对比基线快照 |
| `journal` | 追加 / 校验哈希链账本 |
| `doctor` | 自检：5 组 41 项检查 |
| `serve` | 起本地只读看板 |
| `list` | 列技能 / 用例 / 预设 |

## 目录结构

```
skillprobe/
├── skillprobe/            # 引擎（分层单向依赖：contract→spec→fixture→metrics→report→harness→runtime→evals→cli）
├── skills/                # 技能资产（各含 SKILL.md）
├── corpora/               # 用例集 + 规则集
├── configs/presets/       # 6 份配置预设
├── schemas/               # 3 份 JSON Schema
├── examples/              # 41 个可跑示例
├── tests/                 # 150 条单测
├── tools/                 # 8 道门禁
├── baselines/             # 基线快照
├── docs/                  # ADR / guides / recipes
├── deploy/                # Docker / Compose / K8s / Helm / systemd / nginx
├── .github/workflows/     # CI / lint / release
└── scripts/verify_all.py  # 一键验收
```

## 许可

MIT
