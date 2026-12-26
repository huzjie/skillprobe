"""结构化错误码。

为什么要错误码而不是裸异常：门禁系统会把「配置错」和「评测没过」
混成一个 exit 1，CI 里根本看不出该改谁的锅。错误码让调用方能按
类别决定重试 / 报警 / 直接失败。
"""

from __future__ import annotations

from typing import Dict

# 每个码固定含义（README 与文档必须与此保持一致）
ERROR_CODES: Dict[str, str] = {
    "SP-BAD-INPUT": "输入参数不合法（空值、类型错、长度越界）",
    "SP-CONFIG-ERROR": "配置文件语法/字段错误（加载预设失败）",
    "SP-UNKNOWN-ID": "引用的 id 不存在（技能/用例/规则）",
    "SP-EVAL-ERROR": "评测执行期错误（断言无法求值）",
    "SP-WRITE-ERROR": "落盘失败（目录不可写、磁盘满）",
}


class ProbeError(Exception):
    """所有业务异常的基类。"""

    code = "SP-EVAL-ERROR"

    def __init__(self, message: str, *, detail: str = "",
                 code: str = "") -> None:
        super().__init__(message)
        self.message = message
        self.detail = detail
        if code:
            self.code = code


def bad_input(message: str, detail: str = "") -> ProbeError:
    return ProbeError(message, detail=detail, code="SP-BAD-INPUT")


def config_error(message: str, detail: str = "") -> ProbeError:
    return ProbeError(message, detail=detail, code="SP-CONFIG-ERROR")


def eval_error(message: str, detail: str = "") -> ProbeError:
    return ProbeError(message, detail=detail, code="SP-EVAL-ERROR")


def write_error(message: str, detail: str = "") -> ProbeError:
    return ProbeError(message, detail=detail, code="SP-WRITE-ERROR")


def unknown_id(kind: str, ident: str) -> ProbeError:
    return ProbeError(
        "%s %r 不存在" % (kind, ident), code="SP-UNKNOWN-ID")
