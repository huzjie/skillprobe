#!/usr/bin/env python3
"""10 frontmatter 往返：解析 → dump → 再解析必须等价（含 dict 列表项）。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skillprobe.spec.frontmatter import (  # noqa: E402
    dump_frontmatter, parse_frontmatter,
)

SAMPLE = """---
name: demo-skill
description: "带冒号的描述: 用来验证不会被误判成 mapping"
triggers:
  - 提取 PDF
  - extract pdf
keywords: [pdf, 表格]
args:
  - name: page
    type: integer
    required: true
  - name: mode
    type: string
    required: false
version: 1.2
---
body text
"""
data, body = parse_frontmatter(SAMPLE)
assert data["name"] == "demo-skill"
assert data["description"].startswith("带冒号")
assert data["triggers"] == ["提取 PDF", "extract pdf"]
assert data["keywords"] == ["pdf", "表格"]
assert data["args"] == [
    {"name": "page", "type": "integer", "required": True},
    {"name": "mode", "type": "string", "required": False},
], data["args"]
assert body.strip() == "body text"

dumped = dump_frontmatter(data)
again, _ = parse_frontmatter(dumped)
assert again == data, (dumped, again)
assert "- name: page" in dumped and "    type: integer" in dumped
print("10 OK：frontmatter 往返等价（含 dict 列表项）")
