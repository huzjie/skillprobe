#!/usr/bin/env bash
# 归档账本（只追加）：把 journal.jsonl 复制到 baselines/history/ 并保留原文件
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p baselines/history
stamp=$(date +%Y%m%d-%H%M%S)
if [ -f data/journal.jsonl ]; then
  cp data/journal.jsonl "baselines/history/journal-$stamp.jsonl"
  echo "archived -> baselines/history/journal-$stamp.jsonl"
else
  echo "no data/journal.jsonl"
fi
