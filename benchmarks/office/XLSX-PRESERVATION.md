# One-cell Excel edit: preserve the rest of the workbook

This is a tool comparison, not a Claude-vs-Astra model benchmark. For broad spreadsheet creation, formatting, or formula work, use a full workbook editor. [Anthropic's XLSX guide](https://github.com/anthropics/skills/blob/main/skills/xlsx/SKILL.md) documents openpyxl for general edits; this replay compares an ordinary openpyxl 3.1.5 read/edit/save with Astra's narrow typed patch, not Anthropic's entire workflow.

Both paths start from the same fictional two-sheet workbook. Both check the old literal value (17), write the new value (23), and save to a new file. It also contains a formula, a styled target cell, and a related custom XML part with a synthetic audit marker. That part is deliberately outside the edit. We compare decompressed ZIP member bytes, not archive compression or timestamps.

| Check | Astra typed patch | openpyxl 3.1.5 read/edit/save |
| --- | --- | --- |
| Requested cell changed, style and neighboring formula text kept | Yes | Yes |
| Unrelated original ZIP parts byte-identical | 10/10 | 7/10 |
| Related custom XML audit payload retained | Yes | No |
| Source workbook unchanged | Yes | Yes |

A separate Astra control supplies the wrong expected value (18) and confirms there is no output. Formula recalculation, native Excel behavior, other workbook types, model quality, and timing were not tested. The replay uses openpyxl to build/read the fixture and as the comparison method. The Astra patcher itself uses only Python's standard library.

## Replay locally

With Python and openpyxl 3.1.5 available, from the repository root:

```sh
python benchmarks/office/replay_xlsx_preservation.py
```

The script creates its own temporary fixture. See the [recorded JSON](xlsx-preservation-results.json) and [skill instructions](../../skills/xlsx-surgical-cell-patch/SKILL.md). No private file or hosted API is used.
