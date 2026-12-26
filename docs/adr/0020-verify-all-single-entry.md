# ADR-0020 一键验收脚本作为唯一入口

## 背景
单测、doctor、8 道门禁、16 个示例、门禁模拟分散在多个命令里，
CI 与本地容易跑漏。

## 决定
`scripts/verify_all.py` 按固定顺序跑完全部检查，末尾打印 `ALL PASS`
或 `FAILED`。CI 与 `make verify` 都调它。

## 后果
- 本地与 CI 的验收口径完全一致
- 只跑它能得到完整结论
