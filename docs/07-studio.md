[Build manual](../README.md) · 7 of 7 · [Wi-Fi setup](05-commission.md) · [Output checks](06-service.md)

# Use Carbon Studio

[Try the public preview](https://simon-jonas-buehrer.github.io/carbon-typewriter/) in a modern browser. For capture or printing, open [your board](http://carbon-ax15.local) and select the original file there. Conversion runs in your browser. Studio sends key actions over local Wi-Fi.

## Capture typing

Stay in **SAFE**. Keep the page open while typing. Compare **Detected keys** with the transcript and download both before reloading. **Use transcript** copies the text into the editor.

Backspace and Correction remove the last character in the transcript. Paper motion, overstrikes, dead keys and rapid chords can differ. Only the last 128 events remain in board memory. A capture gap means some events may be missing.

## Prepare a page

| Input | Settings |
|---|---|
| Text or UTF-8 TXT | Match columns to the margins and lines to the sheet. Tabs become four spaces. Lines wrap at the column limit. Edit unsupported characters. |
| JPEG, PNG or PDF | Choose a file under 30 MiB and select a page. PDF pages render as character art. Use TXT for readable small text. Match 10 or 12 pitch and six lines per inch. |

Select **Preview page** after changes. **Save plan** exports the planned actions for inspection. Keep your source file.

- **Ink limit** caps image and PDF marks. Start with dithering on and reduce darkness to save ribbon.
- **Key limit per page** blocks oversized jobs, including spaces, movement and modifiers. Zero disables either limit.
- **Lift highlights** estimates the faint mark left by correction tape. Try `i → Backspace → Code + Correction → i → Space` by hand on scrap. Compare ten samples with an untouched i. Check that the next mark lands exactly one column ahead. Set the residual percentage from what remains. Keep lift disabled if inconsistent. Each highlight costs six closures and uses tape.

## Print one sheet

1. Use a [commissioned board](06-service.md). Load paper at the left margin, release Shift Lock, disable Auto Return and close the lid.
2. Select **Print this page**. Keep one browser in the foreground with the screen awake. Wait eight seconds between jobs.
3. **Stop** ends the stream. SAFE inhibits further output. Inspect the last mark before restarting. There is no automatic retry or sheet change.

Avoid typing while printing. Carbon monitors the combined matrix during each stroke and stops on detected conflicts. A matching press can be invisible. The board cannot block manual keys or confirm a mark on paper.

[Back to Carbon](../README.md)
