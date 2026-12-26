# 规则集：query

来源：`corpora/rules-query.json`，共 3 条。

| id | kind | value | severity | 说明 |
|---|---|---|---|---|
| Q-001 | must_contain | `pdf, sql, 翻译, 审计, 发布, api, 清洗` | warn | 查询必须带可路由信号（否则用例本身无效） |
| Q-002 | min_len | `4` | fail | 查询过短 |
| Q-003 | not_regex | `^\s*$` | fail | 查询不能全空白 |

## 怎么用

```bash
python -m skillprobe validate --rules corpora/rules-query.json
```
