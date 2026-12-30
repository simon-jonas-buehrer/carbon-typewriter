#!/bin/sh
# Compile both modes in isolation. Never upload or replace the distributed firmware.
set -eu
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
mkdir "$d/Learn"
cp Learn/Learn.ino Learn/Matrix.h Learn/CarbonWifi.h Learn/Stroke.h "$d/Learn/"
cp keys.py embed.py page.html studio.js program.sh "$d/"
cp -R vendor "$d/"
cd "$d"
sh program.sh build
cat > Learn/Local.h <<'CONFIG'
#define C7_COMMISSIONED 1
#define C7_SCAN_BANK 9
#define C7_SHIFT_BRANCH 1
#define C7_CODE_BRANCH 1
#define C7_LIFT_TESTED 1
CONFIG
sh program.sh build
