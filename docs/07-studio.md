[Build manual](../README.md) · 7 of 7

# Print an image

[Open Studio](https://simon-jonas-buehrer.github.io/carbon-typewriter/) to preview a PNG or JPEG under 30 MiB. Your browser processes the image locally. For machine control, open [the board](http://carbon-ax15.local/) after [commissioning](06-service.md) and select the same image there.

1. Match the machine pitch, use single spacing and set columns and lines inside your measured margins. Leave room for a final advance. Turn Lock and automatic return off.
2. Start with **Economy** for a 1,200-strike limit. **Fine detail** enables Shift, overlapping marks and half steps with no ink cap. Enable lift separately. Change contrast, detail and darkness while inspecting the face at full size.
3. **Ink strikes** limits printed marks. The key limit also counts movement, modifiers and correction. Zero removes a limit. Detailed pages can take hours.
4. Tap the proof to zoom. **Save PNG** saves the preview. **A4 proof** opens the browser print dialog for saving a PDF at 100% on A4. **Save plan** exports coordinates and actions for inspection. The font and remaining ink are simulations.

Studio compares the shape of each character with the image. It follows edges with angled or upright strokes, tries pairs of different characters in shadows and adjusts each layer for the surrounding ink. Identical settings give a stable pattern on the same device. Browser fonts can differ.

### Layered symbols

With Overstrike on, Studio compares pairs at matching or overlapping positions, including diagonal half steps. It fits two characters at a time and limits each position to two different marks. It skips dead accents and machine commands.

- Test Code + W, U, X and V individually for `[`, `]`, `§` and `°` with normal advance. Only then select **Verified Code symbols**. Fine detail resets this option.
- With lift enabled and no ink cap, Studio can lift a plain character before adding a different one at the same spot. Verify this sequence on scrap before printing. The planner keeps adjacent marks clear of correction tape.
- To preview the full palette, select Fine detail first, then enable lift and Code symbols. Set residual ink to the measured value. These options are simulations until verified on your machine.

## Paper tests

Use scrap paper and the original keys first. Test each motion individually at the planned pitch. Enable only the corresponding flag in Local.h after a pass, then [reflash and test](06-service.md) a tiny pattern. The [AX-15 manual](https://manualsplanet.com/manualPdf/brother-ax-15.pdf) describes the motions on pages 12, 13 and 18. Verify the legends on your keyboard.

| Flag | Expected result |
|---|---|
| C7_HALF_TESTED | Space, then Code + Backspace moves to the halfway point. Two half backspaces equal one Backspace. |
| C7_SUB_TESTED | Code + 9 lowers one character by 1/12 inch. The next character returns to the baseline with normal advance. |
| C7_LIFT_TESTED | Type a letter, Backspace, Code + Correction, repeat the letter, then Space. Verify the carriage ends exactly one column past the original position. |

Lift uses correction tape on plain marks before any foreground overstrike. If the mark disappears completely or the carriage moves differently, leave lift off. Estimate the visible residue from the test strip. At 12 pitch, the smallest planned steps are 1/24 inch across and 1/12 inch down.

## Run a small test

Start at the left margin with the lid closed. Select ARM, then **Print image**. Keep the page visible and the device awake. Watch the paper and keep SAFE accessible. A detected unexpected key or lost connection interrupts the stream. A simultaneous identical key can go undetected. Confirmations check electrical contacts only. After a stop, select SAFE and inspect the page before starting another job.
