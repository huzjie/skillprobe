#!/usr/bin/env bash
# 跑发布门禁：release 预设 + 基线 + strict
set -euo pipefail
cd "$(dirname "$0")/.."
python -m skillprobe gate --preset release --baseline baselines/v1.json --strict
