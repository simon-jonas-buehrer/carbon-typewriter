# Carbon · Brother AX-15

Turn photos into character portraits on a Brother AX-15. Plan the image in your browser, inspect individual strikes and send the result over Wi-Fi through the keyboard matrix.

**[Try Carbon Studio](https://simon-jonas-buehrer.github.io/carbon-typewriter/) · [Order files](hardware/order/) · [Solder photos](docs/03-wiring.md) · [First boot](docs/05-commission.md)**

> [!IMPORTANT]
> **Bench prototype.** The board and software pass offline checks. Fit, power, keyboard signals and printing on a real AX-15 remain unverified. The default firmware only reads. Keep the switch on **SAFE** and disconnect all three machine plugs before using USB.

![Carbon board with J8 and J9 at left, USB above and J7 below](hardware/Assembly.svg)

## Build manual

One assembled board, three removable cables and 20 planned connections on the Brother controller. The original keyboard ribbons stay plugged in. No soldering on Carbon.

| Step | What to do |
|---|---|
| [1 · Parts](docs/01-parts.md) | Order the assembled PCB and three prewired plugs. |
| [2 · Fit](docs/02-fit.md) | Check the right-hand bay using the [paper template](hardware/Fit.pdf). |
| [3 · Keyboard](docs/03-wiring.md) | Match 17 wires to the numbered P8 and P9 photos. |
| [4 · Power](docs/04-power.md) | Have a technician verify the rails and scan signals before connecting Carbon. |
| [5 · First boot](docs/05-commission.md) | Flash on USB alone, set up Wi-Fi and learn 61 keys. |
| [6 · Output](docs/06-service.md) | Test a single letter, then branch Shift and Code inside the harness. |
| [7 · Studio](docs/07-studio.md) | Preview an image, set ribbon use and print on paper. |

## Rebuild

[Download the source ZIP](https://github.com/simon-jonas-buehrer/carbon-typewriter/archive/refs/heads/main.zip) or clone the repository. See [hardware](hardware/) for KiCad and fabrication checks and [firmware](firmware/) for the ESP32-C3, web app and tests.

[MIT](LICENSE) · Simon Jonas Bührer
