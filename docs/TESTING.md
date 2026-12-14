# Test the tool, not just the manifest

[Restored v6 guides](RESTORED-GUIDES.md) have structure and package checks, not established GPT-6.3 gains. Historical skills are excluded from the plugins.

Repository checks cover structure, catalog and archive membership, helper tests, picker interactions, and the offline example. To run the main checks, use Python with PyYAML 6.0.3, pypdf 7.3.1 and Node.js 22:

```sh
python tools/check_cycle.py skills
find tools skills -type f -name 'test_*.py' -print0 | xargs -0 -n 1 python
node tools/check_offline_explainer.mjs
node tools/check_starter_picker.mjs
```

[Excel preservation replay](../benchmarks/office/XLSX-PRESERVATION.md) checks one synthetic workbook and a chart-bearing variant. [Chromium fixture replay](../benchmarks/ui-polish/README.md) is a scoped UI artifact check. Neither proves an across-the-board model improvement or production compatibility. The Excel checks do not test pivot refresh, macros, or formula recalculation in desktop Excel.

[Office validation and visual comparison](OFFICE-VALIDATION.md) distinguishes Office-authored samples checked in LibreOffice from generated fixtures and native Office testing.

[Real-file model comparison and artifact verifier](../benchmarks/office/ASTRA-OFFICE-AB.md) records the exact prompts, source fixtures, and verification scope. In-house tests, render checks, and native Office validation are separate evidence.

[New tool checks](../benchmarks/office/V5.6-TOOL-CHECKS.md) describe the evidence and scopes for 5.6.0.

To add or promote a tool, include a reproducible output check before describing it as a validated automated tool. To claim a skill improves the model, compare against a no-skill run on the same unfamiliar task with an independent artifact check. Report ties as ties.
