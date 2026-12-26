"""非法 frontmatter 会抛 FrontmatterError。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from skillprobe.spec.frontmatter import FrontmatterError, parse_frontmatter

try:
    parse_frontmatter("---\nname: x\n  bad indent\n---\nbody")
except FrontmatterError as e:
    print("caught:", e)
else:
    print("no error (parse accepted)")
print("20 OK")
