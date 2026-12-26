"""IDF 折扣与整词命中：26 个技能下不再被大众词带偏（ADR-0013/0014）。"""
import os
import unittest

from skillprobe.contract.models import Skill
from skillprobe.fixture.route import (
    _idf_discount, build_index, route_fixture,
)
from skillprobe.spec.loader import load_skills_dir

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestIdfDiscount(unittest.TestCase):
    def test_discount_is_one_when_no_hits(self):
        info = {"stem_tokens": set(), "idf": {}}
        self.assertEqual(_idf_discount(("天",), info, "stem_tokens"), 0.0)

    def test_unique_token_gets_full_credit(self):
        info = {"stem_tokens": {"天"}, "idf": {"天": 26.0}}
        self.assertEqual(_idf_discount(("天",), info, "stem_tokens"), 1.0)

    def test_shared_token_gets_low_credit(self):
        info = {"stem_tokens": {"的"}, "idf": {"的": 1.0}}
        d = _idf_discount(("的",), info, "stem_tokens")
        self.assertLess(d, 0.5)

    def test_missing_idf_defaults_to_one(self):
        info = {"stem_tokens": {"x"}}
        self.assertEqual(_idf_discount(("x",), info, "stem_tokens"), 1.0)


class TestNoiseQuery(unittest.TestCase):
    """「今天天气怎么样」这种闲聊查询绝不能被 26 个技能中的任何一个选中。"""

    @classmethod
    def setUpClass(cls):
        cls.skills = load_skills_dir(os.path.join(ROOT, "skills"))

    def test_chitchat_rejected(self):
        for q in ("今天天气怎么样", "给我讲个笑话", "帮我订一张去上海的机票"):
            with self.subTest(query=q):
                r = route_fixture(q, self.skills)
                self.assertEqual(r.skill, "",
                                 "闲聊查询被路由到 %s" % r.skill)


class TestWholeKeyword(unittest.TestCase):
    def test_whole_keyword_outranks_single_chars(self):
        a = Skill(name="prompt-tune",
                  description="优化提示词：角色、约束、输出格式",
                  triggers=("帮我优化提示词",),
                  keywords=("提示词", "模板"),
                  category="ai", tags=("prompt",))
        b = Skill(name="api-design",
                  description="设计 REST API：资源建模、分页、错误码",
                  triggers=("设计 API",),
                  keywords=("api", "openapi", "资源建模"),
                  category="engineering", tags=("api",))
        r = route_fixture("写一份 OpenAPI 3.1 片段", [a, b])
        self.assertEqual(r.skill, "api-design")
