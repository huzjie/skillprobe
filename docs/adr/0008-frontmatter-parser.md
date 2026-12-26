# ADR-0008 frontmatter 用递归下降解析，不用逐行状态机

## 背景
第一版 frontmatter 解析器是「逐行 if-else 拼状态」，在
「列表项里的 dict 续行」这种地方拼错：`- name: text` 后面的
`type: string` 被当成标量，`required: true` 丢失，路由的缺参提示恒空。

## 决定
结构解析改成缩进栈上的**递归下降**：`_parse_block` 按缩进决定
解析 map 还是 list；list 的 dict 项内联第一个 key/value，随后
缩进更深的续行逐个补字段。标量支持引号、列表、布尔、数字、`|`/`>` 多行块。

## 后果
- dict 列表项往返等价（`examples/10_frontmatter_roundtrip.py` 强制）
- dump 出来的 dict 项必须逐 key 缩进输出，不能 `str(dict)`
- 代价：不支持 YAML 的锚点/引用/折叠嵌套等高级语法 —— 我们要的只是子集
