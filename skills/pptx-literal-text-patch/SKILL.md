---
name: pptx-literal-text-patch
description: Use when replacing one explicitly identified PowerPoint shape's exact old text without rewriting unrelated presentation content.
---

Use for a single text-run correction in an existing standard .pptx. Ask for the slide, chosen shape, exact expected text and replacement. If the shape ID is unknown, list the eligible shapes on the specified slide and confirm the intended one; slide numbers are one-based presentation order.

```sh
python scripts/patch.py list INPUT.pptx --slide 2
python scripts/patch.py patch INPUT.pptx OUTPUT.pptx --slide 2 --shape-id 7 --expect "Old text" --replace "New text"
```

Write to a new path on a filesystem that supports hard links. Do not retry a refusal by relaxing the expected text. The tool checks the staged ZIP contents before creating the output; the only patched bytes are the selected slide's text-node payload. It reports the changed part and count of all unchanged members. This is not a visual layout check: open a copy in PowerPoint to verify fit if needed.

Use only trusted files. Split runs, multiple paragraphs, groups, tables, fields, signatures, macros, and encrypted decks are outside scope. Do not use this tool for redaction or sanitization; untouched content stays in the file. The helper requires Python 3.10+ standard library, and no network or API key. See [examples](examples.md).
