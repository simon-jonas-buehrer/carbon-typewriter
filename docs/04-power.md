[Build manual](../README.md) · 4 of 7 · [Next → First boot](05-commission.md)

# Verify power and keyboard signals

> [!CAUTION]
> **No internal power tap has been verified.** Leave J7, J8 and J9 unplugged until a qualified technician has checked isolation, protection, spare current and scan levels. SAFE inhibits output only. Never connect USB with any machine plug attached.

## Identify Q1 with power removed

Find the three-legged AN7805 next to C3 on the [component side](photos/regulator.jpg). Trace the printed pin numbers to the back by continuity. These circles identify **possible measurement points only**. Leave the large round joint and the red P1 group untouched. P1 may carry about 19 V.

![Q1 candidate points marked with question marks. Red P1 group must be avoided.](photos/Q1.png)

[Full solder-side photo](photos/power.jpg) · [Measurement log](../hardware/research/Measurements.md) · [Circuit notes](../hardware/research/Brother.md)

With Carbon facing up and USB at the top, J7 runs **left to right**. Mark the plug by continuity, regardless of wire color.

| J7 | Candidate on this AX-15 | Technician must confirm |
|---|---|---|
| 1 · RAW | Q1.1 bottom | Protected nominal 8 V input with spare capacity for Carbon’s buck converter |
| 2 · GND | Q1.2 middle | Isolated logic common, including continuity to 74LS145 pin 8 |
| 3 · M5 | Q1.3 top | Regulated logic supply, 4.5–5.5 V, including continuity to 74LS145 pin 16 |

## Acceptance checks for the technician

1. Establish mains separation, stored-energy safety and suitable [isolated test methods](https://www.hse.gov.uk/pubns/indg354.pdf). A grounded scope clip can short an unknown rail. Preserve protective earth and the lid interlock.
2. Check both supplies through startup, movement and shutdown. Record current margin, ripple, sequence, droop and temperature under motor and radio peak loads. Select protection at the source for the measured load, fault current and wire gauge. Keep RAW and M5 separate.
3. Measure all 17 keyboard lines at idle and with keys held. Require 0 to M5, at most 5.5 V. At 3.3 V the [reader](https://www.ti.com/lit/ds/symlink/sn74lv165a.pdf) requires lows ≤0.99 V, highs ≥2.31 V and transitions ≤100 ns/V. Record drive bank, polarity and pulse widths. A multimeter or firmware capture cannot verify edges.
4. Only after qualification, isolate power and attach the three wires to the verified protected nodes. Check for bridges, polarity and voltage at the loose plug before mating. Power down for every plug change. Repeat signal and thermal checks with the final harness, board on SAFE and USB removed.

**Stop if any check fails or remains unknown.** Leave Carbon disconnected. You can still [test the loose board over USB](05-commission.md) and use the public preview.
