# Brother B482207-2 · reconstructed circuit

Evidence from the 19.57, 20.11, 20.23 and 20.27 photos in im. This is a functional reconstruction. Exact firmware, hidden connections, transformer windings, rectification, fuse ratings and actuator harness endings remain unresolved. Treat all trace assignments as provisional until checked by continuity.

## Power

    Separate transformer / supply board, P16 harness
      ├── orange  ≈8.03 V  ── P1 ── Q1.1  AN7805  Q1.3 ── ≈4.91 V logic
      ├── black   common   ── P1 ── Q1.2                    C3 bypass
      └── red     ≈18.81 V ── P1 ── perimeter distribution, likely actuators

In the straight solder-side 20.27.07 image P1 is top black, middle red, bottom orange by alignment with the component side. Q1 pads are top output, middle common, bottom input. The light copper path from the bottom P1 pad turns left below the large FG joint and enters the input region. The middle P1 pad routes outward. The upper pad appears to share common copper with the regulator return. Do not use FG or the heatsink as a reference. The small capacitors near P1 require leg-by-leg confirmation.

20.27.07 (2) clearly reads AN7805 and shows pin numbers. The [78-series pinout](https://media.digikey.com/pdf/Data%20Sheets/Panasonic%20Semiconductors%20ICs%20PDFs/AN78xx%28F%29%20Series.pdf) and 4.91 − 8.03 = −3.12 V support this interpretation. The [earlier reading log](Measurements.md) also contains −8.81 and +0.01 V with ambiguous probe contact. The predicted red/orange difference is 10.78 V. Neither conflicting reading proves that difference. The power supply was active with the lid switch unpressed.

## Logic and peripherals

| Block | Most likely path and evidence |
|---|---|
| CPU | [M50747-712SP, 64-pin diagram p.177](https://bitsavers.trailing-edge.com/components/mitsubishi/melps/1989_Mitsubishi_Single-Chip_8-Bit_Microcomputers.pdf#page=177). Pin 1 VCC, 32 VSS, 28 reset, 29/30 oscillator beside XT1 |
| Reset | #2 marked M51953 by CPU and XT1. [Voltage supervisor family](https://elparts.mekweb.eu/ds/M51953B.pdf). Confirm suffix, timing capacitor and pin 28 connection |
| Scan | Four traces toward [74LS145](https://www.ti.com/lit/ds/symlink/sn74ls145.pdf) inputs 12–15. CPU port P4 is a candidate. Decoder outputs 1–7, 9–11 can sink lines. P9 has nine contacts and RA1 marked 9×103J. Check the common rail and which output is unused |
| Receive | P8, RA8 and eight apparent 10 kΩ series resistors lead toward the CPU. Eight tracks approach the input bank P5 on pins 33–40. Verify order and RA8 value. The resistor bank is not evidence of 10 kΩ pull-ups on the CPU side |
| Human interface | P8/P9 carry the passive keyboard. Treat lid, LINE and PITCH positions as reserved until mapped. LED1–4 and buzzer are separate board loads. No bypass |
| Drive | QA1, QA3 and QA4 appear M5286P, QA2 M5248P. [Four-channel sink drivers](https://www.alldatasheet.com/datasheet-pdf/pdf/83116/MITSUBISHI/M5286P.html) near P2 CA, P3 WH, P4 DC, P5, P6 CO and P7 LF. CA, WH and LF suggest carriage, wheel and line feed. P10 and P18 remain unassigned. Never inject here |

## What determines compatibility

An open-collector scan can work with bilateral switches. It does not guarantee a 5 V signal range. At 4.91 V supply a provisional 20% low limit is 0.982 V. Assuming 0.4 V decoder low, 10 kΩ pull at the connector and 360 Ω total switch resistance gives 0.557 V. Moving that same pull behind 10 kΩ of series resistance gives about 2.70 V. The latter would fail this model even with a physical key. Verify the actual topology. B9 has a different path through the 4066.

On a disconnected, verified de-energized board, the decisive continuity checks are P1 to Q1.1 and Q1.2, Q1.3 to CPU 1 and decoder 16, Q1.2 to CPU 32 and decoder 8, then P9 to decoder outputs and P8 through the resistors to CPU inputs. Record actual values in [the worksheet](Continuity.csv). A qualified technician must verify isolation, rail headroom, transients and actual receiver settling with real keys, unpowered and powered interfaces, modifiers, manual typing and resets. Keep mains inaccessible. [Electrical testing guidance](https://www.hse.gov.uk/pubns/indg354.pdf).
