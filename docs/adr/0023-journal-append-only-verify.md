# ADR-0023 账本只追加，校验靠逐条重算

## 背景
「审计日志」如果可以被改写，就失去了审计价值。

## 决定
`Journal` 只追加；`verify_journal()` 从 GENESIS（64 个 0）开始逐条重算
`entry_hash = sha256(seq|ts|kind|subject|digest|verdict|prev_hash)`，
任何字段被改、任何行被删、任何断链都会被定位到行号。

## 后果
- 历史不可篡改（改一条 → 后面全断）
- CLI `journal --verify` 是发布前的必跑项之一
