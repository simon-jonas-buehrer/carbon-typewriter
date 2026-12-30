#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if [ -z "${SDKROOT:-}" ] && [ -d /Library/Developer/CommandLineTools/SDKs/MacOSX15.4.sdk ]; then export SDKROOT=/Library/Developer/CommandLineTools/SDKs/MacOSX15.4.sdk; fi
c++ -O3 -std=c++17 route.cpp -o "$tmp/router"
python3 board.py "$tmp/router"
python3 placement.py
"$KICAD_PYTHON" fill.py
"$KICAD_CLI" pcb drc --all-track-errors --exit-code-violations -o DRC.txt AX15-C7-RC2.kicad_pcb
"$KICAD_PYTHON" verify.py
"$KICAD_CLI" pcb render --width 1200 --height 1200 --quality basic --zoom .92 -o Board.png "AX15-C7-RC2.kicad_pcb"
"$KICAD_CLI" pcb render --side bottom --width 1200 --height 1200 --zoom .92 -o Back.png "AX15-C7-RC2.kicad_pcb"
