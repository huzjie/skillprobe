#!/usr/bin/env bash
# 导出三份报告（txt/md/json）
set -euo pipefail
cd "$(dirname "$0")/.."
python -m skillprobe run --preset release --out data/out --no-journal
