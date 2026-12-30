[Carbon](../README.md) / [Fit](02-fit.md) / 03 · Keyboard → [Power](04-power.md)

# Solder only on the Brother controller

**17 keyboard wires, two removable plugs.** The original ribbons stay connected in use. J7 remains disconnected for this entire chapter. Never solder with any power source attached. Unplug the mains cord and USB, have stored energy checked and work only on the removed, verified de-energized low-voltage controller. Leave the power supply to a technician. If the board differs from B482207-2, stop and trace it first.

## 1 · Establish the viewing direction

![Component side, P9 at upper left over the blue RA1 network, P8 at upper right over RA8](photos/controller.jpg)

With the black sockets at the **top** in this component-side photo, P9 is on the left and P8 on the right. The legends are upside down. Flip the board left-to-right, keeping the sockets at the top. The banks swap sides.

![Solder side, eight joints near the upper left edge and nine near the upper right edge](photos/solder.jpg)

**[Open the numbered photo locator](points.html)** from a local copy. Choose P8 or P9 and toggle the markers. The left bank is above a nine-joint resistor network. The right bank is above a ten-joint network. Use only the outermost socket rows. Do not solder to the blue resistor packs, CPU legs, ribbon contacts or Carbon test holes.

![Keyboard pin order and cable assignment diagram](wiring.svg)

| Solder photo, left to right | First joint | Last joint | Carbon, USB at top |
|---|---|---|---|
| Upper left, P8, eight joints | A1 | A8 | J8, upper left header, cavities 1–8 from top |
| Upper right, P9, nine joints | B1 | B9 | J9, lower left header, cavities 1–9 from top |

A and B are harness labels. Confirm the presumed first and last socket contacts by continuity against the component-side legends. If a legend disagrees, stop and correct the worksheet. Carbon schematic nets P1–P17 are signals. **Brother P1 is a separate power connector.**

## 2 · Make the two plugs

1. Print or save a working copy of [commission.csv](commission.csv). Label both ends of the individual wires A1…A8 and B1…B9. Add different permanent bands to the two plugs. They fit each other's sockets.
2. With the loose Carbon board unpowered, dry-fit a 12-pin PH plug into J8. Mark the cavity nearest the top edge with a dot. Do the same for J9. Looking into a loose plug from the opposite end reverses its apparent order.
3. **Finished pigtails** can go directly to step 4 after individually insulating the spare ends. Keep J8.10, J8.12, J9.10 and J9.12 long for later mapping. For **empty housings**, remove the plugs. Insert each precrimped contact from the wire side so its locking feature catches in the housing window. It should click and withstand a gentle tug. Do not force a misaligned terminal. Leave J8 positions 9–12 and J9 positions 10–12 empty. Shift and Code can be learned through the normal matrix. Cavities 10 and 12 are future parallel branches for holding modifiers during output.
4. Route and mark the free ends before cutting. Trim off any unused crimp, expose only about 1–2 mm of conductor and lightly tin. Keep insulation intact up to the joint. With the housing plugged into the **unpowered loose** Carbon, check continuity from each bare end to its matching A or B plated hole, labeled on the back. Unplug the harness from Carbon before soldering.

## 3 · Attach the leads

1. Photograph the original routing and record adjacent-pad resistance before adding wires. Support the controller without loading the sockets. Protect nearby plastic. Ventilate the work area, wear eye protection and use electronics flux.
2. Anchor each bundle to a stationary support near its destination, leaving a small slack loop. Place A1 against its existing solder fillet. Use a clean, tinned fine chisel tip to warm the fillet and wire together. Add only enough solder to wet both. Remove the tip and hold still until solid. Do not push wire through the hole or bend the connector pin.
3. If solder will not wet promptly, stop, let it cool and address oxidation or tip contact. Repeated heating can lift the old copper. Inspect under magnification. No loose strands, exposed tails past the joint or bridges.
4. Verify A1 end-to-end and compare the neighboring pads with the baseline. Finish A2–A8, then B1–B9, checking each as you go. Existing circuitry can give a resistance reading between pins. Investigate changes rather than relying on the continuity beeper alone.
5. Route leads away from sharp edges, screw bosses and moving parts. Arrange strain relief so unplugging loads the housing, never the solder. Recheck with the board seated. Leave both plugs isolated from Carbon and protected against accidental contact until the [electrical checks](04-power.md) pass.

**Recovery:** with power removed and the unit verified safe, unplug all three Carbon connectors and insulate each loose plug separately. A bridge on the Brother side still exists with Carbon removed. If the original keyboard fails, inspect and correct the taps before further use.
