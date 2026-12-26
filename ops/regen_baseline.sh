#!/usr/bin/env bash
# 重新生成基线快照
set -euo pipefail
cd "$(dirname "$0")/.."
python -m skillprobe baseline --preset release --out baselines/v1.json
echo "baseline regenerated"
