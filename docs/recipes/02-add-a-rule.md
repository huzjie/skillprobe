# 配方 02 · 新增一条断言规则

1. 在 `corpora/rules-response.json`（或新文件 `rules-xxx.json`）里加：

```json
{"id": "R-010", "kind": "not_regex",
 "value": "sk-[A-Za-z0-9]{16,}",
 "message": "响应里不能出现 API key",
 "severity": "fail", "scope": "response"}
```

2. 跑校验：`python -m skillprobe validate --rules corpora/rules-response.json`

3. 试跑：`python -m skillprobe run --preset smoke`

4. 如果要在门禁里生效，把预设的 `rules` 指到该文件。

## 想加一种新的 kind？

- 在 `metrics/rules.py` 的 `_eval` 里加分支
- 在 `spec/validate.py` 的 `RULE_KINDS` 里登记（否则校验会拒）
- 在 `schemas/rule.json` 的 enum 里补（否则 schema 检查会拒）
- 三处缺一个都会让「新增 kind」半死不活。
