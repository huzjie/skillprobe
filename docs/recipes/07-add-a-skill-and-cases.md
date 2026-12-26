# 新增技能并写 3 条路由用例

## 1. 建目录

```bash
mkdir -p skills/my-skill
```

## 2. 写 `SKILL.md`

```markdown
---
name: my-skill
description: 一句话说清这个技能干什么
triggers:
  - 帮我干这个
keywords: [关键词1, 关键词2, keyword]
when_not_use: [不要用的场景]
category: code
tags: [tag1, tag2]
version: 1.0.0
---

# 技能标题

## 步骤
1. ...
```

**keywords 不要放单字**：中文被切成 1-gram 后单字会污染其他技能。

## 3. 写 3 条用例

```json
{"id":"c090","query":"帮我干这个活","expected":"my-skill","difficulty":"easy","tags":["zh"]}
{"id":"c091","query":"英文改写一下","expected":"my-skill","difficulty":"normal","tags":["en"]}
{"id":"c092","query":"近义改写但要说它","expected":"my-skill","difficulty":"hard","tags":["zh"]}
```

## 4. 验收

```bash
python -m skillprobe run --preset release --no-write --no-journal
python tools/check_corpus.py
python tools/check_claims.py   # 改完数字后
```
