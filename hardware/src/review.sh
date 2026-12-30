#!/bin/sh
set -eu
cd "$(dirname "$0")"
sh build.sh
sh export.sh
"$KICAD_PYTHON" check_headers.py "${KICAD_FOOTPRINT_DIR:-${KICAD_CLI%/MacOS/kicad-cli}/SharedSupport/footprints}"
uv run --with gerbonara --with shapely python check_fab.py > Fabrication.txt
cat Fabrication.txt
uv run --with manifold3d --with trimesh --with reportlab python mount.py
shasum -a 256 AX15-C7-RC2-Gerbers.zip BOM.csv CPL.csv AX15-C7-RC2.kicad_pcb > SHA256SUMS
python3 assembly.py
"$KICAD_PYTHON" margins.py >Margins.txt
