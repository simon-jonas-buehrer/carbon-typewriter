[Carbon](../README.md) / [Keyboard](03-wiring.md) / 04 · Electrical checks → [Commission](05-commission.md)

# Where power might come from

**No internal power tap has been cleared.** The meter photographs support a regulator hypothesis. They do not establish isolation, spare current, fuse protection or ripple. Leave the three J7 wires disconnected until a qualified technician verifies all of these. Never run Carbon from USB while any machine harness is attached. SAFE disables injection only. It does not disconnect the electrical inputs.

![Brother Q1, front marked AN7805, leads labeled 1 2 3 next to capacitor C3](photos/regulator.jpg)

Q1 is the three-legged AN7805 next to C3. Read the printed 1, 2 and 3 on the component side. The **preferred places to investigate** are its existing solder fillets on the reverse, physically separate from P1's higher voltage. Use a continuity meter to identify the same legs through the board. Do not use a color, the regulator tab, a frame connection or the large solder blob as ground.

![Solder-side detail showing Q1 and P1 at lower right](photos/power.jpg)

[Zoom in on Q1](points.html) and select **Q1 · verify only**. The candidate row lies just left of the large round joint. The far-right triple is P1. Its middle wire may carry about **18.81 V**. Leave P1 alone.

| Carbon J7 with USB at top | Expected node | Candidate in this photo only | Required evidence |
|---|---|---|---|
| 1 · left · RAW | Protected nominal +8 V | Q1 leg 1, bottom | Trace to regulator input, check protection and spare capacity under radio and motor load |
| 2 · center · GND | Logic return | Q1 leg 2, middle | Trace to 74LS145 pin 8 and CPU VSS, establish isolation |
| 3 · right · M5 | Regulated logic rail, 4.5–5.5 V | Q1 leg 3, top | Trace to 74LS145 pin 16 and CPU VCC, qualify output and sequencing |

The 8.03 V and 4.91 V readings fit this interpretation. Other readings conflict. See [measurement log](../hardware/ax15/research/Measurements.md), [circuit notes](../hardware/ax15/research/Brother.md) and the [continuity worksheet](../hardware/ax15/research/Continuity.csv). RAW feeds Carbon's buck converter. M5 powers the machine-side switching logic. Do not bridge them, feed the ESP from Q1 output or use the motor supply.

## Technician handoff

- Verify mains separation, safe access and de-energization before continuity checks or soldering. A grounded scope clip can short a floating rail. Use suitable isolated measurement equipment. Never defeat protective earth. See [HSE service guidance](https://www.hse.gov.uk/pubns/indg354.pdf).
- Establish baseline rail extrema, temperature and ripple during startup, idle, motor operation and shutdown. Reproduce Carbon's measured peak demand on a protected bench setup. Check simultaneous rail behavior and temperature inside the enclosure. Specify branch protection at the source for the actual load, fault current and wire. Stop if the supply margin is unknown.
- Check idle, pressed and released waveforms on all 17 lines **before** connecting the board. Include startup and shutdown. Keep analog switch signals within 0 to M5, no more than 5.5 V. At 3.3 V the [reader](https://www.ti.com/lit/ds/symlink/sn74lv165a.pdf) needs valid lows ≤0.99 V and highs ≥2.31 V with transitions no slower than 100 ns/V. Verify the actual logic rails. A meter or digital CSV cannot prove these limits.
- Only after qualification, with all sources removed and safe, prepare the PHR-3, mark cavity 1 and attach the three protected branches to the verified nodes. Label both ends. Verify wiring and polarity at the unplugged pigtail before mating. Check for shorts, then test with the assembly on SAFE. Compare signals and behavior again under load at A1–A8 and B1–B9. If the machine misbehaves, disconnect and investigate. Never remap around an electrical fault.
- Restore all covers and the lid interlock before ordinary use. If the power checks fail, stop the internal installation. The USB-only bench procedure remains available with **all** machine plugs removed.

| Record | Idle | Motor + Wi-Fi | Startup / off | Accepted by |
|---|---|---|---|---|
| RAW min / max, ripple | | | | |
| M5 min / max, ripple | | | | |
| Temperature and current headroom | | | | |
| Scan low / high, ns/V, pulse width | | | | |
