"""语料覆盖：每个技能至少 3 条用例，负向用例 forbidden 覆盖全部技能。"""
import os
import unittest

from skillprobe.spec.loader import load_cases_file, load_skills_dir

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestCorpusCoverage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skills = load_skills_dir(os.path.join(ROOT, "skills"))
        cls.cases = load_cases_file(os.path.join(ROOT, "corpora",
                                                 "cases.jsonl"))
        cls.neg = load_cases_file(os.path.join(ROOT, "corpora",
                                               "cases-negative.jsonl"))

    def test_every_skill_has_at_least_three_cases(self):
        counts = {}
        for c in self.cases:
            if c.expected:
                counts[c.expected] = counts.get(c.expected, 0) + 1
        for s in self.skills:
            self.assertGreaterEqual(counts.get(s.name, 0), 3,
                                    "%s 只有 %d 条用例"
                                    % (s.name, counts.get(s.name, 0)))

    def test_case_ids_unique(self):
        ids = [c.id for c in self.cases] + [c.id for c in self.neg]
        self.assertEqual(len(ids), len(set(ids)), "用例 id 有重复")

    def test_expected_skills_exist(self):
        names = {s.name for s in self.skills}
        for c in self.cases:
            if c.expected:
                self.assertIn(c.expected, names,
                              "用例 %s 引用了不存在的技能" % c.id)

    def test_negative_cases_forbid_all_skills(self):
        names = {s.name for s in self.skills}
        for c in self.neg:
            with self.subTest(case=c.id):
                self.assertTrue(set(names) <= set(c.forbidden),
                                "负向用例 %s 的 forbidden 没覆盖全部技能" % c.id)

    def test_difficulty_values_are_known(self):
        allowed = {"easy", "normal", "hard"}
        for c in self.cases:
            self.assertIn(c.difficulty, allowed,
                          "用例 %s 的 difficulty 非法：%r" % (c.id, c.difficulty))

    def test_tags_are_lists(self):
        for c in self.cases:
            self.assertIsInstance(c.tags, tuple)
