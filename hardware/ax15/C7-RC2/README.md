# Carbon C7 RC2 · AX-15 keyboard learner

**Engineering hold.** Read [the release review](Review.md) before using the files. The first five assemblies have been ordered. Hardware testing is pending. C7 measures 83 × 70 mm with 6 mm extra antenna overhang. [Fit template](Fit.pdf) · [Assembly plan](Assembly.svg) · [Offline preview](Preview.html)

## What changed

The original keyboard stays plugged into P8 and P9. The same 17 taps feed the write switches and three 3.3 V [SN74LV165ADR](https://www.ti.com/lit/ds/symlink/sn74lv165a.pdf) parallel-in shift registers. Each snapshot latches all lines together. The seven spare inputs encode a fixed alternating signature. This detects many serial faults but does not prove the harness is attached. U10 reads P8, U11 reads P9.1–8 and U12 reads P9.9. GPIO0 loads, GPIO7 clocks and GPIO1 reads QH via 1 kΩ. These three service pads are now occupied. No 5 V keyboard line connects directly to an ESP32 GPIO.

Each sensor input is specified for 0–5.5 V, typical 1.7 pF and leakage up to 1 µA under the datasheet conditions. At 3.3 V the guaranteed thresholds are ≤0.99 V and ≥2.31 V. At 10 kΩ, an additional 1.7 pF alone gives roughly 39 ns to 90% in a first-order model. Wiring, copper, switch capacitance and source impedance add to this. A high level tolerated by the reader may still overdrive the analog switches. The design does not measure analog voltage. The direct inputs rely on actual valid pull-ups and sufficiently fast edges. RC2 has a 470 kΩ pull-down on every line. Use SAFE with all machine plugs removed for USB programming.

## Before installation

1. Review [the earlier power analysis](../research/Engineering.md) and [machine evidence](../research/Brother.md). No schematic ERC, isolation proof, actual scan capture, thermal validation or physical fit test has been completed. Preserve the lid interlock. The carriage does not move with the switch released. Never simulate an unknown contact or sweep the live matrix.
2. Print Fit.pdf at 100%. Check the 50 mm bar, four 3.2 mm holes, insulating carrier, screw clearance, plastic ribs, keyboard and carriage travel, actuator, cables and antenna. The old carrier does not fit. Leave the switch reachable. The drawing is a provisional envelope.
3. Require full top assembly of all 98 references across 25 stock numbers, including all connectors, controls, and USB shield tabs. The service pads remain bare. Require manual placement confirmation, no automatic approvals. J8/J9 face left, pin 1 top. J7 faces bottom, pin 1 left. U10–U12 pin 1 upper left. Check all SOICs, Q1–4 single lead up, U4 antenna overhang and USB shell alignment. See the [approved JLCPCB view and reorder checks](reorder/README.md).
4. Get two labeled factory-crimped PHR-12 pigtails and a PHR-3 separately. Follow Harness.csv. During learning leave J8/J9 cavities 10 and 12 disconnected and insulated. These extra pairs are only for future modifier injection. After mapping they can be spliced into the harness by a cable supplier. No soldering is intended on C7.
5. C7 shares ground. Never connect J7 directly to P1 or the motor rail. Have isolation, supply capacity and fuse protection verified before installation. Confirm J7.1 protected nominal 8 V, J7.2 common, J7.3 logic M5 4.5–5.5 V. Verify all scan lines remain within GND to M5 including startup and motor events. Verify under load that idle lines are biased, switch closures are recognized and sensing does not degrade timing. Keep mains work with a qualified technician.

## First session

With all three machine harnesses disconnected, and SW3 on SAFE, use USB-C and Arduino CLI with esp32:esp32 3.2.1. Run from this directory.

    sh program.sh ports
    sh program.sh flash /dev/cu.usbmodemYOURPORT
    sh program.sh monitor /dev/cu.usbmodemYOURPORT

If needed hold BOOT, tap RESET and release BOOT. Record the per-device Wi-Fi password printed every three seconds. The default build is capture only. Run `sh program.sh build` to generate the merged binary. A full flash can erase credentials and calibration. Use normal sketch uploads for updates. Disconnect USB before attaching the verified machine wiring. Keep SAFE selected. Never use old relay firmware.

With the case closed and paper in place, join Carbon-AX15 using the password. Open http://192.168.4.1 on one phone or Mac. This is a local access point with HTTP, limited to one station. Keep its password private. A connected client can see key events. The device keeps the latest 128 events in volatile memory. Reloading starts a fresh transcript. Network credentials, device password and key map persist in NVS. Save text and map downloads before leaving.

- Confirm a scan is present and no sync faults accumulate. Active low is the starting assumption. Toggle polarity only on SAFE. The estimated period comes from sampled edges and may miss pulses. No scan or persistent ambiguity means stop and inspect the signals.
- Select Learn next or any key. Auto-advance is optional. Hold that physical key for roughly 0.2 s, release, then wait for Saved. Wait for a complete release between keys. Mapping times out after 15 s. Remap a key by selecting it again. Both Shifts may share a contact. Verify on paper with real keys before trusting each label.
- The 61 positions follow the supplied 15.22.34 photo. LINE and PITCH are separate mechanical selectors, outside the key prompts. Green functions share keys. Worn legends, the bilingual accent layer, switch functions and Shift Lock behavior need real confirmation. The page assumes German output. The transcript treats correction and backspace as deleting one character. It cannot track actual carriage motion, overstrikes, dead keys, margins or missed strikes. Ambiguous chords are discarded. Rapid repeats may merge. Suggestions come only from words previously typed on the page. There is no automatic typing of suggestions.
- Keep learning separate from ordinary transcription. Reset the transcript after calibration. Parallel taps can filter duplicate digital events only. They cannot suppress the OEM keyboard. Leave unidentified and sensor contacts unmapped.

## Output and checks

The distributed build is read-only. See [first boot](../../../docs/05-commission.md), [controlled output](../../../docs/06-service.md) and [Studio](../../../docs/07-studio.md). The commissioned version accepts individual mapped keys, verified modifier branches and browser-planned pages. Electrical feedback cannot guarantee printing or distinguish an identical manual stroke.

Run sh review.sh from the repository with KiCad 9 KICAD_PYTHON and KICAD_CLI set. The final filled board, rather than intermediate router messages about plane returns, determines connectivity. Margins.txt sums trace and via resistance per net, with no credit for planes. The junction estimates use 50 °C ambient with 62.9/100/150 °C per watt for sensitivity only. Bench-test radio bursts and closed-case temperature. The 3.3 V linear regulator remains a thermal risk at sustained high duty.

    c++ -std=c++17 test.cpp -o /tmp/carbon7-test && /tmp/carbon7-test
    python3 keys.py
    uv run --python 3.12 --with quickjs python test_page.py

The preview and firmware page are generated from page.html, studio.js and keys.py. Simulation covers both banks as scan sources, both polarities, repeated key holds and re-presses. This does not demonstrate timing on an actual typewriter.
