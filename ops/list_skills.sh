#!/usr/bin/env bash
# 列出所有技能
set -euo pipefail
cd "$(dirname "$0")/.."
python -m skillprobe list --what skills
