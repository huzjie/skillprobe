"""语料摘要与技能指纹：同样输入 → 同样 digest（可复算）。"""
import os
import unittest

from skillprobe.contract.ids import canonical_digest, short_hash, stable_key
from skillprobe.spec.loader import load_cases_file, load_skills_dir
from skillprobe.harness.runner import run_suite

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestCorpusDigest(unittest.TestCase):
    def test_digest_is_stable_across_runs(self):
        skills = load_skills_dir(os.path.join(ROOT, "skills"))
        cases = load_cases_file(os.path.join(ROOT, "corpora",
                                            "cases.jsonl"))
        a = run_suite(skills, cases, ())
        b = run_suite(skills, cases, ())
        self.assertEqual(a.corpus_digest, b.corpus_digest)

    def test_digest_changes_when_cases_change(self):
        skills = load_skills_dir(os.path.join(ROOT, "skills"))
        cases = load_cases_file(os.path.join(ROOT, "corpora", "cases.jsonl"))
        a = run_suite(skills, cases, ())
        b = run_suite(skills, cases[:5], ())
        self.assertNotEqual(a.corpus_digest, b.corpus_digest)

    def test_canonical_digest_is_order_insensitive_for_dicts(self):
        d1 = {"a": 1, "b": 2}
        d2 = {"b": 2, "a": 1}
        self.assertEqual(canonical_digest(d1), canonical_digest(d2))

    def test_short_hash_length(self):
        # 默认 12 位 hex；可显式指定长度
        self.assertEqual(len(short_hash("hello")), 12)
        self.assertEqual(len(short_hash("hello", 16)), 16)
        self.assertEqual(short_hash("hello"), short_hash("hello"))

    def test_stable_key_is_kebab(self):
        k = stable_key("Some Thing!")
        self.assertNotIn(" ", k)
        self.assertTrue(k)
