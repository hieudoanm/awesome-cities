#!/usr/bin/env bash
# Syntax-check every shell script and data pipeline python file.
set -euo pipefail

cd "$(dirname "$0")/.."

for f in scripts/*.sh packages/apps/native/desktop/macos/scripts/*.sh; do
  bash -n "$f" && echo "ok: $f"
done
python3 -m py_compile packages/data/scripts/*.py
echo "ok: python compilation"
