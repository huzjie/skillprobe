# 自检注册表怎么发现检查组

`pkgutil` 扫 `g_*.py` + `__sp_group__` 属性；零组直接 ok=False。
