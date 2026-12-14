# Changelog

## v5.0.0: Verified local tooling
- Added a reproducible one-cell XLSX comparison: both edit paths changed the requested value; Astra preserved 10/10 unrelated ZIP parts versus 7/10 for openpyxl in this fixture. The new benchmark does not establish broad model or runtime superiority.
- The 155 skill workflows are unchanged; the plugin version and release packaging are now 5.0.0.
- Put bundled local tools first in the README and start guide. Keep prompt-only workflows optional and link to the measured GPT-6.3 Astra ties.

## v4.0.0: Version 4 Remastered
- Improved task search and preserved edited drafts in the offline picker. The start guide distinguishes bundled skill installation from copying a prompt.
- Hardened CI dependency pins and documented trusted benchmark replay. Starter skill links are pinned to the reviewed skill snapshot.
- Shortened the README and added task-based copyable prompts plus a downloadable offline picker for all published skills, with desktop draft links.
- Extended the existing Design Regression Contract with optional, offline Chromium checks for keyboard focus, occlusion, contrast, and responsive layout. Both frozen [UI comparisons](benchmarks/ui-polish/README.md) tied with free Impeccable guidance; no new skill or paid integration was added.
- Added a [documentation hub](docs/README.md) for the product scope, repository architecture, testing, troubleshooting, and security reporting. Updated installation and contributor guidance instead of duplicating them.
- Brought the offline finder and provenance ledger into sync with all 155 skills. Packaging remains 13 themed packs plus one starter pack, with an all-in-one checkout.
- No new skills or runtime integrations. Previous model benchmark scores are unchanged.

## v3.2.0
- Added three standalone offline workflows for making QR assets, moving sections between Word documents, and patching verified Excel cells. The workflows require no API keys or hosted services.
- Initial GPT-6.3 Astra comparisons tied without and with the skills: QR 23/23, Word 11/11 (structural checks), Excel 26/26. These initial fixtures did not demonstrate better model output.

## v3.1.0
- Added two skills after initial paired comparisons with and without the skill. Both improved the handoff rather than the primary output; these are single-pair results, not broad runtime validation.
- **Rollup Measure Receipt:** the assisted handoff stated the exact reporting cutoff and correctly explained why revisions must be replayed before filtering. Computed outputs tied.
- **Touch Card First Tap Proof:** the assisted handoff added specific Android Chrome, iOS Safari, hybrid-pointer, scroll-cancel, and keyboard checks. Modeled event results tied; physical-device behavior was not tested.
- Added a starter pack and updated the Data and Frontend catalog entries.

## v3.0.0: Remastered
- Retains 150 skills across 13 themes. Deepened 30 priorities and 14 overlaps in a second pass; the two sets overlap.
- Added runnable routing and repeated benchmarks. The harder objective benchmark tied all three arms; no candidate Office skill beat generic guidance.
- Added a Godot headless proof, actual offline browser checks, and bounded negative tests for every bundled helper.
- Consolidated 53 narrow workflows into retained skills and retired four. See the [audit and full reasons](docs/AUDIT.md) and [replacement map](docs/SKILL-REDIRECTS.md).
- Clarified source fidelity and verifiable outcomes in Audio Depth Storyboard and Silent Coverage Map.
- Normalized the Data Join Cardinality trigger and documented its validation.
- Added whole-library validation, explicit pack coverage, and a CI check workflow.


<details>
<summary>Retired and merged names</summary>

- Into `agent-brief-builder`: `delegated-evidence-slice`.
- Into `api-contract-diff`: `adapter-contract-fixtures`, `api-error-envelope`, `compatibility-version-ladder`, `serialization-compatibility-probe`.
- Into `cache-freshness-contract`: `cache-invalidation-map`.
- Into `claim-source-matrix`: `evidence-caption-writer`, `support-reply-factcheck`.
- Into `configuration-drift-audit`: `configuration-example-sync`, `configuration-precedence-map`.
- Into `coordinate-metadata-triage`: `spatial-layer-passport`.
- Into `creator-angle-workbench`: `creator-repurpose-kit`.
- Into `data-shape-preflight`: `encoding-loss-diagnosis`, `file-format-signature-routing`.
- Into `decision-expiry`: `assumption-auction`.
- Into `dependency-removal-plan`: `feature-flag-retirement`.
- Into `domain-identity-boundaries`: `immutable-value-normalizer`.
- Into `draft-fact-lock`: `editorial-example-swap`.
- Into `drawing-reference-audit`: `map-legend-reconciliation`.
- Into `godot-model-pipeline`: `godot-modular-room-kit`.
- Into `idempotent-write-contract`: `transaction-retry-contract`.
- Into `local-crm-opportunity-brief`: `sales-call-prep`.
- Into `media-delivery-matrix`: `local-media-probe`.
- Into `migration-rehearsal`: `migration-lock-budget`.
- Into `output-contract-check`: `cli-stream-contract`, `reproducible-demo-brief`, `structured-export-contract`.
- Into `process-runbook-capture`: `reference-to-recipe`.
- Into `property-invariant-design`: `aggregate-invariant-tests`, `test-matrix-pruner`.
- Into `release-impact-map`: `deploy-population-segmentation`.
- Into `request-deadline-budget`: `client-retry-budget`.
- Into `responsive-image-source-selection`: `intrinsic-space-reservation`.
- Into `retrieval-practice-kit`: `contrastive-tutor`.
- Into `roadmap-dependency-map`: `handoff-dependency-cards`.
- Into `secure-defaults-review`: `logging-redaction-design`, `permission-state-ui-contract`.
- Into `service-dependency-degradation`: `runtime-capability-negotiation`.
- Into `shot-list-from-script`: `match-cut-field-plan`.
- Into `skill-improvement-loop`: `benchmark-truth-label`, `error-to-workflow-check`.
- Into `state-transition-table`: `archive-soft-delete-lifecycle`, `interactive-upgrade-state`.
- Into `terrain-section-first`: `arrival-journey-storyboard`, `field-observation-brief`.
- Into `theme-proof-sheet`: `type-only-hierarchy-test`.
- Into `timeline-reconciler`: `chronology-with-unknowns`, `snapshot-delta-brief`.
- Into `timezone-boundary-tracer`: `clock-seam-tests`.
- Into `tiny-experiment-designer`: `campaign-evidence-brief`.
- Into `ui-state-matrix`: `live-announcement-design`.
- Into `units-and-bases-check`: `measurement-resolution-check`.
- Into `visual-direction-brief`: `campaign-artboard-kit`.
- Cut with no redirect: `disk-growth-forecaster`, `idea-collision-lab`, `module-boundary-carve`, `skill-chain-dispatch`.

</details>

## v2.3
- Added seven workflows and a downloadable offline HTML explainer.
- Added first-screen evidence, design regression checks, minimum-diff proof, skill handoffs, a decision interview, and defensive finding review.

## v2.2
- Released a 200-skill library, including 50 new software-development workflows.
- Runtime and native installation were not tested for this expansion.

## v0.x development history
- v0.1–v0.16 were early tagged GitHub releases, now visible in the public repository. They established the format and original functions for reasoning, documentation, evaluation, and creative work.
- v0.17–v0.74 were untagged development checkpoints that broadened the catalog and added themed packs.
- No v1.0 release was published. See [the authoring ledger](docs/SKILL-HISTORY.md) for the per-skill history.
