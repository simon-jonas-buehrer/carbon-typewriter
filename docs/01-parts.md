[Build manual](../README.md) · 1 of 7 · [Next → Fit](02-fit.md)

# Order one assembled board

First check the [fit template](../hardware/Fit.pdf) and the [electrical requirements](04-power.md). This prototype has no verified internal power tap yet.

## JLCPCB

Download the [project ZIP](https://github.com/simon-jonas-buehrer/carbon-typewriter/archive/refs/heads/main.zip) and extract it. Use only these three files from [hardware/order](../hardware/order/).

| Upload | File |
|---|---|
| PCB | [Gerbers](../hardware/order/AX15-C7-RC2-Gerbers.zip) · keep this ZIP intact |
| Assembly parts | [BOM.csv](../hardware/order/BOM.csv) |
| Placement | [CPL.csv](../hardware/order/CPL.csv) |

Choose **83 × 70 mm**, two layers, 1.6 mm FR-4, 1 oz copper, green mask, white legends and lead-free HASL. Select top-side assembly and request placement confirmation. Check all **98 placements and 25 part numbers** against the [orientation guide](../hardware/reorder/). Verify the three headers, USB-C, buttons and switch are included. Ask for fixture clearance for the 6 mm antenna overhang.

## Cables for one machine

Buy **JST PH 2.00 mm female plugs with wires already installed**. Allow 30 cm per run. Measure along the protected route before cutting. For double-ended cables, keep one plug and cut near the far plug. No crimper needed.

| Quantity | Cable | Use |
|---|---|---|
| 2 | [12-pin PHR-12](https://ghentaudio.com/products/phr-12-harness) | J8 and J9 · flexible 26–28 AWG preferred |
| 1 | [3-pin PHR-3](https://ghentaudio.com/products/phr-3-harness) | J7 · 24 AWG power |

The linked harnesses use flexible 24 AWG wire. Check bundle clearance and strain relief. A 26 AWG keyboard cable fits the wiring plan. For 26 AWG power leads, verify actual current, voltage drop and fuse protection first.

## Bench kit

USB-C data cable, paper, ribbon, labels, heat-shrink, cable anchors, fine soldering tools, eye protection, fume extraction and a multimeter. Use an [insulating carrier](../hardware/AX15-C7-RC2-carrier.stl) and nylon fasteners. A qualified technician needs appropriate isolated instruments for the electrical checks.

[Next → Check the fit](02-fit.md)
