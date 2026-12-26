# ADR-0007 零第三方依赖（纯标准库）

## 背景
门禁工具会被塞进各种 CI：公司的、开源仓库的、内网机器的。
每多一个依赖就多一次「装不上」。

## 决定
`skillprobe` 与 `tools/` 只 import 标准库与自身包。
`tools/check_deps.py` 用 AST 扫描强制白名单
（`sys.stdlib_module_names` + `skillprobe`），**扫到 0 条 import 直接 FAIL**
—— 沉默失效的检查器比没有检查器更糟。

## 后果
- 任何 3.9+ 的解释器都能直接跑，没有安装步骤
- frontmatter 解析器、JSON 校验都自己写（见 ADR-0008）
- 代价：自己写的解析器必须有足够语料兜底（我们写了 12 条 frontmatter 单测）
