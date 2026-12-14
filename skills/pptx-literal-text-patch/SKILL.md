---
name: pptx-literal-text-patch
description: Use when replacing one exact PowerPoint text run in a top-level text shape, bullet list or cell in an unmerged table without rewriting unrelated presentation content.
---

Use for a single literal text-run correction in an existing standard .pptx. Confirm the slide, shape ID, exact expected text and replacement. Slide order and every other selector are **one-based**. Inspect the user's trusted local deck to confirm the target; never infer a selector from the text alone.

```sh
# Original one-paragraph, one-run textbox
python scripts/patch.py list INPUT.pptx --slide 2
python scripts/patch.py patch INPUT.pptx OUTPUT.pptx --slide 2 --shape-id 7 --expect "Old text" --replace "New text"

# List eligible runs and physical table cell coordinates
python scripts/patch.py list INPUT.pptx --slide 2 --details
```

- For bullets or mixed formatting, pass both `--paragraph 2 --run 1`. Only the selected literal run changes, even if nearby runs repeat its old text. Do not combine multiple runs or change the bullet/indentation.
- For tables, pass both `--row 2 --column 3`. These are physical row and column positions, including any header row. For multi-run or multi-paragraph cells, also supply both paragraph/run selectors.
- Grouped shapes, tables containing merged cells, fields, breaks inside the selected paragraph, malformed grids, signatures, macros, and encrypted decks are outside scope.

Write to a new output on a filesystem supporting hard links. The staged output is checked before publishing: only the selected text-node payload changes; all other ZIP member contents stay identical. Do not retry by weakening the expected-text check. Inspect the result in PowerPoint for fit and wrapping; byte checks cannot verify visual layout.

Use Python 3.10+ (standard library, no network/API key). The list command exposes limited text from the requested slide, so omit private text from public logs. This is not redaction or sanitization. See [examples](examples.md).

If the helper refuses, state what it could not do. Ask before switching to a method that might rewrite unrelated content, and use a separate output. See the repository’s [visual review](https://github.com/TahashiburRahman/astra-6-3-skills/blob/v5.6.1/docs/OFFICE-VALIDATION.md) before handing off a layout-sensitive edit.
