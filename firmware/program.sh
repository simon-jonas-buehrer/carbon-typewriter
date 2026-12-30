#!/bin/sh
set -eu
cd "$(dirname "$0")"
cli=${ARDUINO_CLI:-arduino-cli}
board=esp32:esp32:esp32c3:CDCOnBoot=cdc,FlashSize=4M,FlashMode=dio,PartitionScheme=huge_app
python3 keys.py
python3 embed.py
out=build/capture
if [ -e Learn/Local.h ]; then out=build/commissioned; echo "Using local configuration" >&2; fi
case "${1:-build}" in
 build) "$cli" compile -b "$board" --output-dir "$out" Learn ;;
 ports) "$cli" board list ;;
 flash) test "$#" = 2 && test -n "$2" || exit 2
        "$cli" compile -b "$board" --upload --port "$2" Learn ;;
 monitor) "$cli" monitor -p "${2:?specify USB serial port}" -c baudrate=115200 ;;
 *) echo 'Use build, ports, flash PORT or monitor PORT' >&2; exit 2 ;;
esac
