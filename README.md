# Carbon · Brother AX-15

[Open Carbon Studio](https://simon-jonas-buehrer.github.io/carbon-typewriter/) · Preview text, photos and PDF pages in your browser. Printing requires the local board.

A single internal board for the Brother AX-15. Carbon connects in parallel with the original keyboard, reads all 17 lines and sends key events to a phone or computer over local Wi-Fi. The keyboard ribbons stay in place. A removable harness lets you unplug Carbon without undoing the solder joints.

**Current build · C7 RC2.** Five populated boards ordered. The supplied firmware learns keys and hosts Carbon Studio. Print previews work without hardware. Driving keys requires a separately commissioned build. Wireless printing, live scan compatibility, internal power and closed-case fit still need bench tests. Leave the switch on **SAFE**.

![Carbon RC2 top assembly with the two keyboard sockets on the left, USB at the top and power at the bottom](hardware/ax15/C7-RC2/Assembly.svg)

## Build manual

| Step | Result |
|---|---|
| [01 · Buy the parts](docs/01-parts.md) | The correct factory-assembled board, three JST plugs and wires without a crimp tool |
| [02 · Check the fit](docs/02-fit.md) | Place the paper model in the right-hand bay and measure each cable route |
| [03 · Wire the keyboard](docs/03-wiring.md) | Identify P8 and P9, label the leads and check each joint |
| [04 · Qualify power and signals](docs/04-power.md) | Decide whether this machine can safely run Carbon |
| [05 · Program and learn](docs/05-commission.md) | Flash the board on USB, test it standalone, then capture the keyboard |
| [06 · Troubleshoot and rebuild](docs/06-service.md) | Diagnose problems, disconnect the retrofit or reproduce the design |

[07 · Use Carbon Studio](docs/07-studio.md) for live transcripts, text, images, PDF pages and ribbon settings. Try it now with `python3 hardware/ax15/C7-RC2/preview.py` and open [the preview](http://127.0.0.1:8175/).

**While waiting for the boards** print [Fit.pdf](hardware/ax15/C7-RC2/Fit.pdf) at actual size, measure the cable routes with string and prepare the [shopping list](docs/shopping.csv). You can program the loose board before opening the machine. Do not connect it to the typewriter until the electrical checks pass.

## At the bench

[Numbered photo locator](docs/points.html) · [Printable wiring diagram](docs/wiring.svg) · [Continuity sheet](docs/commission.csv) · [Studio preview](hardware/ax15/C7-RC2/Preview.html)

Open the HTML files from a local copy of this repository so the photographs and controls load. The Markdown pages work directly on GitHub. Keep USB and the machine harnesses physically separate. A mains-powered typewriter can retain hazardous energy after unplugging. Have a qualified technician handle access to the power circuitry and all live measurements.

## Project files

- [C7 RC2](hardware/ax15/C7-RC2/) contains the only KiCad design, its generator, carrier, production exports and [ESP32-C3 firmware](hardware/ax15/C7-RC2/Learn/).
- [Reordering](hardware/ax15/C7-RC2/reorder/README.md) records the approved physical orientation and the limits of automatic placement checks.
- [Controller research](hardware/ax15/research/Brother.md) separates photo evidence from hypotheses about the B482207-2 controller.
- [Carbon Studio](docs/07-studio.md) converts photos, text and PDF pages locally. [PDF.js license](hardware/ax15/C7-RC2/vendor/PDF-LICENSE.txt).

Simon Jonas Bührer · 2026. [MIT license](LICENSE) for the code.
