[Carbon](../README.md) / 01 · Parts → [Fit](02-fit.md)

# Buy the harness for one AX-15

The three white **board headers** are part of the assembly order. You need the mating **wire housings** and contacts. Buy **JST PH, 2.00 mm pitch**. XH, GH, ZH, SH and 2.54 mm jumper sockets will not fit. Check the [JST PH drawing](https://www.jst-mfg.com/product/pdf/eng/ePH.pdf) if buying elsewhere.

## Easiest option · three finished pigtails

Choose **single-ended JST PH 2.0 mm female plugs with wires installed**. No loose contacts or extra housings are needed. The ruler photos show about 15 cm across the bay and 9–10 cm front to back. The route from the far keyboard socket and around the board may exceed 20 cm. Order **30 cm** for each lead, then dry-fit with string before trimming. These are estimates. Allow a service loop and keep clear of the carriage.

| Quantity used | Cable | Supplier |
|---|---|---|
| 2 | 12-pin, 30 cm, 26 AWG | [CableTime Switzerland](https://cabletime.ch/p/3010-10-stueck-jst-ph2-0-kabelstecker-2-0mm-2-3-4-5-6-7-8-9-10-12) lists packs of ten. Select 12 pin, 30 cm, single-ended. |
| 1 | 3-pin, 30 cm, 24 AWG | [3-pin PH pigtail](https://www.ebay.com/itm/175361235880). Check delivery to Switzerland. |

Check keying and pitch against the actual board before use. Follow [the cavity numbers](03-wiring.md) regardless of wire colors. J8 uses 1–8 and J9 uses 1–9. Reserve 10 and 12 on both for later mapping. Insulate each unused end separately, including J8.9 and both pin 11 leads. Never join the spare ends. Label J7 by measured continuity before using it. See [power qualification](04-power.md).

## Alternative · assemble your own plugs

[Download the three-line CSV](shopping.csv). Quantities below include spares for one machine. All links go to DigiKey Switzerland.

| Buy | Manufacturer part | How it is used |
|---:|---|---|
| 3 | [JST PHR-12](https://www.digikey.ch/en/products/detail/jst-sales-america-inc/PHR-12/608598) | Two 12-way housings for J8 and J9, one spare |
| 2 | [JST PHR-3](https://www.digikey.ch/en/products/detail/jst-sales-america-inc/PHR-3/527357) | One 3-way housing for J7, one spare |
| 25 | [JST ASPHSPH24K305](https://www.digikey.ch/en/products/detail/jst-sales-america-inc/ASPHSPH24K305/6009459) | Black stranded 24 AWG leads, 304.8 mm, socket on both ends. Use 17 for the keyboard and 3 for power. Five spare. |

The distributor listed the leads at about CHF 8 for 25 before VAT and shipping. Check current pricing and stock. No loose terminals or crimping pliers are needed. The contacts click into the empty housings. These are individual wires, so label both ends.

**Measure before buying.** Lay string from each joint to its plug along the actual protected route. Include a service loop, strain relief and the length lost cutting off one terminal. Buy a longer custom harness if any route approaches 300 mm. Do not assume one lead can make two wires. Use both halves only if each measured run fits.

[Print paired wire labels](wire-labels.html) before cutting. The ruler photos show a bay roughly 150 mm across. A 305 mm lead gives routing room for the proposed right-side placement. The photos do not establish the path under the controller or around the mounting posts. Keep one full lead per connection until you have checked the path. Dry-fit the plug first, label both ends, then cut only the Brother end. Reserve four uncut leads for modifier branches and one spare.

## Which wire should I use?

The original [harness design](../hardware/ax15/C7-RC2/Harness.csv) calls for flexible 28 AWG on the keyboard and 24 AWG for power. The single-supplier list above substitutes the available 24 AWG jumpers on the signal lines. They fit PH but make a stiffer bundle. Test one wire for clearance and strain relief first. If it pulls on a joint, order the thinner loom below. Keep all wires as short as the actual route permits. Recheck scan levels with the final loom.

For the least work, send this specification to a cable assembler. Replace the lengths with your string measurements.

> Three single-ended JST PH harnesses, genuine contacts crimped to the matching conductor and insulation diameter. Stranded copper, labeled on both ends. One PHR-12 loaded only in cavities 1 through 8, A1 through A8, 28 AWG. One PHR-12 loaded only in cavities 1 through 9, B1 through B9, 28 AWG. One PHR-3 loaded 1 RAW, 2 GND, 3 M5, 24 AWG. Far ends individually insulated for field trimming. Supply continuity and pin order check. No commoned wires.

## Reserve four contacts for Shift and Code

For the later [modifier tests](06-service.md), reserve four spare leads. If ordering a custom loom, request four extra loose single-ended PH leads. Leave these contacts out of the shells until the actual key map is known. The additional wires join the loom near Carbon, so this step requires no soldering on the Carbon board. Use insulated three-way splices rated for the actual wires, or have the cable assembler make the four branches from the verified map. If two branches share a line, specify one junction sized for all conductors. Never force two wires into one contact.

## Other items

- USB-C **data** cable, fine marker or numbered sleeves, small heat-shrink, low-profile insulated cable anchors and ties.
- Temperature-controlled iron, small chisel tip, electronics flux, fine solder, wick, fine stripper, tweezers, magnifier, eye protection and fume extraction. Avoid plumbing flux.
- Multimeter with continuity and resistance modes. Arrange qualified isolated scope measurements and suitable branch protection before installation. The fuse rating depends on measured loads and the wiring.
- Optional [insulating carrier](../hardware/ax15/C7-RC2/AX15-C7-RC2-carrier.stl), nylon hardware and a removable mounting method. Test on a print before selecting screw length.

## If you also need a PCB

The original order includes five top-assembled boards. For a repeat, read the [production record](../hardware/ax15/C7-RC2/reorder/README.md) first. For a new quote, submit only the [Gerbers](../hardware/ax15/C7-RC2/JLCPCB/AX15-C7-RC2-Gerbers.zip), [BOM](../hardware/ax15/C7-RC2/JLCPCB/BOM.csv) and [CPL](../hardware/ax15/C7-RC2/JLCPCB/CPL.csv). Use 83 × 70 mm, two-layer FR-4, 1.6 mm, 1 oz, top assembly. Require 98 positions, 25 part numbers and manual confirmation. Keep the 6 mm antenna extension free. The review ZIP includes unrelated material for fabrication and should stay local.
