# ADR-0009 自检组按目录扫描发现，不依赖 import 顺序

## 背景
「医生」套件如果靠「import 时注册」的全局表，那么
`python -m skillprobe doctor` 如果没 import 到某个模块，
就会「零组」且全绿 —— 看着通过其实什么都没查。

## 决定
`evals/registry.py` 用 `pkgutil.iter_modules` 扫描本包，
收集带 `__sp_group__` 属性的函数（`@group` 装饰器打标）。
一组都没找到时 `run_doctor` 直接返回 `ok=False`。

## 后果
- 新增一组自检 = 新增一个 `g_xxx.py` 文件，cli 不用改
- 「零组」比「失败」更早暴露问题
- 代价：模块命名必须以 `g_` 开头，否则不会被扫到
