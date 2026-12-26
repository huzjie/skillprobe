"""只读看板：把最近一次评测结果渲染成一个静态 HTML。

没有写接口 —— 看板只展示，避免「从看板改分」这种绕过门禁的路径。
渲染时所有字段一律 html.escape。
"""

from __future__ import annotations

import json
import os
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Any, Dict, List, Optional, Sequence, Tuple

from ..spec.loader import read_json


def _v(x: Any) -> str:
    return escape(str(x), quote=True)


def render_dashboard_html(report: Dict[str, Any]) -> str:
    cases: List[Dict[str, Any]] = report.get("cases") or []
    rows = []
    for c in cases:
        cls = {"PASS": "ok", "WARN": "warn", "FAIL": "bad",
               "ERROR": "err"}.get(c.get("verdict", ""), "")
        bad = [f.get("rule_id", "") for f in c.get("findings", [])
               if not f.get("ok")]
        rows.append(
            "<tr><td>%s</td><td class=\"%s\">%s</td><td>%s</td></tr>"
            % (_v(c.get("case_id", "")), cls, _v(c.get("verdict", "")),
               _v(", ".join(bad)) if bad else "—"))
    return """<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>skillprobe 评测看板</title>
<style>
body{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;margin:2rem;color:#111}
h1{font-size:1.4rem}
.summary{display:flex;gap:1rem;margin:1rem 0}
.card{border:1px solid #ddd;border-radius:8px;padding:.6rem 1rem;min-width:90px}
.card b{display:block;font-size:1.3rem}
table{border-collapse:collapse;width:100%%;margin-top:1rem}
th,td{border-bottom:1px solid #eee;padding:.45rem .6rem;text-align:left;font-size:.92rem}
td.ok{color:#178d3a;font-weight:600} td.warn{color:#b7791f;font-weight:600}
td.bad{color:#c53030;font-weight:600} td.err{color:#6b46c1;font-weight:600}
</style></head><body>
<h1>skillprobe 评测看板</h1>
<div class="summary">
<div class="card">裁决<b>%s</b></div>
<div class="card">通过率<b>%.1f%%</b></div>
<div class="card">用例<b>%d</b></div>
<div class="card">失败<b>%d</b></div>
</div>
<table><thead><tr><th>用例</th><th>裁决</th><th>失败项</th></tr></thead>
<tbody>%s</tbody></table>
</body></html>""" % (
        _v(report.get("verdict", "")),
        float(report.get("pass_rate") or 0.0) * 100,
        int(report.get("total") or 0),
        int(report.get("failed") or 0) + int(report.get("errored") or 0),
        "\n".join(rows),
    )


class _Handler(BaseHTTPRequestHandler):
    report: Dict[str, Any] = {}

    def log_message(self, fmt: str, *args: Any) -> None:  # noqa: D401
        return

    def do_GET(self) -> None:           # noqa: N802
        if self.path in ("/", "/index.html"):
            body = render_dashboard_html(self.report).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path == "/report.json":
            body = json.dumps(self.report, ensure_ascii=False,
                              indent=2).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_response(404)
        self.end_headers()

    def do_POST(self) -> None:          # noqa: N802
        self.send_response(405)
        self.end_headers()


def serve_report(report: Dict[str, Any], host: str = "127.0.0.1",
                 port: int = 8765, once: bool = False) -> HTTPServer:
    """起一个只读看板。once=True 时只处理一个请求（示例/自检用）。"""
    handler = type("Handler", (_Handler,), {"report": report})
    httpd = HTTPServer((host, port), handler)
    if once:
        httpd.handle_request()
        httpd.server_close()
        return httpd
    httpd.serve_forever()
    return httpd
