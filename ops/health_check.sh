#!/usr/bin/env bash
# 打 /healthz 看服务活着没
set -euo pipefail
PORT="${1:-8765}"
curl -sf "http://127.0.0.1:${PORT}/healthz" >/dev/null && echo "healthy" || { echo "unhealthy"; exit 1; }
