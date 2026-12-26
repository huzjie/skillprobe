# skillprobe 中文手册

> 本文是 README 的中文精简版，面向「想快速搞懂它到底在解决什么问题」的读者。

## 一句话

skillprobe 是 **Agent Skill 的回归评估 + 发布门禁引擎**：
读你的 `SKILL.md`，跑你的用例集，给出**可复算的裁决**，进哈希链账本，带基线回归门禁。

## 它解决什么问题

Skill 已经成了 Agent 能力的标准交付格式。但整个生态缺一个东西——
**发布前没人给 Skill 做回归**。

改一行 `description`，路由就可能全错；加一个技能，别的技能会被抢活。
这种错误不抛异常、不打日志，只会在用户那里「答非所问」。

skillprobe 把这类 bug 变成可测量的问题：**路由 → 断言 → 聚合 → 对比 → 裁决**。

## 三件核心事情

### 1. 确定性路由

```
score = 0.60×keyword_overlap + 0.55×desc_overlap + anchor_bonus + tag + category
```

- 词元重叠要求去重后 ≥2 个命中
- anchor（技能声明的关键词/触发词）有倍率，但**收益递减**
- IDF 折扣：大众词（「的」「天」）命中拿不到分
- `MIN_SCORE = 0.10` 以下 → 拒答（**拒答是正确行为**）

### 2. 四值裁决

```
PASS < WARN < FAIL < ERROR
```

只有 `FAIL` 和 `ERROR` 才拦发布。**门禁拦得越少，人越愿意遵守。**

### 3. 哈希链账本

```
entry_hash = sha256(f"{seq}|{ts}|{kind}|{subject}|{digest}|{verdict}|{prev_hash}")
```

改一条 → 后面全断。`journal --verify` 一键校验。

## 五分钟跑通

```bash
python -m unittest discover -s tests -q    # 单测
python -m skillprobe doctor                 # 自检
python -m skillprobe run --preset release --no-write   # 跑评估
python -m skillprobe gate --preset strict --baseline baselines/v1.json --strict
```

## 目录速览

| 目录 | 是什么 |
|---|---|
| `skillprobe/` | 引擎本体（9 层单向依赖） |
| `skills/` | 26 个技能资产（可替换为自己的） |
| `corpora/` | 语料（用例 + 规则） |
| `configs/presets/` | 6 份配置预设 |
| `examples/` | 16 个可跑示例 |
| `tests/` | 单元测试 |
| `tools/` | 8 道门禁 |
| `docs/` | ADR / guides / recipes / api / facts / skills |

## 延伸阅读

- 想懂设计取舍 → `docs/adr/`（24 篇）
- 想照着做 → `docs/guides/`（10 篇）+ `docs/recipes/`（10 篇）
- 想查 API → `docs/api/README.md`
- 想懂事实模型 → `docs/facts/README.md`
