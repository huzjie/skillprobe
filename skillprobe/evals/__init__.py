"""L6 evals 层 —— 项目对自己的自检（旁路层，可被 cli 挂上）。

带「体检套件」的家法：每个 group 是一个函数，返回 CheckResult 列表。
doctor 把全部 group 跑一遍汇总。group 注册用 @group 装饰器，
cli 通过 load_all_groups() 动态发现 —— 新增一组自检不用改 cli。
"""

from .registry import (
    CheckResult, group, load_all_groups, run_group, run_doctor,
    CheckError,
)

__all__ = [
    "CheckResult", "group", "load_all_groups", "run_group", "run_doctor",
    "CheckError",
]
