# 06 · Service and controlled output tests

[Build manual](../README.md) · [First boot](05-commission.md) · [Studio](07-studio.md)

**Hardware validation is pending.** The distributed firmware cannot drive contacts. Keep this version until a technician has verified the [electrical limits](04-power.md), the map, the lid interlock, stable startup and shutdown, and the physical SAFE gate. Confirm actual scan pulses with suitable instruments. Only a single active-low drive bank is supported for output.

## Enable in stages

1. Save the map. Remove all three machine plugs before every USB session. In `hardware/ax15/C7-RC2/Learn/Local.h` define the following only after qualification. The example assumes **P9 drives**. Use 8 instead if P8 is the measured drive bank. Do not guess from the number of pins.

```cpp
#define C7_COMMISSIONED 1
#define C7_SCAN_BANK 9
#define C7_SHIFT_BRANCH 0
#define C7_CODE_BRANCH 0
#define C7_LIFT_TESTED 0
```

2. Repeat the [USB flash procedure](05-commission.md) with Local.h present this time. Remove USB. Reconnect with power isolated. Use a technician-supervised setup with SAFE accessible and all hazardous parts guarded. Never reach into a running machine. Start in SAFE, open Studio, confirm scan and map, then select ARM. Re-select SAFE and ARM after reset or a fault.
3. On scrap use **Tap once** with a learned plain letter. Expect exactly one mark and one advance. Inspect the measured closure and release. Wait eight seconds between jobs. Try Space, then Return with room to move. Stop for repeats, missed marks, drifting margins, hot components, resets or scan faults. Start with 85 ms hold, 320 ms rest and 1100 ms Return delay. Increase rest for slow mechanics. Shorten hold only after measuring repeats.
4. Validate the stop path with a short string. SAFE must inhibit subsequent closures. Test distinct physical activity between strokes under supervision. Inspect the last mark before restarting. Never deliberately jam the carriage. No software can retract an action already accepted by the machine.
5. For simultaneous modifiers, isolate power. Use the exported Shift L cell P8/P9 pair to branch those two existing wires to J8 positions 10 and 12 respectively. Repeat for Code on J9 positions 10 and 12. For example, a hypothetical Shift L result of P8.3 × P9.7 would put a branch of A3 in J8.10 and a branch of B7 in J8.12. Use your own result. Keep each branch separate, insulated and strain relieved. Leave position 11 empty. Check [Harness.csv](../hardware/ax15/C7-RC2/Harness.csv) and verify continuity to each mapped endpoint. Never short the two sides together. Enable only the corresponding verified branch flag, reflash and test one chord at a time.
6. Test the [lift sequence](07-studio.md) by hand before considering the lift flag. Confirm the correction ribbon engages, the residual tone is useful and the next column is correct. After enabling, try one highlight on scrap. Keep the flag zero if any detail differs.

## Recovery

| Symptom | Action |
|---|---|
| No USB port | Unplug the machine harnesses, use a data cable and repeat BOOT/RESET. |
| Network lost | Check the router address, then reboot on SAFE and look for the setup network. |
| Reader faults or extra letters | Stop, isolate, remove Carbon and establish that the original machine works. Check adjacent solder joints, pin order and wire strain. |
| Job interrupted | Select SAFE. Check paper, margins and the last completed character. Prepare a new preview of only the remaining work. |
| Revert to reading | Move Local.h outside Learn, reflash standalone and verify output stays disabled. |

## Reproduce the software checks

Run in the board folder with Python 3, uv, C++17 and the Arduino tools installed.

```sh
python3 keys.py
c++ -std=c++17 test.cpp -o /tmp/carbon-read && /tmp/carbon-read
c++ -std=c++17 test_stroke.cpp -o /tmp/carbon-write && /tmp/carbon-write
uv run --python 3.12 --with quickjs python test_page.py
sh test_firmware.sh
shasum -a 256 -c SHA256SUMS
python3 reorder/check.py
```

For an optional PDF smoke test use Node 22 with `@napi-rs/canvas` installed and run `node test_pdf.mjs`. This renders Fit.pdf and verifies the resulting image plan against an 80-mark cap.

The simulated scans and two isolated firmware builds do not establish physical compatibility. See [board review](../hardware/ax15/C7-RC2/Review.md) before regenerating hardware. Preserve the original manufacturing files.
