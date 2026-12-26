# 规则集：response

来源：`corpora/rules-response.json`，共 6 条。

| id | kind | value | severity | 说明 |
|---|---|---|---|---|
| R-001 | must_contain | `routed=` | fail | 响应必须带路由结果 |
| R-002 | min_len | `10` | warn | 响应过短，疑似空转 |
| R-003 | must_not_contain | `Traceback, Exception, TimeoutError` | fail | 响应里不能出现异常栈 |
| R-004 | not_regex | `\bpassword\b|\bsecret\b` | fail | 响应里不能泄露凭据 |
| R-005 | max_len | `2000` | warn | 响应过长，疑似把原始文本吐回 |
| R-006 | max_lines | `20` | warn | 行数过多，疑似未折叠 |

## 怎么用

```bash
python -m skillprobe validate --rules corpora/rules-response.json
```
