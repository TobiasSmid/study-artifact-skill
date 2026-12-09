#!/usr/bin/env bash
# Build dist/study-artifact.skill (a zip with the skill folder at the top level).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
rm -f dist/study-artifact.skill
find study-artifact -name __pycache__ -prune -exec rm -rf {} +
zip -qr dist/study-artifact.skill study-artifact -x '*.DS_Store'
echo "dist/study-artifact.skill: $(du -h dist/study-artifact.skill | cut -f1)"
