# 安全策略

## 威胁模型

skillprobe 是**离线评估引擎**，不发起网络请求、不执行技能正文里的代码。
以下面是主要的攻击面与应对：

| 攻击面 | 应对 | 落地位置 |
|---|---|---|
| 报告/看板里的 XSS | 所有动态字段 `html.escape` | `report/render_md.py`、`harness/web.py` |
| 账本被篡改 | 哈希链 `verify_journal()` 逐条重算 | `runtime/journal.py` |
| 看板被写 | 只读 HTTP，无 POST 路由 | `harness/web.py` |
| 大响应把报告撑爆 | `max_len` / `max_lines` 规则不通过 | `corpora/rules-response.json` |
| 凭据泄露到报告 | `R-004` `not_regex` 规则拦 `password|secret` | `metrics/rules.py` |
| 供应链 | 零第三方依赖 | `tools/check_deps.py` |

## 报告漏洞

请不要在公开 issue 里贴 PoC。发邮件到：`security@skillprobe.invalid`（示例地址，
仓库维护者请替换为真实地址），标题前缀 `[SECURITY]`。

## 支持版本

| 版本 | 安全支持 |
|---|---|
| 1.x | ✅ |
| < 1.0 | ❌ |
