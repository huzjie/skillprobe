# git-workflow

> 技能说明页（由 `skills/git-workflow/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `git-workflow` |
| 分类 | ops |
| 版本 | 1.0.5 |
| 标签 | git, vcs |

**描述**：Git 操作与协作：分支策略、冲突解决、rebase 与 squash、回滚与找回提交

## 触发短语（triggers）

- `git rebase 冲突怎么解`
- `怎么回滚提交`
- `cherry-pick 怎么用`
- `分支合并策略`

## 关键词（keywords）

`git`, `rebase`, `merge`, `cherry-pick`, `squash`, `冲突`, `回滚`, `reset`

## 不适用场景（when_not_use）

- 提交信息规范
- 代码评审

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `git-workflow` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "git-workflow"` 的用例
- 规则：`corpora/rules-response.json`
