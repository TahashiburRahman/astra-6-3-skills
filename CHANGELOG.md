# Changelog

## Unreleased (on main; v5.6.1 downloads are unchanged)
- Documented exact 5.6.1 download choices and added a replay guide and read-only artifact verifier for the Office comparison.
- The read-only share preflight now flags supported inherited Word style signals and unresolved style chains without exposing values.
- Added an independent six-session GPT-6.3 Astra comparison on the three public Office-authored samples. All intended edits succeeded; desktop Microsoft Office remains unverified.

## v5.6.1
- Broadened the read-only sharing scan to more Office metadata, hidden content, PPTX, and PDF annotation types. No results still does not establish safety.
- Preserved verified passive PDF web links; retained explicit refusals for bookmarks, tags, and unsupported annotations or actions. Accept stable pypdf 7.x from 7.3.1, with CI pinned to 7.3.1.
- Added explicit PowerPoint bullet paragraph and unmerged table-cell run selection, plus Go, Java and more test-diagnostic families in CI triage.
- Added a four-tool core pack and an optional render comparison; removed untested CSV branches. The catalog stays at fourteen skills.

## v5.6.0
- Added four narrowly scoped local tools for PDF pages, PowerPoint literal text, document share-preflight, and saved CI logs.
- Restored CSV shape preflight and seven applicable safety regression tests.
- Published reproducible tool comparisons; they do not establish model uplift or native Office compatibility.

## v5.5.0 Remastered
- Reduced the active catalog from 155 to nine workflows with runnable local utilities or reusable assets and checks.
- Rebuilt the picker, catalog, and package membership around the smaller set. The default setup recommends installing one workflow.
- Added a chart-bearing XLSX replay next to the original preservation experiment. Desktop Excel, pivot tables, and macros were not validated.
- Removed old build logs and inactive documentation from the active tree. They and the original catalog remain under [v5.0.0](https://github.com/TahashiburRahman/astra-6-3-skills/tree/v5.0.0).

Earlier releases and notes remain in [GitHub Releases](https://github.com/TahashiburRahman/astra-6-3-skills/releases).
