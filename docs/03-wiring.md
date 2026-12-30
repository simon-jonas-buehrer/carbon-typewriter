[Build manual](../README.md) · 3 of 7 · [Next → Power](04-power.md)

# Wire the keyboard

> [!WARNING]
> Unplug mains and USB. Have the low-voltage controller isolated and verified de-energized. Work on the removed controller with **all Carbon plugs disconnected**. These photos show the B482207-2. Stop if your board differs.

## Orient the board

Keep the ribbon sockets at the top. On the [component side](photos/controller.jpg), P9 is left and P8 is right. Flip left to right to see the solder side below. Confirm pin 1 on each socket by continuity. The two plugs fit either header, so label them **J8** and **J9** first.

![Solder side with P8 at upper left and P9 at upper right](photos/solder.jpg)

## P8 → J8 · eight wires

Read **left to right**. A1 goes to J8 pin 1, A2 to pin 2, through A8 to pin 8. Leave the lower row of nine resistor joints untouched.

![Eight P8 socket joints individually circled and labeled A1 to A8](photos/P8.png)

## P9 → J9 · nine wires

B1 goes to J9 pin 1, through B9 to pin 9. Leave the lower row of ten resistor joints untouched.

![Nine P9 socket joints individually circled and labeled B1 to B9](photos/P9.png)

## Prepare the harness

With Carbon component side up and USB at the top, J8 is upper left and J9 lower left. **Pin 1 is at the top of each plug.** On the loose, unpowered board, trace every lead to its matching A or B test hole with a meter. Mark both ends. Unplug before soldering.

![Pin order on the Brother solder side and Carbon component side](wiring.svg)

| Plug | Solder now | Keep long for later | Unused |
|---|---|---|---|
| J8 | 1–8 | 10 and 12 for Shift | 9 and 11 |
| J9 | 1–9 | 10 and 12 for Code | 11 |

Insulate every spare end separately. The [four modifier branches](06-service.md#shift-and-code) go inside the harness after mapping. They add no solder joints to the controller.

## Solder and test

1. Record adjacent-pad resistance before wiring on a copy of the [worksheet](commission.csv). Existing components can give a reading between pins.
2. Anchor each bundle to a fixed support with a slack loop. Trim each lead, strip 1–2 mm and lightly tin it.
3. Start at A1. Heat the wire and existing joint together with a clean fine chisel tip. Add just enough solder to wet both. Remove the tip and hold still. If it fails to wet promptly, stop and let it cool.
4. Inspect for loose strands and bridges. Verify continuity to the correct plug cavity and compare adjacent readings with the baseline. Repeat one wire at a time through A8, then B1–B9.
5. Secure the wires clear of moving parts and sharp edges. Reconnect the original keyboard ribbons. Keep all Carbon plugs isolated until the next checks pass.

[Next → Verify power and signals](04-power.md)
