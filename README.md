# Five small type experiments

[Download the set](https://github.com/zz-plant/zz-plant/archive/refs/heads/smartfonts-v1.zip), unzip it and open **index.html**. Edit any line. Copy it to a plain text editor to see what survived.

![Examples of all five typefaces](specimen.png)

These are standalone web fonts. OpenType contextual alternates draw the extra marks, so the examples work offline without scripts. Keep each example on one line with contextual alternates enabled. Annotations are visual only. Put essential information in the actual text.

## [In the Pocket](InthePocket.woff2)

Type `plays X..o+x--X.x.o.x.`. Each group of four steps starts with a vertical tick. Use `X x o` for loud, normal and soft hits, `+` for a conditional hit, `-` for a hold and `.` for a rest. Use one space after lowercase `plays`, then uninterrupted marks. This is a silent score. The plus sign leaves a decision to the performer.

## [Selvedge](Selvedge.woff2)

Type `~counterpoint counterpoint`. Each letter chooses the thickness, motif and ink. Each step turns the tile a quarter turn. Try inserting one character at the beginning. A semicolon ends the pattern. The alphabet includes ASCII letters, digits, spaces, periods, commas, question marks and exclamation marks.

## [Says Who](SaysWho.woff2)

Type `Our seamless, world-class service`. Thirteen editorial prompts question a claim or suggest a shorter word. To make your own edition, edit [style.json](style.json) and rebuild. Use plain ASCII phrase keys of at least two characters, with short ASCII notes. Avoid overlapping triggers.

## [At Your Expense](AtYourExpense.woff2)

Type `Self-service. Contact support.` or `Automatic renewal, opt out.` Twelve editorial glosses ask who picks up the work. Read them as commentary. They do not establish the terms of a contract.

## [As Of](AsOf.woff2)

Try `liberalism@2004`, then change the year to `2014` or `2024`. Try the same years with `democracy`. Each gloss paraphrases one emphasis in the opening definition of a dated English Wikipedia revision. These six snapshots omit much of each definition. They illustrate editorial changes and cannot establish when an idea first appeared.

| Entry | Year | Emphasis | Source |
| --- | --- | --- | --- |
| liberalism | 2004 | government defends liberty | [Revision 9039235](https://en.wikipedia.org/w/index.php?oldid=9039235) |
| liberalism | 2014 | liberty and equality | [Revision 640261363](https://en.wikipedia.org/w/index.php?oldid=640261363) |
| liberalism | 2024 | rights, liberty, consent | [Revision 1261970259](https://en.wikipedia.org/w/index.php?oldid=1261970259) |
| democracy | 2004 | citizens can change laws | [Revision 9010988](https://en.wikipedia.org/w/index.php?oldid=9010988) |
| democracy | 2014 | equal participation | [Revision 640278523](https://en.wikipedia.org/w/index.php?oldid=640278523) |
| democracy | 2024 | power rests with people | [Revision 1265626262](https://en.wikipedia.org/w/index.php?oldid=1265626262) |

Credit to the English Wikipedia contributors at the linked revisions. Follow each page's history for authors and [CC BY-SA](https://creativecommons.org/licenses/by-sa/4.0/) for the source text. The glosses are original summaries.

## Building and checking

The three annotation fonts recognize lowercase, initial capitals and all capitals, with ASCII word boundaries. Shaping can stop at a line break, style change or fallback font. Use a light background for the color palette.

Run with Python 3.12 from this directory.

```sh
python -m pip install fonttools==4.61.1 brotli==1.2.1 uharfbuzz==0.57.0
python build.py
python test.py
```

The build starts from the included DM Mono Regular by the DM Mono Project Authors. It replaces layout tables, adds outlines, colors and contextual substitutions, and renames each family. The fonts and their build sources are distributed under the [SIL Open Font License 1.1](OFL.txt). This branch is a standalone distribution. It does not change the profile on main.
