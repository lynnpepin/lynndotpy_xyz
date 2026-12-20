#!/bin/sh
# Render the /slop/ card SVGs in this folder to 752x320 WebP in static/img/projects/slop/.
# Usage: tools/slop/render.sh [path-to-firefox-binary]
set -e
cd "$(dirname "$0")"
FIREFOX="${1:-/Applications/Firefox.app/Contents/MacOS/firefox}"
OUT=../../static/img/projects/slop
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$OUT"
for svg in *.svg; do
  name="${svg%.svg}"
  "$FIREFOX" --headless --no-remote --profile "$TMP" --window-size=752,320 \
    --screenshot "$TMP/$name.png" "file://$PWD/$svg" >/dev/null 2>&1
  magick "$TMP/$name.png" -strip -quality 92 "$OUT/$name.webp"
done
