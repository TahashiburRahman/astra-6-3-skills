# Astra 6.3 Skills: Version 4 Remastered

![Astra 6.3 Skills: a field guide for Codex](docs/assets/astra-63-banner.svg)

**155 open-source AI agent skills, 13 themed plugin packs, and a starter pack.** Built for GPT-6.3 Astra workflows in Codex. Pick one skill for the job or use a pack for a whole workflow. No separate API key, cloud connector, or paid add-on is required by this library.

[Browse 13 categories](CATALOG.md) · [Agent start guide](AGENTS.md) · [Documentation](docs/README.md) · [Download main ZIP](https://github.com/TahashiburRahman/astra-6-3-skills/archive/refs/heads/main.zip) · [Try the offline demo](skills/system-flow-explainer/assets/image-update-flow.html)

## Pick a task

| If you want to… | Start with |
| --- | --- |
| Build a playable Godot 4 map | [Godot Map Graybox](skills/godot-map-graybox/SKILL.md) |
| Fix a bug without widening the patch | [Minimum Diff Proof](skills/minimum-diff-proof/SKILL.md) |
| See why an interface fails before scrolling | [First Screen Evidence](skills/first-screen-evidence/SKILL.md) |
| Turn a process into one offline HTML explainer | [System Flow Explainer](skills/system-flow-explainer/SKILL.md) |
| Compare independent perspectives on a decision | [Council Review](skills/council-review/SKILL.md) |
| Reconcile weighted rates and closing balances from exports | [Rollup Measure Receipt](skills/rollup-measure-receipt/SKILL.md) |
| Check why a product card takes two taps to open | [Touch Card First Tap Proof](skills/touch-card-first-tap-proof/SKILL.md) |
| Review a defensive control claim with evidence | [Defensive Finding Evidence](skills/defensive-finding-evidence/SKILL.md) |

## Offline artifact workflows

- [QR Asset Forge](skills/offline-qr-asset-forge/SKILL.md): turn exact text (including Bengali) or raw bytes into SVG and PNG QR assets.
- [DOCX Section Transplant](skills/docx-section-transplant/SKILL.md): move selected Word paragraphs with their images, numbering, and link targets.
- [XLSX Surgical Cell Patch](skills/xlsx-surgical-cell-patch/SKILL.md): update verified cells without rewriting unrelated workbook parts.

The initial GPT-6.3 Astra comparisons scored the same without and with these skills: QR 23/23, Word 11/11 (structural), and Excel 26/26. See the [changelog](CHANGELOG.md) for scope. These are reusable workflows, not demonstrated model-quality improvements.

## Quick start

**Any chat that can browse:** give it the link to a specific `SKILL.md` file and ask it to read and follow it. If it cannot open links, paste the file. A chat doesn't automatically install the skill or gain access to local tools.

> Read the linked Godot Map Graybox skill. Design one playable Godot 4 level with a clear objective, readable landmarks, and a restart loop. If you generate project files, give me the controls and launch steps, and say exactly what you tested.

**Codex:** copy the chosen skill folder into your project's `.agents/skills/` and invoke it by name (for example, `$minimum-diff-proof`). To package several skills together, use the existing `astra-skills-lab` plugin ID or [build a themed bundle](docs/INSTALL.md). The repository name changed; package IDs did not.

**No setup demo:** download [image-update-flow.html](skills/system-flow-explainer/assets/image-update-flow.html) and open it in a browser. See the draft and live page change at different steps. The demo uses fictional data and no network.

## Limits

Built for Codex; other hosts may use an individual folder that follows the `SKILL.md` format. The repeated objective benchmark tied the generic baseline. See the [benchmark details](docs/BENCHMARK-NOTES.md) for routing and test limits. The [Godot graybox](docs/GODOT-PROOF.md) was tested headless, not with human or device play. The [HTML demo](docs/EXPLAINER-PROOF.md) was checked in an offline browser, not with a screen reader.

## Evidence and contributions

- [Full catalog](CATALOG.md), [machine-readable categories](categories.json), [coverage map](docs/COVERAGE.md), and [changelog](CHANGELOG.md).
- [Comparison with seven public skill projects](docs/SKILL-COMPARISON.md) and [benchmark results](docs/BENCHMARK-NOTES.md), including limits.
- [Contribute](CONTRIBUTING.md): bring a concrete workflow, two realistic examples, and a way to tell whether it helped.

MIT licensed. Independent community project, not an official OpenAI product. Access, tool features, and usage limits are set by your AI host. The public GitHub release is not a listing in the ChatGPT Plugins Directory.
