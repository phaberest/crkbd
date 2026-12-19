#!/bin/sh
# Redraw keymap.svg and keymaps_corne.pdf; same container locally and in CI
# so fonts and renderer match.
set -eu
repo=$(cd "$(dirname "$0")/../.." && pwd)
keymap=keyboards/holykeebs/corne/keymaps/phaberest

# keymap-drawer 0.23 changes the output: bump on purpose, with the drawings
docker run --rm -v "$repo":/repo -w /repo -e SOURCE_DATE_EPOCH=0 \
  python:3.12-slim-trixie sh -c "
    apt-get update -qq &&
    apt-get install -qq -y --no-install-recommends librsvg2-bin \
      fonts-liberation fonts-dejavu-core >/dev/null &&
    pip install -q --root-user-action=ignore keymap-drawer==0.22.1 &&
    python .github/scripts/draw_keymap.py $keymap &&
    chown $(id -u):$(id -g) $keymap/keymap.svg $keymap/keymaps_corne.pdf"
