# Astra Skills Lab v2.3

An open-source, skills-only Codex plugin for everyday tasks where the default answer is easy to get subtly wrong. No connectors, no hooks, no telemetry. Example data is fictional.

[Download v2.3](https://github.com/TahashiburRahman/astra-skills-lab/releases/tag/v2.3) on GitHub. Version 2.3.0 includes 207 distinct skills, 13 themed plugin definitions, and the all-in-one bundle.

## Try v2.3

Download [the example HTML file](skills/system-flow-explainer/assets/image-update-flow.html) and open it locally in a browser. It shows what changes in a fictional page editor before and after publish. It needs no API, installation, or network access.

[Seven-repository comparison](docs/SKILL-COMPARISON.md) explains which gaps v2.3 filled and which comparisons have not been measured.

## Use the skills

[Agent start here: AGENTS.md](AGENTS.md) routes common requests to individual skills. For a Godot level, open [godot-map-graybox](skills/godot-map-graybox/SKILL.md) and give the chat the specific link or paste its contents.

Each folder in [skills/](skills/) is a standard Codex skill. To try one in a trusted local project, copy that folder into the project's `.agents/skills/` and invoke it by name (for example, `$claim-source-matrix`). To distribute them together, use the root `plugin.json` as the plugin package. See [OpenAI's plugin packaging guide](https://developers.openai.com/plugins/build/plugins) for local marketplace setup. This repository is not published to the public Plugins Directory.

For a one-off demo in a regular ChatGPT chat, paste the contents of a single skill’s `SKILL.md` and ask ChatGPT to follow it for your task. This does not install the plugin or make its local scripts available. Native skill uploading in ChatGPT is limited to [eligible workspaces](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

Run the scoped checks with `python tools/check_cycle.py skills/<skill-name>` (PyYAML required for the validator only). Scripted skills use the Python standard library. Structural checks and deterministic fixtures do not measure model answer quality.

## Release index

### v0.1
- [claim-source-matrix](skills/claim-source-matrix/SKILL.md) — Audit decision-relevant claims without overstating what sources prove
- [ambiguity-cartographer](skills/ambiguity-cartographer/SKILL.md) — Resolve an unclear request with a check that changes the next action
- [handoff-checkpointer](skills/handoff-checkpointer/SKILL.md) — Resume long work without repeating uncertain external actions

### v0.2
- [crosstab-audit](skills/crosstab-audit/SKILL.md) — Catch strict pooled-rate reversals on comparable strata
- [decision-expiry](skills/decision-expiry/SKILL.md) — State what would invalidate a recommendation and when to check

### v0.3
- [idea-collision-lab](skills/idea-collision-lab/SKILL.md) — Generate distinct ideas by transferring rules from other domains
- [contrastive-tutor](skills/contrastive-tutor/SKILL.md) — Diagnose a misconception with a one-variable problem pair
- [draft-fact-lock](skills/draft-fact-lock/SKILL.md) — Improve tone without changing claims or commitments

### v0.4
- [deadline-backplan](skills/deadline-backplan/SKILL.md) — Compute latest starts and margin for a dependency graph
- [benchmark-truth-label](skills/benchmark-truth-label/SKILL.md) — Report measured evidence without upgrading a proxy to a field outcome

### v0.5
- [reversible-file-plan](skills/reversible-file-plan/SKILL.md) — Preview portable bulk renames and catch unsafe collisions
- [output-contract-check](skills/output-contract-check/SKILL.md) — Verify the delivered artifact at its actual entry point

### v0.6
- [data-shape-preflight](skills/data-shape-preflight/SKILL.md) — Find malformed exports and ambiguous columns without emitting data
- [assumption-auction](skills/assumption-auction/SKILL.md) — Spend a limited verification budget on uncertainties that change the decision

### v0.7
- [prompt-route-evaluator](skills/prompt-route-evaluator/SKILL.md) — Develop positive and negative routing fixtures without pretending they ran
- [snapshot-delta-brief](skills/snapshot-delta-brief/SKILL.md) — Brief only verified changes between comparable snapshots

The repo also includes a private local marketplace entry. From the parent folder of a trusted clone run `codex plugin marketplace add ./astra-skills-lab`, then `codex plugin add astra-skills-lab@astra-lab-local` in a Codex CLI with plugin support. This is an opt-in local install; no accounts, connectors, or global publication are involved.

### v0.8
- [timeline-reconciler](skills/timeline-reconciler/SKILL.md) — Separate occurrence from observation and avoid false event ordering
- [rubric-calibrator](skills/rubric-calibrator/SKILL.md) — Separate mandatory gates, missing evidence and subjective scores

### v0.9
- [minimal-regression-case](skills/minimal-regression-case/SKILL.md) — Reduce a functional bug to a regression at the real entry point
- [secure-defaults-review](skills/secure-defaults-review/SKILL.md) — Audit authorized code for defensive policy invariants and least privilege
- [creator-angle-workbench](skills/creator-angle-workbench/SKILL.md) — Find a source-backed hook and useful audience payoff

### v0.10
- [configuration-drift-audit](skills/configuration-drift-audit/SKILL.md) — Compare allowed redacted settings and report drift without values
- [patch-review-triage](skills/patch-review-triage/SKILL.md) — Prioritize observable correctness and compatibility risks in code reviews
- [creator-repurpose-kit](skills/creator-repurpose-kit/SKILL.md) — Adapt approved evidence across formats without strengthening claims

Council inspiration: [team-attention/agent-council](https://github.com/team-attention/agent-council) demonstrates multiple perspectives followed by synthesis. This lab implements an original Codex-native workflow with a clearly labeled single-model fallback. No Claude install, external model CLI, or separate API key is needed. Normal host access and usage limits still apply.

### v0.11
- [council-review](skills/council-review/SKILL.md) — Resolve important disagreements with independent lenses and evidence-weighted synthesis

### v0.12
- [skill-improvement-loop](skills/skill-improvement-loop/SKILL.md) — Test a candidate skill against its baseline before proposing promotion
- [agent-brief-builder](skills/agent-brief-builder/SKILL.md) — Create reusable bounded worker roles without paid add-ons

### v0.13
- [visual-direction-brief](skills/visual-direction-brief/SKILL.md) — Translate a mood into specific production choices and proof checks
- [ui-state-matrix](skills/ui-state-matrix/SKILL.md) — Verify critical transitions, recovery and keyboard or touch behavior
- [responsive-layout-audit](skills/responsive-layout-audit/SKILL.md) — Find where real content breaks across viewport and container widths

### v0.14
- [photo-retouch-proof](skills/photo-retouch-proof/SKILL.md) — Correct photos non-destructively and verify the actual export
- [rough-cut-diagnostic](skills/rough-cut-diagnostic/SKILL.md) — Find the smallest video edit that restores comprehension
- [motion-graphics-cue-sheet](skills/motion-graphics-cue-sheet/SKILL.md) — Plan readable motion timing and a steady fallback

### v0.15
- [protected-crop-planner](skills/protected-crop-planner/SKILL.md) — Compute exact display crops that preserve all specified subject boxes
- [print-handoff-preflight](skills/print-handoff-preflight/SKILL.md) — Verify vendor requirements against the actual print export

### v0.16
- [caption-timing-preflight](skills/caption-timing-preflight/SKILL.md) — Find malformed SRT cues and timing or density warnings before playback
- [illustration-continuity-board](skills/illustration-continuity-board/SKILL.md) — Keep distinguishing visual details consistent without freezing composition

## Development batch

The v0.17–v0.74 entries below are untagged development checkpoints. v2.2 is the earlier 200-skill release. Many v0.29–v2.2 entries were authored while runtime and installation checks were paused; see the v2.3 release notes for separately verified work. The code and skills are MIT-licensed with no paid add-ons; normal host usage limits still apply.

### v0.17
- [error-to-workflow-check](skills/error-to-workflow-check/SKILL.md) — Turn a verified mistake into a narrow, testable safeguard
- [audio-dialogue-edit](skills/audio-dialogue-edit/SKILL.md) — Improve recorded speech without changing meaning or fabricating words
- [dependency-trust-notes](skills/dependency-trust-notes/SKILL.md) — Review package provenance and permissions before adopting a dependency

### Optional themed plugin bundles

The original Astra Skills Lab plugin still includes all skills. For a smaller install, use the Developer Workbench, Defensive Review, Visual Production, or Council and Evaluation bundle. From a GitHub checkout with its MIT LICENSE, run `python tools/build_packs.py --out ./local-build`; omit bundle names to build all four or supply specific names from [packs.json](packs.json). Each archive has the host manifest at its root. Extract it into a separate plugin folder and use a local marketplace to install it. Normal host limits apply.

### v0.18
- [plugin-bundle-preflight](skills/plugin-bundle-preflight/SKILL.md) — Prove a skill bundle is scoped, portable, and loadable without overstating tests

### v0.19
- [migration-rehearsal](skills/migration-rehearsal/SKILL.md) — Verify a migration and its rollback on a disposable synthetic copy
- [asset-provenance-ledger](skills/asset-provenance-ledger/SKILL.md) — Track source, license evidence and unknowns for creative assets
- [reproducible-demo-brief](skills/reproducible-demo-brief/SKILL.md) — Give reviewers a version-pinned demo they can replay independently

### v0.20
- [document-structure-proof](skills/document-structure-proof/SKILL.md) — Check structure and layout in the actual delivery export
- [spreadsheet-formula-audit](skills/spreadsheet-formula-audit/SKILL.md) — Trace critical formulas and compare them with simple independent calculations
- [presentation-storyboard](skills/presentation-storyboard/SKILL.md) — Build a timed deck around the audience decision and visible evidence

### v0.21
- [contrast-pair-audit](skills/contrast-pair-audit/SKILL.md) — Compute opaque sRGB contrast without assuming a compliance result
- [keyboard-path-audit](skills/keyboard-path-audit/SKILL.md) — Replay a real task using only keyboard navigation
- [design-token-map](skills/design-token-map/SKILL.md) — Separate semantic roles from literals and check theme drift

Source and coverage map: [docs/COVERAGE.md](docs/COVERAGE.md). The lab builds original no-separate-API-key workflows; the map tracks gaps instead of claiming exhaustive coverage or a verified size ranking.

### v0.22
- [alt-text-for-purpose](skills/alt-text-for-purpose/SKILL.md) — Write image alternatives that serve the actual page context
- [api-contract-diff](skills/api-contract-diff/SKILL.md) — Identify compatibility breaks from local schemas and fixtures
- [content-series-map](skills/content-series-map/SKILL.md) — Structure a multi-part series by what the audience can practice next

### v0.23
- [local-corpus-find](skills/local-corpus-find/SKILL.md) — Retrieve exact source passages from approved local text files
- [offline-pdf-text-triage](skills/offline-pdf-text-triage/SKILL.md) — Extract or verify PDF text locally and flag OCR uncertainty
- [local-media-probe](skills/local-media-probe/SKILL.md) — Check export metadata locally without a hosted inspection API

### v0.24
- [vector-export-audit](skills/vector-export-audit/SKILL.md) — Check vector assets at the real output dimensions and renderer
- [redaction-export-proof](skills/redaction-export-proof/SKILL.md) — Verify visible and hidden exposure channels in an authorized redacted copy
- [local-link-preflight](skills/local-link-preflight/SKILL.md) — Find broken relative file links without reaching the network

### v0.25
- [release-impact-map](skills/release-impact-map/SKILL.md) — Trace runtime changes to risky checks and a rollback trigger
- [test-matrix-pruner](skills/test-matrix-pruner/SKILL.md) — Reduce regression runtime without removing locked interactions
- [artifact-digest-ledger](skills/artifact-digest-ledger/SKILL.md) — Produce checksum receipts for explicitly authorized finished files

### v0.26
- [interview-to-draft](skills/interview-to-draft/SKILL.md) — Shape an interview into an accurate narrative without invented quotes
- [shot-list-from-script](skills/shot-list-from-script/SKILL.md) — Reuse existing footage and prioritize needed pickup shots
- [media-delivery-matrix](skills/media-delivery-matrix/SKILL.md) — Keep media variants and proof requirements distinct through handoff

### v0.27
- [ci-failure-triage](skills/ci-failure-triage/SKILL.md) — Find actionable failure evidence in supplied CI logs
- [container-build-rehearsal](skills/container-build-rehearsal/SKILL.md) — Validate a trusted local build without deployment or network changes
- [browser-flow-proof](skills/browser-flow-proof/SKILL.md) — Verify an owned local app through observable functional assertions

### v0.28
- [procedural-visual-study](skills/procedural-visual-study/SKILL.md) — Generate reproducible SVG geometry around protected space without an API
- [notebook-run-audit](skills/notebook-run-audit/SKILL.md) — Check a notebook from clean state instead of trusting cached outputs
- [theme-proof-sheet](skills/theme-proof-sheet/SKILL.md) — Compare visual themes on the same realistic test slice

### v0.29
- [godot-model-pipeline](skills/godot-model-pipeline/SKILL.md) — Create modular and character assets with correct scale pivots and fit
- [godot-map-graybox](skills/godot-map-graybox/SKILL.md) — Design and plan proof of traversable readable 3D levels
- [godot-scene-architecture](skills/godot-scene-architecture/SKILL.md) — Compose replaceable Godot scenes with clear state ownership

### v0.30
- [godot-lighting-language](skills/godot-lighting-language/SKILL.md) — Make level atmosphere support readable routes and renderer fallbacks
- [godot-frame-budget](skills/godot-frame-budget/SKILL.md) — Plan or interpret comparable measurements for 3D scene cost

### v0.31
- [product-spec-brief](skills/product-spec-brief/SKILL.md) — Turn a feature idea into testable product scope
- [research-theme-synthesis](skills/research-theme-synthesis/SKILL.md) — Synthesize research while tracking independent and contrary evidence
- [process-runbook-capture](skills/process-runbook-capture/SKILL.md) — Capture an operating process with checkpoints and recovery

### v0.32
- [support-ticket-triage](skills/support-ticket-triage/SKILL.md) — Rank supplied tickets using scope impact and evidence
- [support-reply-factcheck](skills/support-reply-factcheck/SKILL.md) — Check support replies for accurate claims and commitments
- [sales-call-prep](skills/sales-call-prep/SKILL.md) — Build a discovery agenda from verified account context

### v0.33
- [campaign-evidence-brief](skills/campaign-evidence-brief/SKILL.md) — Plan a measurable campaign without unsupported promises
- [reconciliation-exception-list](skills/reconciliation-exception-list/SKILL.md) — Compare ledger and statement records without forcing or posting matches
- [contract-clause-matrix](skills/contract-clause-matrix/SKILL.md) — Extract contract obligations and questions for qualified review

### v0.34
- [onboarding-role-checklist](skills/onboarding-role-checklist/SKILL.md) — Create role-based onboarding milestones with approval gates
- [capacity-scenario-board](skills/capacity-scenario-board/SKILL.md) — Compare workload to constrained operating capacity by time window
- [small-business-job-intake](skills/small-business-job-intake/SKILL.md) — Create a bounded work order and expose scope changes before commitment

### v0.35
- [task-commitment-triage](skills/task-commitment-triage/SKILL.md) — Turn notes into a clear list without inventing commitments
- [cross-export-answer](skills/cross-export-answer/SKILL.md) — Answer across supplied files while preserving scope and source provenance
- [literature-evidence-extract](skills/literature-evidence-extract/SKILL.md) — Extract comparable evidence from safe observational literature

**Target:** This lab is designed for GPT-6.3 Astra in Codex. Other hosts and models are outside this project’s compatibility scope.

### v0.36
- [context-window-budget](skills/context-window-budget/SKILL.md) — Keep evidence small without dropping the facts that drive the next action
- [existing-solution-scout](skills/existing-solution-scout/SKILL.md) — Check existing options against exact needs before rebuilding
- [delegated-evidence-slice](skills/delegated-evidence-slice/SKILL.md) — Provide just enough authorized evidence for independent subagent work

For offline skill discovery in a full checkout, use `python tools/find_skills.py "subtitle timing" --limit 5`. It reads metadata only; it does not load or run skills. Authored during the testing pause.

### v0.37
- [skill-catalog-query](skills/skill-catalog-query/SKILL.md) — Select a relevant skill from metadata without loading the whole library
- [property-invariant-design](skills/property-invariant-design/SKILL.md) — Design reusable functional invariants and small reproducible counterexamples
- [reference-to-recipe](skills/reference-to-recipe/SKILL.md) — Create an original, portable recipe from authorized examples

### v0.38
- [data-join-cardinality](skills/data-join-cardinality/SKILL.md) — Detect row multiplication and mismatches before a data join
- [synthetic-fixture-forge](skills/synthetic-fixture-forge/SKILL.md) — Create tiny harmless datasets that isolate one behavior
- [chart-fit-selector](skills/chart-fit-selector/SKILL.md) — Choose a chart that matches the question and avoids misleading encodings

### v0.39
- [roadmap-dependency-map](skills/roadmap-dependency-map/SKILL.md) — Make product sequencing explainable without inventing delivery promises
- [vendor-requirement-scorecard](skills/vendor-requirement-scorecard/SKILL.md) — Compare vendor offers against documented requirements without buying
- [retrieval-practice-kit](skills/retrieval-practice-kit/SKILL.md) — Turn supplied lessons into recall and transfer practice

### v0.40
- [units-and-bases-check](skills/units-and-bases-check/SKILL.md) — Catch wrong denominators, inconsistent units, and percentage-point mistakes.
- [subtitle-localization-brief](skills/subtitle-localization-brief/SKILL.md) — Localize timed subtitles with readable cue lengths and a review queue.
- [tiny-experiment-designer](skills/tiny-experiment-designer/SKILL.md) — Turn a vague comparison into a bounded test with an honest decision rule.

### v0.41
- [parametric-concept-model](skills/parametric-concept-model/SKILL.md) — Build editable concept models with datums, named dimensions, and clear variant checks.
- [terrain-section-first](skills/terrain-section-first/SKILL.md) — Compare early terrain and site layouts with sections before spending time on 3D detail.
- [drawing-reference-audit](skills/drawing-reference-audit/SKILL.md) — Find missing civil drawing callouts, ambiguous targets, and revision conflicts.

### v0.42
- [contact-sheet-storyline](skills/contact-sheet-storyline/SKILL.md) — Sequence photo essays without inventing chronology.
- [mixed-light-shot-map](skills/mixed-light-shot-map/SKILL.md) — Plan mixed-light photography with an intentional color anchor.
- [foley-material-audition](skills/foley-material-audition/SKILL.md) — Compare practical Foley materials against the action.

### v0.43
- [motif-variation-planner](skills/motif-variation-planner/SKILL.md) — Plan distinct variations that retain musical identity.
- [audio-depth-storyboard](skills/audio-depth-storyboard/SKILL.md) — Design a sound scene with readable foreground and depth.
- [match-cut-field-plan](skills/match-cut-field-plan/SKILL.md) — Prepare compatible framing and fallback coverage for a match cut.

### v0.44
- [silent-coverage-map](skills/silent-coverage-map/SKILL.md) — Make mute-first video coverage communicate setup, action, and consequence.
- [symbol-family-grammar](skills/symbol-family-grammar/SKILL.md) — Define a consistent icon grammar without relying on color.
- [type-only-hierarchy-test](skills/type-only-hierarchy-test/SKILL.md) — Diagnose reading-order problems in typography-led designs.

### v0.45
- [spatial-layer-passport](skills/spatial-layer-passport/SKILL.md) — Document spatial layer provenance and intended use.
- [coordinate-metadata-triage](skills/coordinate-metadata-triage/SKILL.md) — Explain suspected coordinate mismatches without guessing a transform.
- [map-legend-reconciliation](skills/map-legend-reconciliation/SKILL.md) — Reconcile mapped symbols with legends and labels.

### v0.46
- [cad-layer-crosswalk](skills/cad-layer-crosswalk/SKILL.md) — Prepare a reversible crosswalk for CAD layers.
- [adjacency-tradeoff-sketch](skills/adjacency-tradeoff-sketch/SKILL.md) — Compare competing room adjacencies in quick zone diagrams.
- [arrival-journey-storyboard](skills/arrival-journey-storyboard/SKILL.md) — Trace arrival journeys and pinpoint ambiguous decisions.

### v0.47
- [field-observation-brief](skills/field-observation-brief/SKILL.md) — Translate conceptual unknowns into evidence requests.
- [stakeholder-comment-disposition](skills/stakeholder-comment-disposition/SKILL.md) — Track comment decisions without silently closing conflicts.
- [handoff-dependency-cards](skills/handoff-dependency-cards/SKILL.md) — Map which design handoffs require which input maturity.

### v0.48
- [migration-lock-budget](skills/migration-lock-budget/SKILL.md) — Separate lock-sensitive schema work from long backfills.
- [timezone-boundary-tracer](skills/timezone-boundary-tracer/SKILL.md) — Trace calendar intent and timestamps through a scheduling path.
- [queue-replay-planner](skills/queue-replay-planner/SKILL.md) — Plan job replay without duplicating completed side effects.

### v0.49
- [disk-growth-forecaster](skills/disk-growth-forecaster/SKILL.md) — Estimate peak overlapping local storage rather than final size alone.
- [configuration-precedence-map](skills/configuration-precedence-map/SKILL.md) — Trace configuration resolution through overrides and defaults.
- [schema-drift-translator](skills/schema-drift-translator/SKILL.md) — Map schema changes with explicit reversible conversions.

### v0.50
- [batch-resume-checkpoint](skills/batch-resume-checkpoint/SKILL.md) — Resume durable work units without trusting partial outputs.
- [encoding-loss-diagnosis](skills/encoding-loss-diagnosis/SKILL.md) — Tell recoverable decoding errors from irreversible loss.
- [dependency-removal-plan](skills/dependency-removal-plan/SKILL.md) — Plan staged removal based on all actual uses.

### v0.51
- [godot-save-shape-review](skills/godot-save-shape-review/SKILL.md) — Plan resilient save records independent of scene-tree paths.
- [godot-input-context-map](skills/godot-input-context-map/SKILL.md) — Prevent one control from leaking across input contexts.
- [godot-modular-room-kit](skills/godot-modular-room-kit/SKILL.md) — Specify modular room connections and visual variations.

### v0.52
- [sampling-sanity](skills/sampling-sanity/SKILL.md) — Identify missing groups and selection bias before summarizing a sample.
- [missingness-pattern-map](skills/missingness-pattern-map/SKILL.md) — Distinguish unknown, not applicable, and observed zero.
- [measurement-resolution-check](skills/measurement-resolution-check/SKILL.md) — Prevent false precision in rounded or coarse measurements.

### v0.53
- [evidence-caption-writer](skills/evidence-caption-writer/SKILL.md) — Write captions that separate observation from explanation.
- [chronology-with-unknowns](skills/chronology-with-unknowns/SKILL.md) — Order supported events without inventing missing dates.
- [editorial-example-swap](skills/editorial-example-swap/SKILL.md) — Rewrite examples with fictional data and preserved reasoning.

### v0.54
- [campaign-artboard-kit](skills/campaign-artboard-kit/SKILL.md) — Draft an editable campaign artboard family using local assets.
- [offline-course-path](skills/offline-course-path/SKILL.md) — Build a course-like path without account or enrollment requirements.
- [local-crm-opportunity-brief](skills/local-crm-opportunity-brief/SKILL.md) — Turn pipeline records into an evidence-backed opportunity and next-step list.

### v0.55
- [calendar-export-window-finder](skills/calendar-export-window-finder/SKILL.md) — Find candidate meeting times from supplied schedules without sending invitations.
- [local-kpi-report-builder](skills/local-kpi-report-builder/SKILL.md) — Produce a reproducible KPI brief from local sources without querying a service.

### 150-skill development milestone

v0.55 reaches 150 distinct Codex skills and 13 themed plugin definitions, plus the all-in-one bundle. The catalog includes development, AI workflows, design and media, Godot, built environment, business, and data. Three standout workflows are Council Review for independent perspectives, Godot Map Graybox for playable layouts, and Drawing Reference Audit for evidence-backed coordination.

The Local Catalog Alternatives pack covers editable campaign artboards, independent study paths, local CRM review, calendar-export scheduling, and static KPI reports. These are original offline counterparts inspired by the [public OpenAI plugin overview](https://openai.com/business/plugins/), not clones or replacements for live accounts, services, or the full catalog. No separate API or paid add-on is needed for these workflows; Codex access and its usual limits still apply.

Authoring stopped at the requested cap. Runtime and installation tests remained paused; hourly checkpoints are not tagged releases.

### v0.56
- [stable-cursor-pagination](skills/stable-cursor-pagination/SKILL.md) — Design cursors with deterministic ordering and explicit consistency semantics.
- [idempotent-write-contract](skills/idempotent-write-contract/SKILL.md) — Specify repeated-write behavior with durable operation identity.
- [api-error-envelope](skills/api-error-envelope/SKILL.md) — Separate stable error codes from mutable human language and details.

### v0.57
- [optimistic-edit-reconciliation](skills/optimistic-edit-reconciliation/SKILL.md) — Preserve local edits while resolving version conflicts deliberately.
- [webhook-consumer-contract](skills/webhook-consumer-contract/SKILL.md) — Handle delivery duplication and ordering without assuming exactly-once delivery.
- [compatibility-version-ladder](skills/compatibility-version-ladder/SKILL.md) — Sequence compatible releases before removing retired fields.

### v0.58
- [module-boundary-carve](skills/module-boundary-carve/SKILL.md) — Choose a module seam based on independent behavior and change ownership.
- [logging-redaction-design](skills/logging-redaction-design/SKILL.md) — Preserve diagnostic context without logging raw payloads or secrets.
- [transactional-event-handoff](skills/transactional-event-handoff/SKILL.md) — Plan a durable handoff between committed state and asynchronous event delivery.

### v0.59
- [csv-import-preview](skills/csv-import-preview/SKILL.md) — Design imports that show proposed changes before mutating records.
- [archive-soft-delete-lifecycle](skills/archive-soft-delete-lifecycle/SKILL.md) — Define archive restore and purge semantics before implementing deletion.
- [file-format-signature-routing](skills/file-format-signature-routing/SKILL.md) — Route files by trustworthy format evidence and reject ambiguity safely.

### v0.60
- [runtime-capability-negotiation](skills/runtime-capability-negotiation/SKILL.md) — Design explicit feature detection and usable degradation.
- [cli-stream-contract](skills/cli-stream-contract/SKILL.md) — Keep machine output, user diagnostics and exit outcomes predictable.
- [configuration-example-sync](skills/configuration-example-sync/SKILL.md) — Prevent examples from drifting away from declared config behavior.

### v0.61
- [interactive-upgrade-state](skills/interactive-upgrade-state/SKILL.md) — Define update progress and recovery with explicit state transitions.
- [structured-export-contract](skills/structured-export-contract/SKILL.md) — Specify export grain, escaping, versions and parseable metadata.
- [permission-state-ui-contract](skills/permission-state-ui-contract/SKILL.md) — Represent consent, denial and revocation as distinct product states.

### v0.62
- [immutable-value-normalizer](skills/immutable-value-normalizer/SKILL.md) — Separate display representations from safe canonical identities.
- [client-retry-budget](skills/client-retry-budget/SKILL.md) — Bound retries to reduce hangs and avoid repeating non-idempotent operations.

### v0.63
- [intrinsic-space-reservation](skills/intrinsic-space-reservation/SKILL.md) — Reserve correct space for lazy media and fallbacks.
- [hydration-parity-trace](skills/hydration-parity-trace/SKILL.md) — Find the smallest cause of inconsistent initial rendering.
- [live-announcement-design](skills/live-announcement-design/SKILL.md) — Design useful status announcements without repeated speech.

### v0.64
- [forced-color-resilience](skills/forced-color-resilience/SKILL.md) — Keep controls distinguishable when authored colors are replaced.
- [scroll-position-continuity](skills/scroll-position-continuity/SKILL.md) — Preserve the visible item's identity and offset across mutations.
- [layout-thrash-isolation](skills/layout-thrash-isolation/SKILL.md) — Trace layout jank to a measurable read-write sequence.

### v0.65
- [client-bundle-boundary](skills/client-bundle-boundary/SKILL.md) — Move optional code off the critical path without avoidable request waterfalls.
- [motion-alternative-design](skills/motion-alternative-design/SKILL.md) — Keep the meaning of transitions while replacing unnecessary movement.
- [stale-response-reconciliation](skills/stale-response-reconciliation/SKILL.md) — Scope async results to the user intent that produced them.

### v0.66
- [responsive-image-source-selection](skills/responsive-image-source-selection/SKILL.md) — Match image display sizes and resource choices instead of shipping a universal asset.

### v0.67
- [decimal-policy-map](skills/decimal-policy-map/SKILL.md) — Make precision, rounding and unit policy executable.
- [transaction-retry-contract](skills/transaction-retry-contract/SKILL.md) — Prevent partial effects and duplication across transaction retries.
- [compound-index-query-fit](skills/compound-index-query-fit/SKILL.md) — Connect index choices to predicates, sorting and data distribution.

### v0.68
- [state-transition-table](skills/state-transition-table/SKILL.md) — Turn scattered branching into an explicit transition contract.
- [domain-identity-boundaries](skills/domain-identity-boundaries/SKILL.md) — Separate stable entity identity from display fields and foreign identifiers.
- [clock-seam-tests](skills/clock-seam-tests/SKILL.md) — Design deterministic tests at precise time boundaries.

### v0.69
- [adapter-contract-fixtures](skills/adapter-contract-fixtures/SKILL.md) — Isolate provider representation at a tested adapter boundary.
- [serialization-compatibility-probe](skills/serialization-compatibility-probe/SKILL.md) — Design format evolution checks across mixed versions.
- [cache-invalidation-map](skills/cache-invalidation-map/SKILL.md) — Invalidate relevant cache entries without clearing unrelated content.

### v0.70
- [aggregate-invariant-tests](skills/aggregate-invariant-tests/SKILL.md) — Define independent invariants for derived totals.

### v0.71
- [request-deadline-budget](skills/request-deadline-budget/SKILL.md) — Distribute a single deadline across the downstream critical path.
- [telemetry-label-budget](skills/telemetry-label-budget/SKILL.md) — Bound metric dimensions without losing useful splits.
- [trace-gap-locator](skills/trace-gap-locator/SKILL.md) — Locate likely instrumentation gaps without confusing absence with sampling.

### v0.72
- [alert-action-contract](skills/alert-action-contract/SKILL.md) — Design actionable alerts tied to user impact and recovery.
- [deploy-population-segmentation](skills/deploy-population-segmentation/SKILL.md) — Specify a rollout cohort and meaningful expansion gates.
- [feature-flag-retirement](skills/feature-flag-retirement/SKILL.md) — Remove completed rollout branching safely and in the right order.

### v0.73
- [graceful-shutdown-contract](skills/graceful-shutdown-contract/SKILL.md) — Plan admission stop and bounded draining within the termination window.
- [cache-freshness-contract](skills/cache-freshness-contract/SKILL.md) — Set freshness guarantees across client service and origin caches.
- [rollback-compatibility-gate](skills/rollback-compatibility-gate/SKILL.md) — Decide whether rollback is compatible with records already written.

### v0.74
- [service-dependency-degradation](skills/service-dependency-degradation/SKILL.md) — Preserve core application behavior during dependency failures.

### v2.2: 200 skills
Adds 50 software-development skills spanning frontend implementation, API contracts, persistence, compatibility, deployment, and observability. That release included 200 distinct skills and 13 themed plugin definitions, plus the all-in-one bundle. Runtime and installation checks remained deferred. The v0.55 section above records an earlier checkpoint.


## v2.3 additions

- [system-flow-explainer](skills/system-flow-explainer/SKILL.md) — Build a self-contained interactive explainer with truthful state changes.
- [first-screen-evidence](skills/first-screen-evidence/SKILL.md) — Gate the first screen with comparable evidence rather than generic style preferences.
- [design-regression-contract](skills/design-regression-contract/SKILL.md) — Define testable design invariants and intentional exceptions before editing.
- [minimum-diff-proof](skills/minimum-diff-proof/SKILL.md) — Prove that a narrow patch fully solves the request without overbuilding.
- [skill-chain-dispatch](skills/skill-chain-dispatch/SKILL.md) — Compose a small sequence of verified handoffs without external automation.
- [spec-decision-interview](skills/spec-decision-interview/SKILL.md) — Turn implementation-changing decisions into observable acceptance examples.
- [defensive-finding-evidence](skills/defensive-finding-evidence/SKILL.md) — Make defensive review findings traceable, bounded, and ready for remediation.
