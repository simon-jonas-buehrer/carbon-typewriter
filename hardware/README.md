# Carbon hardware · C7 RC2

[Build manual](../README.md) · [Order the board](../docs/01-parts.md) · [Check placement](reorder/) · [Cable pinout](Harness.csv)

| Top | Bottom |
|---|---|
| ![Top bare PCB](Board.png) | ![Bottom bare PCB](Back.png) |

The [KiCad board](AX15-C7-RC2.kicad_pcb) is generated from [source](src/). The [order folder](order/) holds the matching Gerbers, BOM and CPL. No separate schematic or schematic ERC is available. See [DRC](DRC.txt), [copper and paste checks](Fabrication.txt) and [thermal estimates](Margins.txt). Physical testing is still required.

## Check the published files

Run from the repository root with Python 3 and shasum.

```sh
(cd hardware && shasum -a 256 -c SHA256SUMS && python3 reorder/check.py)
python3 docs/wiring.py
```

## Rebuild from source

Use a POSIX shell, C++17, Python 3, uv and KiCad 9.0.4 with the footprint libraries and Python bindings. On macOS, adjust the application path if needed.

```sh
KICAD=/Applications/KiCad/KiCad.app/Contents
export KICAD_CLI="$KICAD/MacOS/kicad-cli"
export KICAD_PYTHON="$KICAD/Frameworks/Python.framework/Versions/3.9/bin/python3"
sh hardware/rebuild.sh
```

On Linux set KICAD_CLI to the absolute path of kicad-cli, KICAD_PYTHON to a Python executable with pcbnew and KICAD_FOOTPRINT_DIR to the footprint library directory.

The script prints a temporary build directory. It checks DRC, connector lands, placement, the carrier and the plotted geometry against the published order. ZIP hashes can differ because KiCad writes timestamps. The published files stay untouched.

[Controller traces](research/Brother.md) · [Bench measurements](research/Measurements.md) · [Component references](research/Engineering.md)
