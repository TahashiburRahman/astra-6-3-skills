---
name: xlsx-surgical-cell-patch
description: Use when applying explicit, typed old-value-to-new-value corrections to existing literal XLSX cells without rewriting unrelated workbook parts.
---

# XLSX Surgical Cell Patch

Use only when the user named the worksheet/cell and supplied or approved the exact expected value and its replacement. An empty-looking tab, cached formula result, date display or guessed data type is not a reliable precondition.

1. Record exact displayed worksheet names and canonical A1 addresses. Make one UTF-8 JSON manifest with the required `edits` array. Every item has `sheet`, `cell`, `expected`, and `replace`. Each typed value is an object with `type` and `value`: `string` with exact Unicode, `number` with a JSON number, `boolean` with a JSON boolean, or `blank` with null (only for an existing stored cell).
2. Run `python3 scripts/patch.py INPUT.xlsx REQUEST.json OUTPUT.xlsx` using the script in this skill. Choose a new path. The patcher locates each worksheet through internal package relationships and verifies every precondition before creating any output. If it refuses, report the exact reason; do not change the expected value merely to make the patch pass.
3. Verify the named cells against the manifest and report the output file and edit count. Keep the original intact. Do not imply cached formulas have recalculated.

The helper uses Python's standard library and makes no network calls. It preserves selected cell style IDs, does not edit the shared-string pool, and preserves payload bytes of all unedited ZIP members. Edited rich-text strings are flattened only in their target cells; request another workflow if their run formatting must survive. Does not edit formulas, create absent cells, resolve external links, or recalculate formulas. It refuses encrypted/signed packages, unsupported cell metadata and Excel escape-token text if that text is the target.

If the helper refuses, state what it could not do. Ask before switching to a method that might rewrite unrelated content, and use a separate output. See the repository’s [visual review](https://github.com/TahashiburRahman/astra-6-3-skills/blob/v5.6.1/docs/OFFICE-VALIDATION.md) before handing off a layout-sensitive edit.
