"""结构校验：错误码语义。"""
import unittest

from skillprobe.contract.models import EvalCase, Rule, Skill
from skillprobe.spec.validate import (
    RULE_KINDS, validate_all, validate_case, validate_rule, validate_skill,
)


class TestValidateSkill(unittest.TestCase):
    def test_ok(self):
        s = Skill(name="pdf-extract", description="提取 PDF 文本内容",
                  triggers=("提取 pdf",))
        self.assertTrue(validate_skill(s).ok)

    def test_empty_name(self):
        self.assertFalse(validate_skill(Skill(name="", description="x")).ok)

    def test_non_kebab_name_warns(self):
        r = validate_skill(Skill(name="PDF_Extract", description="提取 PDF"))
        self.assertTrue(r.ok)              # warn 不算 error
        self.assertTrue(any("小写" in w.message for w in r.warnings))

    def test_empty_description(self):
        self.assertFalse(validate_skill(Skill(name="a", description="")).ok)


class TestValidateRule(unittest.TestCase):
    def test_unknown_kind(self):
        r = validate_rule(Rule(id="r", kind="nope", value="x"))
        self.assertFalse(r.ok)
        self.assertTrue(any("未知 kind" in e.message for e in r.errors))

    def test_all_kinds_accepted(self):
        for kind in RULE_KINDS:
            value = {"regex": "x", "not_regex": "x",
                     "min_len": 1, "max_len": 1, "min_lines": 1,
                     "max_lines": 1}.get(kind, "x")
            r = validate_rule(Rule(id="r-" + kind, kind=kind, value=value))
            self.assertTrue(r.ok, "%s 应当合法" % kind)

    def test_bad_regex(self):
        r = validate_rule(Rule(id="r", kind="regex", value="[unclosed"))
        self.assertFalse(r.ok)

    def test_negative_length(self):
        r = validate_rule(Rule(id="r", kind="min_len", value=-1))
        self.assertFalse(r.ok)

    def test_bad_severity(self):
        r = validate_rule(Rule(id="r", kind="min_len", value=1,
                               severity="critical"))
        self.assertFalse(r.ok)


class TestValidateCase(unittest.TestCase):
    def test_unknown_expected(self):
        c = EvalCase(id="c", query="q", expected="ghost")
        r = validate_case(c, ["pdf-extract"])
        self.assertFalse(r.ok)
        self.assertTrue(any("未注册技能" in e.message for e in r.errors))

    def test_expected_in_forbidden(self):
        c = EvalCase(id="c", query="q", expected="a", forbidden=("a",))
        r = validate_case(c, ["a"])
        self.assertFalse(r.ok)

    def test_no_assertion_warns(self):
        c = EvalCase(id="c", query="q")
        r = validate_case(c, [])
        self.assertTrue(r.ok)
        self.assertTrue(r.warnings)

    def test_empty_query(self):
        r = validate_case(EvalCase(id="c", query=""), [])
        self.assertFalse(r.ok)


class TestValidateAll(unittest.TestCase):
    def test_duplicate_case_ids(self):
        cases = [EvalCase(id="dup", query="a", expected="s"),
                 EvalCase(id="dup", query="b", expected="s")]
        rep = validate_all([Skill(name="s", description="技能描述")],
                           cases, [])
        self.assertFalse(rep.ok)
        self.assertTrue(any("id 重复" in e.message for e in rep.errors))

    def test_duplicate_skill_names(self):
        skills = [Skill(name="s", description="描述一"),
                  Skill(name="s", description="描述二")]
        rep = validate_all(skills, [], [])
        self.assertFalse(rep.ok)
        self.assertTrue(any("技能名重复" in e.message for e in rep.errors))

    def test_report_serialization(self):
        rep = validate_all([Skill(name="", description="")], [], [])
        d = rep.to_dict()
        self.assertIn("errors", d)
        self.assertFalse(d["ok"])
        self.assertTrue(rep.format_text())


if __name__ == "__main__":
    unittest.main()
