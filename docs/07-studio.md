# 07 · Carbon Studio

[Build manual](../README.md) · [Wi-Fi and learning](05-commission.md) · [Enable and test output](06-service.md)

Use a modern browser on a phone, tablet or computer. The ESP serves the app over local Wi-Fi. It does not register as an AirPrint or system printer. Files are converted in the browser. Only key actions go to the board.

## Try it without hardware

```sh
cd hardware/ax15/C7-RC2
python3 preview.py
```

Open [the local preview](http://127.0.0.1:8175/). Try a short sentence, a high-contrast portrait and one page of [Fit.pdf](../hardware/ax15/C7-RC2/Fit.pdf). The paper template must be printed at actual size on a regular printer for fitting. The Studio conversion is only a rendering exercise. Opening Preview.html directly also works for pictures and text. PDF needs HTTP.

## Pick a workflow

| Goal | Steps |
|---|---|
| Type on paper and save a copy | Stay in SAFE, keep Studio open and type normally. Compare the transcript with **Detected keys**. Download both before reloading. |
| Reprint a passage | Choose **Use transcript**, edit command labels and mistakes, then preview. |
| Print a document | Paste text or choose UTF-8 TXT. Set columns within the physical margins and lines within the sheet. Tabs become four spaces. Long lines wrap at the column limit. Unsupported glyphs need editing. |
| Make a picture | Choose a JPEG, PNG or PDF under 30 MiB. Pick a page. PDF pages become character pictures. Use TXT for small readable text. Select 10 or 12 pitch to match the machine. The conversion assumes six lines per inch. |
| Operate one key | In the timing panel select a mapped physical key and Plain, Shift or Code. Test on scrap. Some commands change machine settings. The mechanical selectors remain manual. |

The transcript models key presses. Backspace and Correction remove the last character in this approximation. Paper movement, dead keys, overstrikes and the actual correction result can differ. The board retains only 128 recent events in RAM. A hidden tab, heavy network activity, ambiguous chords and fast repeats can lose input.

## Balance detail and ribbon use

Start with lift off and dither on. Preview a small crop first. Reduce darkness or lower **Ink limit** to keep the darkest marks. Zero removes the cap. This limit applies to image and PDF ink marks. Spaces, returns, modifiers and tape actions still take time. Set **Key limit per page** to block any page above your total closure budget, including text, modifiers and movement. Zero disables the limit. Reduce rows or columns and preview again if over budget. Time is a lower bound.

**Lift highlights** estimates a faint mark left by correction tape. The proposed sequence is `i → Backspace → Code + Correction → i → Space`. That is five actions and six contact closures. It may consume both ribbons or move incorrectly. Try ten samples by hand alongside an untouched i and blank paper. Check the next column after each. Set residual ink to the observed darkness relative to the untouched i. If the effect is inconsistent, leave lift off. The estimate does not measure tape consumption. Output requires both the Code branch and a separate lift qualification.

## Print one sheet

1. Only use a [commissioned board](06-service.md). Load paper at the left margin, release Shift Lock, turn off automatic return and check line spacing. Keep the lid closed.
2. Preview again after each change. Check page, missing mappings, number of marks and closures. Save the plan for inspection. Keep the source file for edits.
3. Use one foreground browser and keep the screen awake. Confirm **Print this page**. Wait eight seconds before another job. The browser sends one action at a time. Acknowledgement verifies scan feedback, never a mark on paper.
4. **Stop** ends the stream. Use SAFE for a hardware inhibit when safely accessible. A closure already in progress can finish. Inspect the paper after any interruption. There is no automatic retry, paper feed or page advance.

The reader watches the combined electrical matrix during output. Unexpected contacts can stop a job. Normal transcription pauses during a commanded hold. An identical manual press is indistinguishable and the parallel harness cannot suppress a real keystroke. Avoid typing while printing.

## Validation plan

First compare all physical keys against the log. Then test single strokes, modifiers, interruption, a full text line, a return and a small grayscale strip. Save the map, timing, browser model and paper samples together. Calibrate the glyph darkness and correction sequence from those samples before relying on long jobs. Test each target phone or computer for local login, PDF rendering and foreground operation.
