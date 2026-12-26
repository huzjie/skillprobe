"""frontmatter 解析器：dict 列表项、冒号标量、往返。"""
import unittest

from skillprobe.spec.frontmatter import (
    FrontmatterError, dump_frontmatter, parse_frontmatter,
)


class TestFrontmatter(unittest.TestCase):
    def test_no_frontmatter(self):
        data, body = parse_frontmatter("just text")
        self.assertEqual(data, {})
        self.assertEqual(body, "just text")

    def test_unclosed_raises(self):
        with self.assertRaises(FrontmatterError):
            parse_frontmatter("---\na: 1\nbody")

    def test_scalars(self):
        data, _ = parse_frontmatter("---\na: 1\nb: 1.5\nc: true\nd: hi\n---\n")
        self.assertEqual(data["a"], 1)
        self.assertEqual(data["b"], 1.5)
        self.assertIs(data["c"], True)
        self.assertEqual(data["d"], "hi")

    def test_quoted_with_colon_is_scalar(self):
        data, _ = parse_frontmatter(
            '---\ndescription: "a: b"\n---\n')
        self.assertEqual(data["description"], "a: b")

    def test_inline_list(self):
        data, _ = parse_frontmatter("---\nkeywords: [a, b, c]\n---\n")
        self.assertEqual(data["keywords"], ["a", "b", "c"])

    def test_block_list(self):
        data, _ = parse_frontmatter("---\ntriggers:\n  - 一\n  - two\n---\n")
        self.assertEqual(data["triggers"], ["一", "two"])

    def test_dict_list(self):
        text = ("---\nargs:\n  - name: page\n    type: int\n"
                "    required: true\n  - name: mode\n    type: str\n---\n")
        data, _ = parse_frontmatter(text)
        self.assertEqual(data["args"], [
            {"name": "page", "type": "int", "required": True},
            {"name": "mode", "type": "str"},
        ])

    def test_multiline_block(self):
        text = "---\nbody: |\n  line1\n  line2\n---\n"
        data, _ = parse_frontmatter(text)
        self.assertEqual(data["body"], "line1\nline2")

    def test_roundtrip(self):
        src = ("---\nname: s\ndescription: \"x: y\"\n"
               "triggers:\n  - a\n  - b\n"
               "args:\n  - name: p\n    type: int\n---\nbody\n")
        data, _ = parse_frontmatter(src)
        again, _ = parse_frontmatter(dump_frontmatter(data))
        self.assertEqual(again, data)

    def test_dump_dict_list_not_str_dict(self):
        out = dump_frontmatter({"args": [{"name": "p", "type": "int"}]})
        self.assertIn("- name: p", out)
        self.assertNotIn("{'name'", out)

    def test_invalid_key_raises(self):
        with self.assertRaises(FrontmatterError):
            parse_frontmatter("---\n: bad\n---\n")

    def test_empty_value(self):
        data, _ = parse_frontmatter("---\na:\n---\n")
        self.assertEqual(data["a"], "")

    def test_null_and_empty_list(self):
        data, _ = parse_frontmatter("---\na: null\nb: []\n---\n")
        self.assertIsNone(data["a"])
        self.assertEqual(data["b"], [])


if __name__ == "__main__":
    unittest.main()
