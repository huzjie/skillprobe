# ADR-0006 哈希链账本，而不是普通日志

## 背景
门禁结果要能当证据：事后要能证明「那次发布当时是通过的」，
而不是「张三说当时是通过的」。

## 决定
JSONL 追加式账本，每条记录：
`entry_hash = sha256("seq|ts|kind|subject|digest|verdict|prev_hash")`
首条 `prev_hash = "0"*64`。校验时必须逐条重算 entry_hash **并**
比对 prev_hash 连续 —— 只比对 entry_hash 抓不到删行与换序。

## 后果
- 改任意字段、删任意行、换任意两行，verify 都会给出第一条断链的位置
- 账本可以随仓库提交，不需要数据库
- 代价：账本是 append-only，写坏一条只能新开文件（不提供修链）
