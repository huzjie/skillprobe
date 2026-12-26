---
name: security-audit
description: 对代码库做安全审计，识别注入、越权、敏感信息泄露并给出修复建议
triggers:
  - 安全审计
  - security audit
keywords: [安全, 审计, 注入, 漏洞]
when_not_use: [性能优化, 代码风格]
category: security
tags: [security, audit]
version: 1.1.0
---

# 代码库安全审计

## 步骤
1. 梳理入口：HTTP 路由、CLI、反序列化点
2. 逐入口检查：注入（SQL/命令/模板）、鉴权缺失、秘密泄露
3. 每条发现给：位置 + 攻击路径 + 修复代码
4. 结论分级：高危 / 中危 / 低危
