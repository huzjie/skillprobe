---
name: git-workflow
description: Git 操作与协作：分支策略、冲突解决、rebase 与 squash、回滚与找回提交
triggers:
  - git rebase 冲突怎么解
  - 怎么回滚提交
  - cherry-pick 怎么用
  - 分支合并策略
keywords: [git, rebase, merge, cherry-pick, squash, 冲突, 回滚, reset]
when_not_use: [提交信息规范, 代码评审]
category: ops
tags: [git, vcs]
version: 1.0.5
---

# Git 工作流

## 步骤
1. 先确认当前分支状态（git status / git log --oneline）
2. 给出最少副作用的操作路径（优先 revert 而不是 reset --hard）
3. rebase 冲突按「暂存 → 解决 → continue」三步走
4. 给回滚命令时明确说明会丢什么

