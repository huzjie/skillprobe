---
name: release-notes
description: 根据 git 提交与变更日志生成分组的发布说明，区分新增、修复与破坏性变更
triggers:
  - 生成发布说明
  - release notes
keywords: [发布说明, changelog, 版本, 破坏性变更, 升级注意事项, 变更]
when_not_use: [周报, 日报]
category: writing
tags: [release, changelog]
version: 1.0.0
---

# 发布说明生成

## 步骤
1. 收集区间内的提交与 PR
2. 三类分组：新增 / 修复 / 破坏性变更
3. 每条一句话说「对用户的影响」
4. 附升级注意事项
