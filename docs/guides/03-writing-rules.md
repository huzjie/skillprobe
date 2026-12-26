# 指南 03 · 12 种断言 kind

| kind | value 类型 | 语义 |
|---|---|---|
| `must_contain` | 字符串/列表 | 文本里至少出现其中一个 |
| `must_not_contain` | 字符串/列表 | 文本里一个都不能出现 |
| `regex` | 正则串 | 必须匹配 |
| `not_regex` | 正则串 | 必须不匹配 |
| `min_len` | int | 字符数 ≥ n |
| `max_len` | int | 字符数 ≤ n |
| `min_lines` | int | 非空行数 ≥ n |
| `max_lines` | int | 非空行数 ≤ n |
| `one_of` | 列表 | 同 must_contain（语义别名） |
| `not_one_of` | 列表 | 同 must_not_contain |
| `must_start_with` | 字符串 | 开头必须匹配 |
| `must_end_with` | 字符串 | 结尾必须匹配 |

## scope：断言看哪个事实

- `response`（默认）→ `facts.response`
- `query` → `facts.query`
- `routed` → `facts.routed_skill`

## 三条纪律

1. **未知 kind = ERROR，不是 PASS**。写错字会被判成「评测错误」。
2. **事实缺失 = ERROR**。scope 引用了不存在的事实，不会当它通过。
3. **severity 三档**：`fail`（不通过）、`warn`（提醒但不阻断）、
   `error`（评测错误）。
