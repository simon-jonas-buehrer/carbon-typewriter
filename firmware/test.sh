#!/bin/sh
# Test both modes in isolation, without an upload.
set -eu
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
# Older Apple linkers cannot read the latest SDK stub format.
sdk=/Library/Developer/CommandLineTools/SDKs/MacOSX15.4.sdk
if [ -z "${SDKROOT:-}" ] && [ -d "$sdk" ]; then export SDKROOT="$sdk"; fi
for test in test test_stroke; do
    c++ -std=c++17 "$test.cpp" -o "$d/$test"
    "$d/$test"
done
mkdir "$d/Learn"
cp Learn/Learn.ino Learn/Matrix.h Learn/CarbonWifi.h Learn/Stroke.h "$d/Learn/"
cp test_page.py keys.py art.js page.html studio.js program.sh "$d/"
cd "$d"
python3 keys.py
uv run --python 3.12 --with quickjs python test_page.py
sh program.sh build
cat > Learn/Local.h <<'CONFIG'
#define C7_COMMISSIONED 1
#define C7_SCAN_BANK 9
#define C7_SHIFT_BRANCH 1
#define C7_CODE_BRANCH 1
#define C7_LIFT_TESTED 1
#define C7_HALF_TESTED 1
#define C7_SUB_TESTED 1
CONFIG
sh program.sh build
