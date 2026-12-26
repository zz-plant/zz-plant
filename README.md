# Small Type · 02

[Download the complete set](https://github.com/zz-plant/zz-plant/archive/refs/heads/smartfonts-v2.zip) · [First edition](https://github.com/zz-plant/zz-plant/tree/smartfonts-v1)

Unzip the folder, open **index.html** and choose a typeface to play with. The specimens work offline. Install the TTF files for desktop apps or serve the WOFF2 files on the web. Remove any earlier version of the same family first.

![The five specimens in Chromium](chromium.png)

| Typeface | Try typing | Desktop | Web |
| --- | --- | --- | --- |
| Selvedge | `~counterpoint counterpoint` | [TTF](Selvedge.ttf) | [WOFF2](Selvedge.woff2) |
| In the Pocket | `!5/16\|7/16!` | [TTF](InThePocket.ttf) | [WOFF2](InThePocket.woff2) |
| At Your Expense | `Opt out. Contact support.` | [TTF](AtYourExpense.ttf) | [WOFF2](AtYourExpense.woff2) |
| As Of | `feminism@2002` | [TTF](AsOf.ttf) | [WOFF2](AsOf.woff2) |
| Says Who | `Our seamless, world-class service` | [TTF](SaysWho.ttf) | [WOFF2](SaysWho.woff2) |

The typefaces use OpenType contextual alternates and color layers. Keep each command in a single uninterrupted line, enable `calt` and use a light background. The demo controls change plain text and show sources. All transformations happen in the fonts. Copying, searching and assistive technology generally encounter the original text. Include a plain-language explanation wherever a visual annotation matters.

## Selvedge

Eight threads run through each tile. The letter and incoming state choose the crossing, motif and next state. Change the first character and follow the difference along the band. The loom accepts ASCII letters, digits, spaces and . , ! ? after a tilde. A semicolon stops it. This is a one-dimensional ribbon.

## In the Pocket

Each cell represents one step. Red means both rows hit. Underlines group four steps and a top bar marks the start. These are silent diagrams. The delimiters keep ordinary fractions and dates intact.

* `!5/8!` distributes five hits across eight steps, starting on the first. Hit j falls at floor(j × steps / hits), counting from zero. Use 2–16 steps and 1–steps hits.
* `!5/8>2!` rotates two places to the right. Use 0 through steps minus one.
* `!3/8|5/8!` stacks two patterns of equal length.
* `!3:4!` aligns pulses on a common grid. Both counts must be 2–8 and their least common multiple at most 32.
* `plays X..o+x--X.x.o.x.` draws a manual row. X, x and o are accents of decreasing strength. Plus is conditional, dash is a hold and period is a rest.

## At Your Expense

A red stamp interprets one of 27 familiar instructions. The green number counts phrase matches in the current shaping run, saturating at #6+. A line break, font change or unsupported character may reset it. It counts recognized wording only. The stamps offer editorial readings and cannot determine actual obligations or time spent.

## As Of

Type a lowercase topic followed by @ for a timeline. The ticks run from 2001 through 2026. Append four digits for the latest entry recorded by that calendar year. The year inside brackets is when the selected wording first appears in the sample. No earlier entry means no gloss. The 2026 snapshot is partial.

The [December 2026 English release](https://ism.wiki/releases/2026-12/en.ndjson) supplies 404 topics with 2,224 recorded wordings. The other 32 articles lacked definitions. The font uses the first seven words or fewer of normalized heads, rendered in lowercase ASCII. Multiple changes within one year resolve to the last recorded entry that year. The interactive page links each record to the corresponding English Wikipedia revision. [history.json](history.json) lists dates, revision IDs and fragments. Democracy adds three editorial summaries from v1. They are dated snapshots, not claims about the first appearance of a wording.

Credit to ism.wiki and the English Wikipedia contributors at the linked revisions. Wikipedia-derived text is attributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Consult the source histories for authors and complete definitions.

## Says Who

Open the phrase drawer to try 31 editorial prompts. Edit [style.json](style.json) to compile a different house style. Both editorial fonts recognize lowercase, initial capitals and uppercase at ASCII word boundaries. Use short ASCII prompts and non-overlapping lowercase phrases. Add a regression case when adding a phrase. These prompts are questions for an editor, including when the language describes a patient.

## Rebuild

Run from this folder with Python 3.12. All required source fonts and data are included.

```sh
python -m pip install fonttools==4.61.1 brotli uharfbuzz
python build.py
python test.py
python specimen.py
```

To regenerate the archive index, run `python archive.py en.ndjson` with the linked release. The importer checks its checksum. For browser regressions, install Python Playwright, Chromium and WebKit, then run `python visual.py`. Set CHROME to use a local Chromium executable. The tests exercise the controls, compare rendering with contextual alternates disabled, check narrow layouts and capture [Chromium](chromium.png) and [WebKit](webkit.png) specimens. Desktop app support varies.

## Font credits

The derivatives replace layout tables, add drawings and contextual rules, and rename the families. They target these examples and do not retain all original language shaping features. Fonts are distributed under SIL OFL 1.1. Build and test scripts are also available under that license.

* [DM Mono Project Authors](OFL.txt) for Selvedge and In the Pocket.
* [Barlow Project Authors](barlow-condensed-license.txt) for At Your Expense.
* [Lora Project Authors](lora-license.txt) for As Of.
* [IBM Corp.](ibm-plex-sans-license.txt) for Says Who.
