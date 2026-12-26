# 哈希链账本：怎么读、怎么验

## 账本长什么样

```jsonl
{"seq":1,"ts":"...","kind":"run","subject":"release","digest":"...","verdict":"PASS","prev_hash":"000...0","entry_hash":"..."}
```

## 不变量

```
entry_hash = sha256(f"{seq}|{ts}|{kind}|{subject}|{digest}|{verdict}|{prev_hash}")
```

首条 `prev_hash` = 64 个 `0`（GENESIS）。改任何字段 → 该条 `entry_hash` 对不上；
删任何一行 → 下一条 `prev_hash` 对不上。

## 怎么验

```bash
python -m skillprobe journal --verify
# ✅ 账本完整（N 条）
# ❌ 第 3 条：entry_hash 被改
```

## 常见用途

- 发布前确认「这次结果」和「上次结果」之间的链条没有被改
- 回滚判断：某次 FAIL 发生在哪一条
- 审计：谁在什么时候把哪条用例从 PASS 变成了 FAIL
