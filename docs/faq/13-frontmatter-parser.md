# 为什么自己写 frontmatter 解析器

PyYAML 的 safe_load 会把 dict 列表项里的 type 当关键字；递归下降解析更可靠，且零依赖。
