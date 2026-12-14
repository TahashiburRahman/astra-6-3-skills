# Start with one tool

| Task | Workflow |
| --- | --- |
| Fix a known Excel cell without rewriting unrelated workbook data | [XLSX Surgical Cell Patch](../skills/xlsx-surgical-cell-patch/SKILL.md) |
| Move a section between two Word files | [DOCX Section Transplant](../skills/docx-section-transplant/SKILL.md) |
| Generate a QR image offline | [QR Asset Forge](../skills/offline-qr-asset-forge/SKILL.md) |
| Repeat keyboard and layout checks in a local browser | [Design Regression Contract](../skills/design-regression-contract/SKILL.md) |

See the [full catalog](../CATALOG.md) for all nine. For a first test, use a copy of a nonsensitive file or run the [synthetic Excel replay](../benchmarks/office/XLSX-PRESERVATION.md).

## One copyable prompt

[Install the whole Excel skill folder](INSTALL.md#one-skill-in-codex), then replace the brackets:

```text
Use $xlsx-surgical-cell-patch. In [workbook] change [sheet and cell] from [exact old value] to [new value]. Keep the source unchanged. If the old value does not match, stop without producing a new file.
```

## Offline picker

[Open the picker file on GitHub](skill-picker.html), choose **Download raw file**, and open the resulting HTML locally. It can copy your prompt or prefill a Codex desktop draft; it does not install the tool or send the draft.

[Setup](INSTALL.md) · [Testing](TESTING.md)
