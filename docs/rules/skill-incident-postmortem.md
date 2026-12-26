# incident-postmortem 的断言建议

为 `incident-postmortem` 写的规则建议（可复制到 `corpora/rules-response.json`）。

## 通用

| kind | 参数 | severity | 为什么 |
|---|---|---|---|
| `must_contain` | `routed=` | fail | 响应必须带路由结果 |
| `min_len` | 10 | warn | 响应过短疑似空转 |
| `must_not_contain` | Traceback | fail | 不能泄漏堆栈 |

## 针对本技能

| 建议 | 参数 | 说明 |
|---|---|---|
| must_contain | `incident-postmortem` | 响应里应出现技能名 |
| not_regex | `\bpassword\b` | 不得泄露凭据 |

## 验证

```bash
python -m skillprobe run --preset release --no-write --no-journal
```
