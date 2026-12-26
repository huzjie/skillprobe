"""L1 spec 层 —— 把盘上的 SKILL.md / 用例 / 规则 / 基线读成 contract 模型。

依赖方向：spec → contract（单向）。spec 只做「解析 + 结构校验」，
不评级、不跑评测。
"""

from .frontmatter import parse_frontmatter, dump_frontmatter, FrontmatterError
from .loader import (
    load_skill_md, load_skills_dir, load_cases_file, load_rules_file,
    load_baseline_file, read_json, write_json,
)
from .validate import (
    validate_skill, validate_case, validate_rule, validate_ruleset,
    ValidationIssue, ValidationReport, validate_all,
)

__all__ = [
    "parse_frontmatter", "dump_frontmatter", "FrontmatterError",
    "load_skill_md", "load_skills_dir", "load_cases_file",
    "load_rules_file", "load_baseline_file", "read_json", "write_json",
    "validate_skill", "validate_case", "validate_rule", "validate_ruleset",
    "ValidationIssue", "ValidationReport", "validate_all",
]
