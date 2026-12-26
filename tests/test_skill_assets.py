"""技能资产：26 个 SKILL.md 都能解析、都有必需字段、keywords 不含单字。"""
import os
import unittest

from skillprobe.spec.loader import load_skills_dir

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")


class TestSkillAssets(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skills = load_skills_dir(SKILLS_DIR)

    def test_all_skills_load(self):
        self.assertGreaterEqual(len(self.skills), 26)

    def test_every_skill_has_required_fields(self):
        for s in self.skills:
            with self.subTest(skill=s.name):
                self.assertTrue(s.name, "name 为空")
                self.assertTrue(s.description, "description 为空")
                self.assertTrue(s.triggers, "triggers 为空")

    def test_name_matches_directory(self):
        dirs = sorted(d for d in os.listdir(SKILLS_DIR)
                      if os.path.isdir(os.path.join(SKILLS_DIR, d)))
        names = sorted(s.name for s in self.skills)
        self.assertEqual(dirs, names)

    def test_keywords_have_no_single_char_noise(self):
        # 中文被切成 1-gram 后，单字关键词会污染别的技能（ADR-0014）
        for s in self.skills:
            with self.subTest(skill=s.name):
                for kw in s.keywords:
                    if kw.isascii():
                        continue
                    self.assertGreaterEqual(
                        len(kw), 2,
                        "关键词 %r 太短（中文至少 2 字）" % kw)

    def test_categories_are_diverse(self):
        cats = {s.category for s in self.skills if s.category}
        self.assertGreaterEqual(len(cats), 4)

    def test_trigger_phrases_are_strings(self):
        for s in self.skills:
            for t in s.triggers:
                self.assertIsInstance(t, str)
                self.assertTrue(t.strip())
