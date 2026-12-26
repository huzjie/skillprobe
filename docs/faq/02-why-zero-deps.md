# 为什么零第三方依赖

任何 pip 环境都能跑；CI 不装依赖所以快；供应链风险为零。
`tools/check_deps.py` 用 AST 扫 import 守住这条线。
