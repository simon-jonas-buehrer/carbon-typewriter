[Carbon](../README.md) / [Parts](01-parts.md) / 02 · Fit → [Keyboard wiring](03-wiring.md)

# Try the right-hand bay first

Face the typewriter as if typing. In the photograph below the controller is on the left, the platen is above and the loose keyboard plate is below. Try Carbon in the empty plastic bay on the **right**, with the two keyboard sockets pointing left. Keep the mechanism and lid switch intact.

![User-side view of the bay, posts, wires and metal rail](photos/bay.jpg)

## What the ruler photos establish

| Feature | Reading and implication |
|---|---|
| Side-to-side | The horizontal photo shows roughly 15 cm from the ruler zero to the outer wall. Zero is offset from the old PCB. This is a scale reference, not a measured clear span. |
| Front-to-back | The ruler shows roughly 9–10 cm from the wire bundle area to the front lip. Ribs and clips occupy part of that distance. |
| Height | The upright ruler gives an open-case reference. It does not show the lowest point of the reinstalled keyboard or lid. |
| RC2 | 83 × 70 mm of PCB plus 6 mm of antenna, hence an 83 × 76 mm body envelope before cables. Carrier 6 mm plus PCB 1.6 mm before parts or adhesive. |

![Horizontal ruler, opposite viewing direction, original controller at right](photos/width.jpg)

The width photo is taken from the opposite side. Keep the **physical bay** fixed when changing views.

![Vertical ruler near the loom and metal crossbar](photos/height.jpg)

## Make a reversible mock-up

1. Unplug the machine. Only inspect inside once a competent person has confirmed it is safe. Photograph the original wire routes and screws before moving anything.
2. Print [Fit.pdf](../hardware/ax15/C7-RC2/Fit.pdf) on A4 at 100%. Measure the 50 mm bar. Cut around the solid outline including the antenna. Leave the dashed plug and radio zones visible on a second copy.
3. Start near the controller side of the bay, clear of the molded posts and the existing cable bundle. Leave room for J8 and J9 on the left and J7 at the front. Reserve roughly 20 mm at each cable exit for the first trial, then use the actual plugs. Do not trap wires underneath the carrier.
4. The antenna points toward the metal rail in this orientation. Leave at least 15 mm around it free of metal and wiring, including the keyboard plate above it. Move or rotate the template if necessary. Check the [Espressif antenna guidance](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/pcb-layout-design.html). Plan to unplug the harnesses for programming. A case cutout is optional.
5. Place a **20 mm high cardboard dummy** on the template as a first trial. Refit the keyboard and cover gently without power. Stop on resistance. Repeat with the measured assembled height, including cable bends and fasteners. Check the normal motion envelope without forcing the carriage. Nothing may touch the mechanism or lid switch.
6. Measure A, B and power routes separately with string. P8 can be farther away than P9. Fill in the spaces below. Do not choose a permanent fixing until all checks pass.

| Trial | A / P8 | B / P9 | Power | Minimum vertical clearance | Antenna clearance |
|---|---|---|---|---|---|
| Measured mm | ___ | ___ | ___ | ___ | ___ |

The carrier has four posts matching Ø3.2 mm PCB holes. From the top-left PCB corner, measured right and down, the centers are (10, 2.9), (79, 3.4), (35, 65) and (64, 65) mm. Its blind pilot bores are Ø2.1 mm. Test fasteners in spare material, use insulating heads ≤5 mm across and prevent bottoming out. Secure to a clean, flat plastic area without drilling through the case. If the mount would sit on a rib, rock or obstruct a wire, change the mount before installing.
