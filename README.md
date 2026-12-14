# Edit Office files without disturbing the rest

![Astra 6.3 Skills Remastered: fourteen local workflows](docs/assets/astra-63-banner.svg)

**Example:** In a workbook, change `Orders!B2` from `17` to `23` in a new copy. Astra checks the old value and refuses a stale edit. Charts and unrelated package contents are not rewritten by that helper; check the visible result separately.

**[Download 5.6.1 Full Plugin ZIP](https://github.com/TahashiburRahman/astra-6-3-skills/releases/download/v5.6.1/Astra-6.3-Skills-v5.6.1-Plugin.zip)** (all 14 workflows, no separate API key). [Install one skill, download the smaller Core pack, or get current source](docs/INSTALL.md).

**What we verified:** In [six GPT-6.3 Astra sessions on Office-authored samples](benchmarks/office/ASTRA-OFFICE-AB.md), all edits passed with and without skills. The Excel skill-assisted run changed only the worksheet; the baseline also changed the string table. Word and PowerPoint had no measured win. [LibreOffice renders were checked](docs/OFFICE-VALIDATION.md); native Microsoft Office and speed remain unverified.

- **Office and data:** patch Excel cells or PowerPoint text, move Word sections, prepare PDF pages, or check CSV imports and hidden sharing signals.
- **Web and accessibility:** replay browser checks, find broken links, triage saved CI logs, or adapt an offline process explainer.
- **Local utilities:** generate QR graphics, check subtitle timing, or prepare a reversible file-move plan.

**Why use Astra for a one-cell edit?** Both tools fixed the value in our Excel replay, but Astra preserved 10/10 unrelated ZIP parts byte-for-byte versus 7/10 for a standard openpyxl read/edit/save. [Run the comparison and chart check](benchmarks/office/XLSX-PRESERVATION.md). This is tool-level evidence, not an overall model benchmark.

[Pick a tool](docs/START-HERE.md) · [All fourteen workflows](CATALOG.md) · [Setup](docs/INSTALL.md) · [Tests](docs/TESTING.md) · [New tool comparisons](benchmarks/office/V5.6-TOOL-CHECKS.md)

The [old 155-skill catalog](https://github.com/TahashiburRahman/astra-6-3-skills/releases/tag/v5.0.0) is archived in its release. MIT licensed; your host's access and permissions still apply.
