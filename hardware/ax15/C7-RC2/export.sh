#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 reorder/check.py
cli=${KICAD_CLI:-kicad-cli}
board=AX15-C7-RC2.kicad_pcb
python3 assembly.py
"${KICAD_PYTHON:-python3}" verify.py
"$cli" pcb drc --all-track-errors --exit-code-violations -o DRC.txt "$board"
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
"$cli" pcb export gerbers --use-drill-file-origin --subtract-soldermask --layers F.Cu,B.Cu,F.Paste,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts -o "$out/" "$board"
"$cli" pcb export drill --drill-origin plot --excellon-separate-th --excellon-oval-format route -o "$out/" "$board"
python3 - "$out" <<'PY'
import sys,zipfile
from pathlib import Path
files=list(Path(sys.argv[1]).glob('AX15-C7*'))
assert len([p for p in files if p.suffix=='.drl'])==2
assert set('.gtl .gbl .gts .gbs .gtp .gto .gbo .gm1'.split())<=set(p.suffix.lower() for p in files),files
with zipfile.ZipFile('AX15-C7-RC2-Gerbers.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(files):
        if p.suffix!='.gbrjob':z.write(p,p.name)
PY
