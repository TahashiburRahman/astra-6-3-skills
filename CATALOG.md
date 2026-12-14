# Astra 6.3 Skills catalog · v4.0.0 Remastered

> 155 active skills in 13 categories. See [retired names](docs/SKILL-REDIRECTS.md) and [themed packs](packs.json).

| Category | Skills |
| --- | ---: |
| [Software architecture and APIs](#software-architecture-and-apis) | 9 |
| [Testing, bugs, and code review](#testing-bugs-and-code-review) | 10 |
| [Delivery and reliability](#delivery-and-reliability) | 16 |
| [Defensive security and privacy](#defensive-security-and-privacy) | 5 |
| [Data, databases, and spreadsheets](#data-databases-and-spreadsheets) | 17 |
| [Frontend, accessibility, and product design](#frontend-accessibility-and-product-design) | 18 |
| [Godot and game design](#godot-and-game-design) | 7 |
| [Graphics and illustration](#graphics-and-illustration) | 10 |
| [Photo, video, and audio](#photo-video-and-audio) | 13 |
| [Writing, research, and learning](#writing-research-and-learning) | 15 |
| [Business, product, and operations](#business-product-and-operations) | 17 |
| [CAD, site design, and civil coordination](#cad-site-design-and-civil-coordination) | 7 |
| [AI workflows and decision-making](#ai-workflows-and-decision-making) | 11 |

## Software architecture and APIs
Software contracts, stable boundaries, and systems behavior.

- [api-contract-diff](skills/api-contract-diff/SKILL.md) — Identify compatibility breaks from local schemas and fixtures
- [domain-identity-boundaries](skills/domain-identity-boundaries/SKILL.md) — Separate stable entity identity from display fields and foreign identifiers.
- [idempotent-write-contract](skills/idempotent-write-contract/SKILL.md) — Specify repeated-write behavior with durable operation identity.
- [request-deadline-budget](skills/request-deadline-budget/SKILL.md) — Distribute a single deadline across the downstream critical path.
- [stable-cursor-pagination](skills/stable-cursor-pagination/SKILL.md) — Design cursors with deterministic ordering and explicit consistency semantics.
- [state-transition-table](skills/state-transition-table/SKILL.md) — Turn scattered branching into an explicit transition contract.
- [timezone-boundary-tracer](skills/timezone-boundary-tracer/SKILL.md) — Trace calendar intent and timestamps through a scheduling path.
- [transactional-event-handoff](skills/transactional-event-handoff/SKILL.md) — Plan a durable handoff between committed state and asynchronous event delivery.
- [webhook-consumer-contract](skills/webhook-consumer-contract/SKILL.md) — Handle delivery duplication and ordering without assuming exactly-once delivery.

## Testing, bugs, and code review
Focused reproduction, verification, and controlled changes.

- [browser-flow-proof](skills/browser-flow-proof/SKILL.md) — Verify an owned local app through observable functional assertions
- [dependency-removal-plan](skills/dependency-removal-plan/SKILL.md) — Plan staged removal based on all actual uses.
- [existing-solution-scout](skills/existing-solution-scout/SKILL.md) — Check existing options against exact needs before rebuilding
- [minimal-regression-case](skills/minimal-regression-case/SKILL.md) — Reduce a functional bug to a regression at the real entry point
- [minimum-diff-proof](skills/minimum-diff-proof/SKILL.md) — Prove that a narrow patch fully solves the request without overbuilding.
- [notebook-run-audit](skills/notebook-run-audit/SKILL.md) — Check a notebook from clean state instead of trusting cached outputs
- [output-contract-check](skills/output-contract-check/SKILL.md) — Verify the delivered artifact at its actual entry point
- [patch-review-triage](skills/patch-review-triage/SKILL.md) — Prioritize observable correctness and compatibility risks in code reviews
- [property-invariant-design](skills/property-invariant-design/SKILL.md) — Design reusable functional invariants and small reproducible counterexamples
- [synthetic-fixture-forge](skills/synthetic-fixture-forge/SKILL.md) — Create tiny harmless datasets that isolate one behavior

## Delivery and reliability
CI, releases, operations, caching, and observability.

- [alert-action-contract](skills/alert-action-contract/SKILL.md) — Design actionable alerts tied to user impact and recovery.
- [artifact-digest-ledger](skills/artifact-digest-ledger/SKILL.md) — Produce checksum receipts for explicitly authorized finished files
- [batch-resume-checkpoint](skills/batch-resume-checkpoint/SKILL.md) — Resume durable work units without trusting partial outputs.
- [cache-freshness-contract](skills/cache-freshness-contract/SKILL.md) — Set freshness guarantees across client service and origin caches.
- [ci-failure-triage](skills/ci-failure-triage/SKILL.md) — Find actionable failure evidence in supplied CI logs
- [configuration-drift-audit](skills/configuration-drift-audit/SKILL.md) — Compare allowed redacted settings and report drift without values
- [container-build-rehearsal](skills/container-build-rehearsal/SKILL.md) — Validate a trusted local build without deployment or network changes
- [graceful-shutdown-contract](skills/graceful-shutdown-contract/SKILL.md) — Plan admission stop and bounded draining within the termination window.
- [migration-rehearsal](skills/migration-rehearsal/SKILL.md) — Verify a migration and its rollback on a disposable synthetic copy
- [plugin-bundle-preflight](skills/plugin-bundle-preflight/SKILL.md) — Prove a skill bundle is scoped, portable, and loadable without overstating tests
- [queue-replay-planner](skills/queue-replay-planner/SKILL.md) — Plan job replay without duplicating completed side effects.
- [release-impact-map](skills/release-impact-map/SKILL.md) — Trace runtime changes to risky checks and a rollback trigger
- [rollback-compatibility-gate](skills/rollback-compatibility-gate/SKILL.md) — Decide whether rollback is compatible with records already written.
- [service-dependency-degradation](skills/service-dependency-degradation/SKILL.md) — Preserve core application behavior during dependency failures.
- [telemetry-label-budget](skills/telemetry-label-budget/SKILL.md) — Bound metric dimensions without losing useful splits.
- [trace-gap-locator](skills/trace-gap-locator/SKILL.md) — Locate likely instrumentation gaps without confusing absence with sampling.

## Defensive security and privacy
Authorized review, provenance, least privilege, and redaction.

- [asset-provenance-ledger](skills/asset-provenance-ledger/SKILL.md) — Track source, license evidence and unknowns for creative assets
- [defensive-finding-evidence](skills/defensive-finding-evidence/SKILL.md) — Make defensive review findings traceable, bounded, and ready for remediation.
- [dependency-trust-notes](skills/dependency-trust-notes/SKILL.md) — Review package provenance and permissions before adopting a dependency
- [redaction-export-proof](skills/redaction-export-proof/SKILL.md) — Verify visible and hidden exposure channels in an authorized redacted copy
- [secure-defaults-review](skills/secure-defaults-review/SKILL.md) — Audit authorized code for defensive policy invariants and least privilege

## Data, databases, and spreadsheets
Ingestion, storage, measurement, and reliable reporting.

- [chart-fit-selector](skills/chart-fit-selector/SKILL.md) — Choose a chart that matches the question and avoids misleading encodings
- [compound-index-query-fit](skills/compound-index-query-fit/SKILL.md) — Connect index choices to predicates, sorting and data distribution.
- [cross-export-answer](skills/cross-export-answer/SKILL.md) — Answer across supplied files while preserving scope and source provenance
- [crosstab-audit](skills/crosstab-audit/SKILL.md) — Catch strict pooled-rate reversals on comparable strata
- [csv-import-preview](skills/csv-import-preview/SKILL.md) — Design imports that show proposed changes before mutating records.
- [data-join-cardinality](skills/data-join-cardinality/SKILL.md) — Detect row multiplication and mismatches before a data join
- [data-shape-preflight](skills/data-shape-preflight/SKILL.md) — Find malformed exports and ambiguous columns without emitting data
- [decimal-policy-map](skills/decimal-policy-map/SKILL.md) — Make precision, rounding and unit policy executable.
- [local-kpi-report-builder](skills/local-kpi-report-builder/SKILL.md) — Produce a reproducible KPI brief from local sources without querying a service.
- [missingness-pattern-map](skills/missingness-pattern-map/SKILL.md) — Distinguish unknown, not applicable, and observed zero.
- [reconciliation-exception-list](skills/reconciliation-exception-list/SKILL.md) — Compare ledger and statement records without forcing or posting matches
- [sampling-sanity](skills/sampling-sanity/SKILL.md) — Identify missing groups and selection bias before summarizing a sample.
- [schema-drift-translator](skills/schema-drift-translator/SKILL.md) — Map schema changes with explicit reversible conversions.
- [spreadsheet-formula-audit](skills/spreadsheet-formula-audit/SKILL.md) — Trace critical formulas and compare them with simple independent calculations
- [units-and-bases-check](skills/units-and-bases-check/SKILL.md) — Catch wrong denominators, inconsistent units, and percentage-point mistakes.

- [rollup-measure-receipt](skills/rollup-measure-receipt/SKILL.md) — Reconcile weighted rates and closing snapshots from local exports.
- [xlsx-surgical-cell-patch](skills/xlsx-surgical-cell-patch/SKILL.md) — Patch verified cells without rewriting untouched workbook members.

## Frontend, accessibility, and product design
Interface behavior, readability, design evidence, and performance.

- [alt-text-for-purpose](skills/alt-text-for-purpose/SKILL.md) — Write image alternatives that serve the actual page context
- [client-bundle-boundary](skills/client-bundle-boundary/SKILL.md) — Move optional code off the critical path without avoidable request waterfalls.
- [contrast-pair-audit](skills/contrast-pair-audit/SKILL.md) — Compute opaque sRGB contrast without assuming a compliance result
- [design-regression-contract](skills/design-regression-contract/SKILL.md) — Define testable design invariants and intentional exceptions before editing.
- [design-token-map](skills/design-token-map/SKILL.md) — Separate semantic roles from literals and check theme drift
- [first-screen-evidence](skills/first-screen-evidence/SKILL.md) — Gate the first screen with comparable evidence rather than generic style preferences.
- [forced-color-resilience](skills/forced-color-resilience/SKILL.md) — Keep controls distinguishable when authored colors are replaced.
- [hydration-parity-trace](skills/hydration-parity-trace/SKILL.md) — Find the smallest cause of inconsistent initial rendering.
- [keyboard-path-audit](skills/keyboard-path-audit/SKILL.md) — Replay a real task using only keyboard navigation
- [layout-thrash-isolation](skills/layout-thrash-isolation/SKILL.md) — Trace layout jank to a measurable read-write sequence.
- [motion-alternative-design](skills/motion-alternative-design/SKILL.md) — Keep the meaning of transitions while replacing unnecessary movement.
- [optimistic-edit-reconciliation](skills/optimistic-edit-reconciliation/SKILL.md) — Preserve local edits while resolving version conflicts deliberately.
- [responsive-image-source-selection](skills/responsive-image-source-selection/SKILL.md) — Match image display sizes and resource choices instead of shipping a universal asset.
- [responsive-layout-audit](skills/responsive-layout-audit/SKILL.md) — Find where real content breaks across viewport and container widths
- [scroll-position-continuity](skills/scroll-position-continuity/SKILL.md) — Preserve the visible item's identity and offset across mutations.
- [stale-response-reconciliation](skills/stale-response-reconciliation/SKILL.md) — Scope async results to the user intent that produced them.
- [ui-state-matrix](skills/ui-state-matrix/SKILL.md) — Verify critical transitions, recovery and keyboard or touch behavior

- [touch-card-first-tap-proof](skills/touch-card-first-tap-proof/SKILL.md) — Verify one-tap card navigation while preserving nested controls, hover, and keyboard behavior.

## Godot and game design
Playable maps, 3D models, controls, and engine constraints. The map and scene architecture example was verified [headless](docs/GODOT-PROOF.md); other engine workflows retain their documented test limits.

- [godot-frame-budget](skills/godot-frame-budget/SKILL.md) — Plan or interpret comparable measurements for 3D scene cost
- [godot-input-context-map](skills/godot-input-context-map/SKILL.md) — Prevent one control from leaking across input contexts.
- [godot-lighting-language](skills/godot-lighting-language/SKILL.md) — Make level atmosphere support readable routes and renderer fallbacks
- [godot-map-graybox](skills/godot-map-graybox/SKILL.md) — Design and plan proof of traversable readable 3D levels
- [godot-model-pipeline](skills/godot-model-pipeline/SKILL.md) — Create modular and character assets with correct scale pivots and fit
- [godot-save-shape-review](skills/godot-save-shape-review/SKILL.md) — Plan resilient save records independent of scene-tree paths.
- [godot-scene-architecture](skills/godot-scene-architecture/SKILL.md) — Compose replaceable Godot scenes with clear state ownership

## Graphics and illustration
Visual direction, graphics systems, and asset exports.

- [illustration-continuity-board](skills/illustration-continuity-board/SKILL.md) — Keep distinguishing visual details consistent without freezing composition
- [photo-retouch-proof](skills/photo-retouch-proof/SKILL.md) — Correct photos non-destructively and verify the actual export
- [print-handoff-preflight](skills/print-handoff-preflight/SKILL.md) — Verify vendor requirements against the actual print export
- [procedural-visual-study](skills/procedural-visual-study/SKILL.md) — Generate reproducible SVG geometry around protected space without an API
- [protected-crop-planner](skills/protected-crop-planner/SKILL.md) — Compute exact display crops that preserve all specified subject boxes
- [symbol-family-grammar](skills/symbol-family-grammar/SKILL.md) — Define a consistent icon grammar without relying on color.
- [theme-proof-sheet](skills/theme-proof-sheet/SKILL.md) — Compare visual themes on the same realistic test slice
- [vector-export-audit](skills/vector-export-audit/SKILL.md) — Check vector assets at the real output dimensions and renderer
- [visual-direction-brief](skills/visual-direction-brief/SKILL.md) — Translate a mood into specific production choices and proof checks
- [offline-qr-asset-forge](skills/offline-qr-asset-forge/SKILL.md) — Create exact, print-ready SVG and integer-scale PNG QR files from local text or bytes.

## Photo, video, and audio
Plan, capture, edit, and deliver creative media.

- [audio-depth-storyboard](skills/audio-depth-storyboard/SKILL.md) — Design a sound scene with readable foreground and depth.
- [audio-dialogue-edit](skills/audio-dialogue-edit/SKILL.md) — Improve recorded speech without changing meaning or fabricating words
- [caption-timing-preflight](skills/caption-timing-preflight/SKILL.md) — Find malformed SRT cues and timing or density warnings before playback
- [contact-sheet-storyline](skills/contact-sheet-storyline/SKILL.md) — Sequence photo essays without inventing chronology.
- [foley-material-audition](skills/foley-material-audition/SKILL.md) — Compare practical Foley materials against the action.
- [media-delivery-matrix](skills/media-delivery-matrix/SKILL.md) — Keep media variants and proof requirements distinct through handoff
- [mixed-light-shot-map](skills/mixed-light-shot-map/SKILL.md) — Plan mixed-light photography with an intentional color anchor.
- [motif-variation-planner](skills/motif-variation-planner/SKILL.md) — Plan distinct variations that retain musical identity.
- [motion-graphics-cue-sheet](skills/motion-graphics-cue-sheet/SKILL.md) — Plan readable motion timing and a steady fallback
- [rough-cut-diagnostic](skills/rough-cut-diagnostic/SKILL.md) — Find the smallest video edit that restores comprehension
- [shot-list-from-script](skills/shot-list-from-script/SKILL.md) — Reuse existing footage and prioritize needed pickup shots
- [silent-coverage-map](skills/silent-coverage-map/SKILL.md) — Make mute-first video coverage communicate setup, action, and consequence.
- [subtitle-localization-brief](skills/subtitle-localization-brief/SKILL.md) — Localize timed subtitles with readable cue lengths and a review queue.

## Writing, research, and learning
Source-backed explanation, documentation, and study.

- [claim-source-matrix](skills/claim-source-matrix/SKILL.md) — Audit decision-relevant claims without overstating what sources prove
- [document-structure-proof](skills/document-structure-proof/SKILL.md) — Check structure and layout in the actual delivery export
- [draft-fact-lock](skills/draft-fact-lock/SKILL.md) — Improve tone without changing claims or commitments
- [interview-to-draft](skills/interview-to-draft/SKILL.md) — Shape an interview into an accurate narrative without invented quotes
- [literature-evidence-extract](skills/literature-evidence-extract/SKILL.md) — Extract comparable evidence from safe observational literature
- [local-corpus-find](skills/local-corpus-find/SKILL.md) — Retrieve exact source passages from approved local text files
- [local-link-preflight](skills/local-link-preflight/SKILL.md) — Find broken relative file links without reaching the network
- [offline-course-path](skills/offline-course-path/SKILL.md) — Build a course-like path without account or enrollment requirements.
- [offline-pdf-text-triage](skills/offline-pdf-text-triage/SKILL.md) — Extract or verify PDF text locally and flag OCR uncertainty
- [presentation-storyboard](skills/presentation-storyboard/SKILL.md) — Build a timed deck around the audience decision and visible evidence
- [research-theme-synthesis](skills/research-theme-synthesis/SKILL.md) — Synthesize research while tracking independent and contrary evidence
- [retrieval-practice-kit](skills/retrieval-practice-kit/SKILL.md) — Turn supplied lessons into recall and transfer practice
- [system-flow-explainer](skills/system-flow-explainer/SKILL.md) — Build a self-contained interactive explainer with truthful state changes.
- [timeline-reconciler](skills/timeline-reconciler/SKILL.md) — Separate occurrence from observation and avoid false event ordering
- [docx-section-transplant](skills/docx-section-transplant/SKILL.md) — Move selected paragraphs with their local images, numbered lists, and links into another Word file.

## Business, product, and operations
Product planning, client work, sales, support, and team processes.

- [calendar-export-window-finder](skills/calendar-export-window-finder/SKILL.md) — Find candidate meeting times from supplied schedules without sending invitations.
- [capacity-scenario-board](skills/capacity-scenario-board/SKILL.md) — Compare workload to constrained operating capacity by time window
- [content-series-map](skills/content-series-map/SKILL.md) — Structure a multi-part series by what the audience can practice next
- [contract-clause-matrix](skills/contract-clause-matrix/SKILL.md) — Extract contract obligations and questions for qualified review
- [creator-angle-workbench](skills/creator-angle-workbench/SKILL.md) — Find a source-backed hook and useful audience payoff
- [deadline-backplan](skills/deadline-backplan/SKILL.md) — Compute latest starts and margin for a dependency graph
- [local-crm-opportunity-brief](skills/local-crm-opportunity-brief/SKILL.md) — Turn pipeline records into an evidence-backed opportunity and next-step list.
- [onboarding-role-checklist](skills/onboarding-role-checklist/SKILL.md) — Create role-based onboarding milestones with approval gates
- [process-runbook-capture](skills/process-runbook-capture/SKILL.md) — Capture an operating process with checkpoints and recovery
- [product-spec-brief](skills/product-spec-brief/SKILL.md) — Turn a feature idea into testable product scope
- [roadmap-dependency-map](skills/roadmap-dependency-map/SKILL.md) — Make product sequencing explainable without inventing delivery promises
- [small-business-job-intake](skills/small-business-job-intake/SKILL.md) — Create a bounded work order and expose scope changes before commitment
- [spec-decision-interview](skills/spec-decision-interview/SKILL.md) — Turn implementation-changing decisions into observable acceptance examples.
- [support-ticket-triage](skills/support-ticket-triage/SKILL.md) — Rank supplied tickets using scope impact and evidence
- [task-commitment-triage](skills/task-commitment-triage/SKILL.md) — Turn notes into a clear list without inventing commitments
- [tiny-experiment-designer](skills/tiny-experiment-designer/SKILL.md) — Turn a vague comparison into a bounded test with an honest decision rule.
- [vendor-requirement-scorecard](skills/vendor-requirement-scorecard/SKILL.md) — Compare vendor offers against documented requirements without buying

## CAD, site design, and civil coordination
Concept models, spatial data, drawings, and multidisciplinary handoffs.

- [adjacency-tradeoff-sketch](skills/adjacency-tradeoff-sketch/SKILL.md) — Compare competing room adjacencies in quick zone diagrams.
- [cad-layer-crosswalk](skills/cad-layer-crosswalk/SKILL.md) — Prepare a reversible crosswalk for CAD layers.
- [coordinate-metadata-triage](skills/coordinate-metadata-triage/SKILL.md) — Explain suspected coordinate mismatches without guessing a transform.
- [drawing-reference-audit](skills/drawing-reference-audit/SKILL.md) — Find missing civil drawing callouts, ambiguous targets, and revision conflicts.
- [parametric-concept-model](skills/parametric-concept-model/SKILL.md) — Build editable concept models with datums, named dimensions, and clear variant checks.
- [stakeholder-comment-disposition](skills/stakeholder-comment-disposition/SKILL.md) — Track comment decisions without silently closing conflicts.
- [terrain-section-first](skills/terrain-section-first/SKILL.md) — Compare early terrain and site layouts with sections before spending time on 3D detail.

## AI workflows and decision-making
Agent coordination, skill discovery, evaluation, and evidence-based judgment.

- [agent-brief-builder](skills/agent-brief-builder/SKILL.md) — Create reusable bounded worker roles without paid add-ons
- [ambiguity-cartographer](skills/ambiguity-cartographer/SKILL.md) — Resolve an unclear request with a check that changes the next action
- [context-window-budget](skills/context-window-budget/SKILL.md) — Keep evidence small without dropping the facts that drive the next action
- [council-review](skills/council-review/SKILL.md) — Resolve important disagreements with independent lenses and evidence-weighted synthesis
- [decision-expiry](skills/decision-expiry/SKILL.md) — State what would invalidate a recommendation and when to check
- [handoff-checkpointer](skills/handoff-checkpointer/SKILL.md) — Resume long work without repeating uncertain external actions
- [prompt-route-evaluator](skills/prompt-route-evaluator/SKILL.md) — Develop positive and negative routing fixtures without pretending they ran
- [reversible-file-plan](skills/reversible-file-plan/SKILL.md) — Preview portable bulk renames and catch unsafe collisions
- [rubric-calibrator](skills/rubric-calibrator/SKILL.md) — Separate mandatory gates, missing evidence and subjective scores
- [skill-catalog-query](skills/skill-catalog-query/SKILL.md) — Select a relevant skill from metadata without loading the whole library
- [skill-improvement-loop](skills/skill-improvement-loop/SKILL.md) — Test a candidate skill against its baseline before proposing promotion
