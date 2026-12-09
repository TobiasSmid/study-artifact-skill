#!/usr/bin/env bash
# Build dist/study-artifact.skill: the skill folder plus the parts of Selective V2 a study page needs.
# (claude.ai saves skills of at most 200 files, so the icon SVGs, previews, fonts and React bundle stay in the repo only.)
set -euo pipefail
cd "$(dirname "$0")/.."
build=$(mktemp -d); trap 'rm -rf "$build"' EXIT
cp -r study-artifact "$build/"
ds="$build/study-artifact/assets/selective-v2"; mkdir -p "$ds/components"
cp selective-v2/{README.md,tokens.css,layout.css,icons.json,colors.json} "$ds/"
cp selective-v2/components/{bundle.css,scrollbars.js} "$ds/components/"
for d in selective-v2/components/*/; do n=$(basename "$d"); [ -f "$d/README.md" ] && mkdir -p "$ds/components/$n" && cp "$d/README.md" "$ds/components/$n/"; done
find "$build" -name __pycache__ -prune -exec rm -rf {} +
mkdir -p dist; rm -f dist/study-artifact.skill
(cd "$build" && zip -qr - study-artifact -x '*.DS_Store') > dist/study-artifact.skill
echo "dist/study-artifact.skill: $(unzip -l dist/study-artifact.skill | tail -1 | awk '{print $2}') files, $(du -h dist/study-artifact.skill | cut -f1)"
