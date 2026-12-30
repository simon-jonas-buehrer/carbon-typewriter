#!/bin/sh
# Keep the verified order immutable while regenerating a test copy.
set -eu
cd "$(dirname "$0")"
: "${KICAD_PYTHON:?Set KICAD_PYTHON to Python with pcbnew}"
: "${KICAD_CLI:?Set KICAD_CLI to kicad-cli}"
shasum -a 256 -c SHA256SUMS
python3 reorder/check.py
work=$(mktemp -d)
echo "Rebuilding in $work"
cp -R src/. "$work/"
cp -R reorder order *.kicad_pro "$work/"
(cd "$work" && sh review.sh)
for f in BOM.csv CPL.csv; do cmp "order/$f" "$work/$f"; done
cmp connections.csv "$work/connections.csv"
echo "Placement, parts and pad records match. Review the generated copper in $work."
