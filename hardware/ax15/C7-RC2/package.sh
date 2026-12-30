#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 reorder/check.py
shasum -a 256 -c SHA256SUMS
grep -q 'Found 0 DRC violations' DRC.txt
grep -q 'Found 0 unconnected pads' DRC.txt
grep -q '^#define C7_COMMISSIONED 0$' Learn/Learn.ino
test ! -e Learn/Local.h
sh program.sh build
rm -f AX15-C7-RC2-REVIEW.zip
zip -q AX15-C7-RC2-REVIEW.zip AX15-C7-RC2-Gerbers.zip AX15-C7-RC2.kicad_pcb AX15-C7-RC2.kicad_pro AX15-C7-RC2-carrier.stl BOM.csv CPL.csv connections.csv Harness.csv SHA256SUMS README.md DRC.txt Board.png Back.png Fit.pdf Assembly.svg Preview.html Review.md analyze_scan.py Fabrication.txt Margins.txt program.sh page.html keys.py Learn/Keys.h Learn/Page.h Learn/Matrix.h Learn/Stroke.h Learn/CarbonWifi.h studio.js embed.py vendor/* preview.py test_stroke.cpp test_firmware.sh Learn/*.ino firmware/Learn.ino.merged.bin test.cpp test_page.py test_pdf.mjs
unzip -tq AX15-C7-RC2-REVIEW.zip
