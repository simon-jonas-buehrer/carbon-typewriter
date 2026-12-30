[Build manual](../README.md) · 6 of 7 · [Next → Studio](07-studio.md)

# Test one key before printing

Stay on the default firmware for capture alone. For output, first verify the [electrical checks](04-power.md), saved map, interlock and SAFE switch. The firmware requires a measured **active-low** scan with one drive bank.

## Enable one plain key

1. Disconnect all three machine plugs. Create `firmware/Learn/Local.h` locally. Set the bank to **8** if P8 drives or **9** if P9 drives. Replace the placeholder before compiling.

```cpp
#define C7_COMMISSIONED 1
#define C7_SCAN_BANK REPLACE_WITH_MEASURED_BANK
#define C7_SHIFT_BRANCH 0
#define C7_CODE_BRANCH 0
#define C7_LIFT_TESTED 0
#define C7_HALF_TESTED 0
#define C7_SUB_TESTED 0
```

2. Repeat the [USB flash](05-commission.md) with Local.h present. Remove USB. Reconnect only with power isolated. Arrange a guarded, technician-supervised test with SAFE accessible. Never reach inside a running machine.
3. Load scrap paper, close the lid, confirm a stable scan in SAFE, then select ARM. In **Machine timing & single keys**, send a plain letter with **Tap once**. Start at 85 ms hold, 320 ms rest and 1100 ms Return delay. Expect one mark, one advance and a clean release. Wait eight seconds between jobs.
4. Test Space and Return with room for movement. Check that SAFE stops the next action and a different manual key between strokes interrupts a short job. Stop for repeats, missed marks, heat, resets or faults.

## Shift and Code

These keys already use the keyboard matrix. The extra switches let Carbon hold one while pressing a second key. **Make the four splices in the harness. No more Brother joints.**

With power removed and the harness disconnected, read the two pairs in your exported map. For each pair, P8.n means wire An and P9.m means wire Bm.

| Learned key | Splice into its A wire | Splice into its B wire |
|---|---|---|
| Shift L | J8 pin 10 | J8 pin 12 |
| Code | J9 pin 10 | J9 pin 12 |

Keep each original conductor continuous. Never join A to B. Insulate each splice, add strain relief and check continuity. Keep both pin 11 wires and J8 pin 9 isolated. Enable the corresponding branch flags one at a time, reflash and test one chord. Leave each special motion disabled until its [paper test](07-studio.md) passes.

## Recovery

- **Unexpected action** — Select SAFE. Inspect the last mark. Re-arm through SAFE only after the cause is understood.
- **Original keyboard fails** — Isolate power, disconnect Carbon and insulate loose plugs. Check the Brother joints for bridges.
- **Return to capture** — Remove Local.h and reflash on USB alone.

[Next → Use Studio](07-studio.md)
