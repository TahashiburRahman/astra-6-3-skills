# Start with one tool

| Task | Workflow |
| --- | --- |
| Fix a known Excel cell without rewriting unrelated workbook data | [XLSX Surgical Cell Patch](../skills/xlsx-surgical-cell-patch/SKILL.md) |
| Move a section between two Word files | [DOCX Section Transplant](../skills/docx-section-transplant/SKILL.md) |
| Generate a QR image offline | [QR Asset Forge](../skills/offline-qr-asset-forge/SKILL.md) |
| Repeat keyboard and layout checks in a local browser | [Design Regression Contract](../skills/design-regression-contract/SKILL.md) |

| Correct a known literal in one PowerPoint shape | [PowerPoint Literal Text Patch](../skills/pptx-literal-text-patch/SKILL.md) |
| Merge, select, rotate, or extract from plain PDFs | [PDF Local Page Toolkit](../skills/pdf-local-page-toolkit/SKILL.md) |
| Look for hidden sharing signals | [Office/PDF Share Preflight](../skills/office-pdf-share-preflight/SKILL.md) |
| Check CSV shape before import | [Data Shape Preflight](../skills/data-shape-preflight/SKILL.md) |
| Locate a likely diagnostic in a saved CI log | [Offline CI Log Triage](../skills/offline-ci-log-triage/SKILL.md) |

See the [full catalog](../CATALOG.md) for all fourteen. For a first test, use a copy of a nonsensitive file or run the [synthetic Excel replay](../benchmarks/office/XLSX-PRESERVATION.md).

## One copyable prompt

[Choose the 5.6.1 source or current main](INSTALL.md), [install the whole Excel skill folder](INSTALL.md#one-skill-in-codex), then replace the brackets:

```text
Use $xlsx-surgical-cell-patch. In [workbook] change [sheet and cell] from [exact old value] to [new value]. Keep the source unchanged. If the old value does not match, stop without producing a new file.
```

## Offline picker

[Open the picker file on GitHub](skill-picker.html), choose **Download raw file**, and open the resulting HTML locally. It can copy your prompt or prefill a Codex desktop draft; it does not install the tool or send the draft.

[Setup](INSTALL.md) · [Office visual review](OFFICE-VALIDATION.md) · [Testing](TESTING.md)
