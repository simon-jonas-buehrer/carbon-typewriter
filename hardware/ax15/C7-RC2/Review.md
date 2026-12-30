# Carbon AX-15 · C7 RC2 review

**Prototype ordered. Electrical validation pending.** The USB build learns keys only. Preserve the original keyboard and lid switch.

## File checks

- KiCad DRC reports zero violations, zero disconnected pads and zero footprint errors. Custom lands are board-defined. No independent schematic ERC has been performed.
- Gerbonara and Shapely reconstruct all 72 named nets from exported copper and 370 plated holes or slots. All 392 paste openings fit exposed copper. See Fabrication.txt. Three narrow same-net gaps were bridged, and the ground via beside R14 was moved.
- The corrected carrier has four posts verified from the reloaded STL against the actual NPTH drills. Print Fit.pdf at 100%. Check plug removal, switch access and lid travel. Use insulating hardware with heads at most 5 mm across. Leave 15 mm free around the antenna.
- Board.png and Back.png show bare boards. Assembly.svg is an orientation guide with approximate bodies. The reviewed artwork includes the service legend, return arrow and rear QWERTZILLA illustration. Check polarity against the pads.
- Arduino compilation passed. Host tests passed 131,072 masks, 288 scan cases and the 61-key layout. A successful signature cannot detect every upstream wiring fault. Experimental sending now requires two sampled visits to the commanded pair. This cannot prove physical printing. Keep commissioning disabled.

## Electrical gates

Have a qualified technician verify isolated low-voltage supplies, protection and spare current before connecting anything. The J7 nominal 8 V and regulated 5 V inputs remain hypotheses. Check startup, motor peaks, voltage droop, Wi-Fi bursts and enclosure temperature. Margins.txt sums trace resistances across branches and estimates regulator junction temperature for assumed 50 °C ambient and 62.9, 100 and 150 °C/W. These calculations cannot establish actual temperatures. USB is a service port without dedicated ESD clamps.

Measure both banks over complete cycles with a scope. Capture idle, key held, startup and carriage movement. Require levels within ground to M5 and at most 5.5 V, guaranteed logic thresholds and edges within [TI operating conditions](https://www.ti.com/lit/ds/symlink/sn74lv165a.pdf) at 3.3 V, maximum 100 ns/V. Retest under harness loading. Slow or floating lines require interface changes. Verify scan timing, modifier contacts, masking and release on the bench before attempting output.

### RC2 measurement and learning

R38–R54 are factory-placed [470 kΩ 1% pull-downs](https://jlcpcb.com/partdetail/0603WAF4703T5E/C23178). No service plugs required. At 1 µA of reader leakage the maximum resistor drop is 0.475 V. This calculation excludes switch leakage and contamination. At 5 V each adds about 10.6 µA. A 10 kΩ pull-up would retain about 98% of its original level, a 100 kΩ pull-up only 82%. Real source impedance is unknown. Verify all zeroes during standalone USB testing and recheck levels with the harness. Only the USB interface should be connected during programming. Do not connect a PC or grounded scope to an unverified machine.

1. Flash the included learning build with SAFE selected. Leave J7, J8 and J9 unplugged. Use Wi-Fi and Raw scan CSV to check the alternating signature and low idle inputs. A passing signature alone cannot prove that U10 and U11 work.
2. Before attaching any reader, have a technician check the actual machine rails and signals using isolated equipment. A multimeter cannot establish rise times. If necessary use a separate breakout of the disconnected tap loom. After qualification compare loaded waveforms at the labeled A1–A8 and B1–B9 plated test points. The service G pad is board common. Keep the lid interlock intact.
3. With USB removed, verified machine plugs installed and SAFE selected, save one idle CSV and one per held key or modifier. Cancel learning before recording. The recorder pauses normal event processing. Run python3 analyze_scan.py idle.csv shift.csv to compare sampled periods, gaps and pair counts. Narrow pulses may be missed. This does not measure analog voltage or rise and fall time.
4. Learn one physical key at a time and export the map. The onboard switches address 72 single cells, with two additional dedicated contact pairs requiring verified modifier wiring. Readback observes the combined matrix during output. Experimental output suppresses normal event transcription during the hold and rejects detected conflicts. Identical simultaneous keypresses are indistinguishable. Passive taps cannot block physical keys. Validate release, ghosting and reset behavior before any output use. Retain the map backup before reflashing.

## JLCPCB quote checklist

Use only AX15-C7-RC2-Gerbers.zip, BOM.csv and CPL.csv from this directory. Select two layers, 1.6 mm FR-4, 1 oz external copper, green mask, white legends, lead-free HASL and top assembly. Request manual confirmation before production.

1. Verify 83 × 70 mm and four 3.2 mm mounting holes. Request [fixture clearance](https://jlcpcb.com/help/article/pcb-assembly-fixtures) for U4 extending 6 mm beyond the top. Confirm no rail overlaps the antenna.
2. [Match every component](https://jlcpcb.com/help/article/component-matching-guidelines-for-pcba-orders). Require 98 populated positions from 25 stock numbers including USB shell anchors, buttons and JST headers. Catalog availability does not reserve stock. Confirm assembly price including any fixture charges.
3. Compare the [placement file](https://jlcpcb.com/help/article/pick-place-file-for-pcb-assembly) against Assembly.svg. J8/J9 open left with pin 1 at top. J7 opens down. U4 pin 1 sits at the upper left land. Verify U10–12 pin 1 upper left, U5 tab left, Q1–4 single lead up and D1 polarity. Stop on missing connectors, unclear rotation or unapproved substitutes.
4. Order precrimped harnesses separately. JLCPCB assembly does not include the looms or printed carrier in these files.

The original and corrected previews were compared on 30 December 2026. See the [order record](reorder/README.md).
