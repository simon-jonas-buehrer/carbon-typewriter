# AX-15 B482207-2 · measurement log

[Interactive solder-side guide](../../../docs/points.html) uses the local 19.57.02 photo.

## Trace hypothesis

The component views (1) and (2) show RA1 marked 9x103J and eight brown-black-orange-gold resistors by RA8. The underside shows the P9 fanout toward RA1 and the [74LS145](https://www.ti.com/lit/ds/symlink/sn74ls145.pdf). P8 appears to pass through the resistor bank toward the CPU. Test the following model on the disconnected board using Continuity.csv.

    decoder open collector ─ P9 ─┬─ original key ─┬─ P8 ─ ~10 kΩ ─ CPU input
                                └─ mux pair ─────┘

RA1 likely provides nine 10 kΩ pulls. Verify the common rail and RA8 separately. The position of a pull-up relative to a series resistor matters. If the receiver has a 10 kΩ pull-up after a 10 kΩ series resistor, even an ideal switch to ground gives 2.5 V at 5 V. Check against a real key before accepting a model. No CPU port or connector order is proven.

## First measurements · 20.11 photo set

The M3900 dial appears to be on 20 V DC. Labels below refer to the three P1 joints in the lower right of the upright solder-side photograph with keyboard sockets at the top. Top means nearest P2, bottom nearest the PCB edge. Probe positions are provisional because the tips partly overlap.

| Photo suffix | Red | Black | Display |
|---|---|---|---|
| 20.11.18 | Middle | Top | −0.44 V |
| 20.11.18 (1) | Middle | Bottom | −0.44 V |
| 20.11.18 (2) | Top | Bottom | 0.00 V |
| 20.11.18 (3) | Top | Middle | +0.44 V |

The differences agree within display resolution. No pair demonstrates an operating DC rail. Equal potentials do not establish continuity. Simon also reports 0 V at Q1. Reference pin, operating state and timing after power-off are unknown. The orange/red/black harness appears to run from the separate transformer and capacitor board to P1. No polarity or current capability assigned.

Simon confirmed a keyboard lid switch. With the keyboard disconnected, its normal state may be absent. Power interruption and a scanned logic input are distinct hypotheses. A scanned contact alone would not normally remove the regulator output. Keep lid sensing functional and never emulate or bridge it. Reserve LINE and PITCH selector contacts as well. Compare the detached passive keyboard with the lid in its normal open and closed positions and the selectors fixed. Exclude changed pairs from the printable key map. The mux model still requires powered waveform verification by a qualified technician. Keep J4 empty.

## Powered photos · 20.23

Simon reports the lid switch was unpressed throughout. Power was present in that state. Its effect on printing is unknown. The earlier near-zero readings likely came from an unpowered machine. Both blue ribbons are visible in the powered set.

| Photo suffix | Region | DC display | Interpretation from apparent probe positions |
|---|---|---:|---|
| 20.23.37 (1) | Q1 | −3.12 V | Output minus input |
| 20.23.37 | Q1 | −8.03 V | Common minus input |
| 20.23.38 | Q1 | +4.91 V | Output minus common |
| 20.23.38 (1) | Q1 | −8.81 V | Conflicts with apparent output to common position |
| 20.23.38 (2) | P1 | +0.01 V | Unresolved contact or state |
| 20.23.38 (3) | P1 | −8.03 V | Likely top minus bottom |
| 20.23.38 (4) | P1 | −18.81 V | Likely top minus middle |

The first three satisfy 4.91 − 8.03 = −3.12 V. This supports a working 5 V regulator. The lower-right P1 group in the solder view could be common, +18.81 V and +8.03 V from top to bottom. That predicts 10.78 V between middle and bottom, incompatible with 0.01 V if measured there in the same state. Tip locations are blurred. Do not assign harness polarity from this table. Confirm continuity to Q1 on the isolated, discharged board before deciding on a tap.

4.91 V is within HCT supply limits. This does not measure the keyboard waveform. Retain the separate converter concept for the ESP32-C3. At the observed drop, an extra 300 mA drawn through Q1 would add 0.936 W of dissipation. No extra measurements on exposed energized circuitry are requested.
