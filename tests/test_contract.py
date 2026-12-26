"""contract 层：纯函数语义。"""
import unittest

from skillprobe.contract.ids import canonical_digest, kebab, short_hash
from skillprobe.contract.normalize import (
    cjk_ngrams, is_cjk, longest_common_substring, normalize_text,
    strip_frontmatter, tokens,
)
from skillprobe.contract.verdict import Verdict, combine, is_blocking, rank


class TestVerdict(unittest.TestCase):
    def test_order(self):
        self.assertLess(rank(Verdict.PASS), rank(Verdict.WARN))
        self.assertLess(rank(Verdict.WARN), rank(Verdict.FAIL))
        self.assertLess(rank(Verdict.FAIL), rank(Verdict.ERROR))

    def test_combine_takes_strictest(self):
        self.assertEqual(combine([Verdict.PASS, Verdict.WARN]), Verdict.WARN)
        self.assertEqual(combine([Verdict.WARN, Verdict.FAIL]), Verdict.FAIL)
        self.assertEqual(combine([Verdict.FAIL, Verdict.ERROR]),
                         Verdict.ERROR)

    def test_empty_is_pass(self):
        self.assertEqual(combine([]), Verdict.PASS)

    def test_blocking(self):
        self.assertTrue(is_blocking(Verdict.FAIL))
        self.assertTrue(is_blocking(Verdict.ERROR))
        self.assertFalse(is_blocking(Verdict.WARN))
        self.assertFalse(is_blocking(Verdict.PASS))


class TestIds(unittest.TestCase):
    def test_digest_order_independent(self):
        self.assertEqual(canonical_digest({"a": 1, "b": 2}),
                         canonical_digest({"b": 2, "a": 1}))

    def test_digest_value_sensitive(self):
        self.assertNotEqual(canonical_digest({"a": 1}),
                            canonical_digest({"a": 2}))

    def test_kebab(self):
        self.assertEqual(kebab("SQL Optimize!"), "sql-optimize")
        self.assertEqual(kebab("   "), "unnamed")

    def test_short_hash_len(self):
        self.assertEqual(len(short_hash("x")), 12)
        self.assertEqual(len(short_hash("x", 8)), 8)


class TestNormalize(unittest.TestCase):
    def test_normalize_text(self):
        self.assertEqual(normalize_text("  a\t b  "), "a b")
        self.assertEqual(normalize_text("\u200bhello"), "hello")

    def test_strip_frontmatter(self):
        md = "---\na: 1\n---\nbody\n"
        self.assertEqual(strip_frontmatter(md).strip(), "body")

    def test_strip_frontmatter_passthrough(self):
        self.assertEqual(strip_frontmatter("plain"), "plain")

    def test_tokens_mixed(self):
        self.assertEqual(tokens("提取 PDF 文本"),
                         ["提", "取", "pdf", "文", "本"])

    def test_tokens_stopwords_removed(self):
        self.assertNotIn("the", tokens("the pdf file"))

    def test_is_cjk(self):
        self.assertTrue(is_cjk("中"))
        self.assertFalse(is_cjk("a"))

    def test_longest_common_substring(self):
        self.assertEqual(longest_common_substring("语义检索", "需要语义检索"),
                         "语义检索")
        self.assertEqual(longest_common_substring("", "abc"), "")

    def test_cjk_ngrams(self):
        grams = cjk_ngrams("语义检索", 2)
        self.assertIn("语义", grams)
        self.assertIn("检索", grams)


if __name__ == "__main__":
    unittest.main()
