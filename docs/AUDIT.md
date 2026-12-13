# Skill quality audit

Frozen input: 207 skills on the pre-consolidation inventory. The audit classifies all 207: 66 KEEP, 84 DEEPEN, 53 MERGE, 4 CUT. The accepted plan retains 150. DEEPEN means useful but a candidate for greater specificity; the 30 priority improvements are tracked separately.

Phase 3 implemented all redirects and retained variants, and added 30 checked priority field guides. Other DEEPEN rows are candidates for future work, not claims of completed rewrites.

The [measurement CSV](AUDIT-MEASUREMENTS.csv) records bytes, numbered steps, support files, and example and lexical-overlap signals. The median was 664 bytes and 85 files were under 500 bytes; both external review measurements reproduced. Cache Invalidation Map was 349 bytes with three instructions and no supplemental files. Length alone is not quality. Shared-keyword Jaccard overlap and word-based checkability signals locate likely issues; decisions were made from workflow inputs, outputs and supporting examples. Do not interpret these heuristics as model performance.

Equivalent workflows are merged when a scoped branch retains different evidence needs; read-only control review is not combined with probing or reproduction. For each MERGE, the target must carry a dedicated variant reference. A CUT has no automatic replacement.

| Skill | Decision | Reason / redirect |
| --- | --- | --- |
| `adapter-contract-fixtures` | MERGE | Canonical-domain adapter cases are already consumer compatibility fixtures; retain field/error translation examples. Redirect: `api-contract-diff`. |
| `adjacency-tradeoff-sketch` | DEEPEN | Early room/site relationship comparisons need a scored adjacency graph and explicit non-code-compliance caveat. |
| `agent-brief-builder` | DEEPEN | Own portable role brief and write-scope boundaries; add a minimal independent evidence-packet mode and label real vs simulated workers. |
| `aggregate-invariant-tests` | MERGE | An independent totals oracle and replay/reversal cases are a specialized invariant family. Redirect: `property-invariant-design`. |
| `alert-action-contract` | KEEP | Alert-to-operator routing and user-visible impact define a distinct signal design workflow. |
| `alt-text-for-purpose` | KEEP | Determines purpose from the actual surface and produces exact alternative text, including functional, decorative, and complex-chart cases. |
| `ambiguity-cartographer` | KEEP | Decides between user-intent interpretations without conflating reversible action and implied authorization. |
| `api-contract-diff` | DEEPEN | A concrete direction-sensitive compatibility review; add fixtures for mixed versions, serializers, and adapter translation. |
| `api-error-envelope` | MERGE | Stable errors are an API boundary; carry the human text versus machine code versus details rubric into an error fixture. Redirect: `api-contract-diff`. |
| `archive-soft-delete-lifecycle` | MERGE | Archive, restore and purge form a lifecycle transition case; keep visibility, retention, and irreversible purge guards. Redirect: `state-transition-table`. |
| `arrival-journey-storyboard` | MERGE | Conceptual arrival mode and visible cue checks extend slope/arrival/site-section evaluation; include a route-only mode for level sites. Redirect: `terrain-section-first`. |
| `artifact-digest-ledger` | KEEP | Scoped SHA-256 helper proves byte identity with a trusted receipt, not usability or provenance. |
| `asset-provenance-ledger` | KEEP | Source, license and usage evidence support a distinct publish-readiness decision without inventing rights. |
| `assumption-auction` | MERGE | Before selecting a recommendation, the cheapest pivotal check is the same decision-receipt method's predecision stage; keep resource budget and decision-sensitivity ordering. Redirect: `decision-expiry`. |
| `audio-depth-storyboard` | KEEP | Plans intelligibility and near/mid/far sonic cues with a busiest-beat mono check; neither selecting timbres nor editing already-recorded dialogue. |
| `audio-dialogue-edit` | KEEP | Actual speech cleanup with A/B loudness and meaning protection, room-tone joins, and listening proof; distinct from creative audio planning. |
| `batch-resume-checkpoint` | KEEP | Unit-ID durability and on-disk reconciliation are concrete batch implementation concerns beyond narrative handoff. |
| `benchmark-truth-label` | MERGE | Decision-quality evidence is a stage of skill evaluation; preserve measured versus inferred claims and explicit not-run labels. Redirect: `skill-improvement-loop`. |
| `browser-flow-proof` | KEEP | Owned-browser user-state, persistence, reload and assertion evidence differ from artifact-delivery checks. |
| `cache-freshness-contract` | DEEPEN | Make cross-layer age and read-after-write behavior testable with mutation-driven invalidation and outage examples. |
| `cache-invalidation-map` | MERGE | Mutation-to-key mapping is the write-side mechanism of enforceable freshness; preserve relevant and irrelevant mutation tests. Redirect: `cache-freshness-contract`. |
| `cad-layer-crosswalk` | KEEP | Maps conventions before CAD export through explicit equivalence/unknowns; distinct from map symbol legend and geographic metadata. |
| `calendar-export-window-finder` | KEEP | Offline interval-scheduling problem with distinct recurrence/time-zone constraints. |
| `campaign-artboard-kit` | MERGE | Creates the same campaign production brief/graphic, specialized to editable master and format variants. Keep offline SVG/template output, role tokens, safe areas and reflow proofs as an optional target branch. Redirect: `visual-direction-brief`. |
| `campaign-evidence-brief` | MERGE | Shares test design, denominator, comparison and honest causal limits; keep campaign branch with supported offer, channel-vs-outcome, creative and do-not-launch boundaries. Redirect: `tiny-experiment-designer`. |
| `capacity-scenario-board` | DEEPEN | Time-bucket bottleneck and shared-resource stress tests are specific; deepen bottleneck arithmetic and synchronized demand. |
| `caption-timing-preflight` | KEEP | Executable local SRT range/density preflight plus explicit playback boundary; localization translates intent and preserves cue constraints instead. |
| `chart-fit-selector` | KEEP | Selecting a representation or no chart with defensible encoding and delivery-size evidence is a distinct output decision. |
| `chronology-with-unknowns` | MERGE | Exact/range/order-only story chronology duplicates event-versus-report normalization and conflict handling; add narrative output option. Redirect: `timeline-reconciler`. |
| `ci-failure-triage` | DEEPEN | Pin failing job/step, earliest causal evidence, environment parity, and one discriminating next check. |
| `claim-source-matrix` | DEEPEN | Canonical publication claim adjudication with verdicts and exact locators; add evidence-family tracking plus separate optional caption and support-policy output modes. |
| `cli-stream-contract` | MERGE | Retain a CLI profile with stdout/stderr, exit status, partial files, and cancellation; these are receiver-entry-point checks. Redirect: `output-contract-check`. |
| `client-bundle-boundary` | DEEPEN | Distinct startup-versus-lazy interaction cost tradeoff; add a dependency-chain example and a cold-route and first-use delta table with load failure evidence. |
| `client-retry-budget` | MERGE | Per-attempt backoff/cancellation allocates the same single caller budget; preserve repeat-safety and final error behavior. Redirect: `request-deadline-budget`. |
| `clock-seam-tests` | MERGE | Preserve wall/calendar/monotonic distinction and injectable before-at-after tests as the tracing verification stage. Redirect: `timezone-boundary-tracer`. |
| `compatibility-version-ladder` | MERGE | The supported consumer matrix and fallback sunset rules are the rollout branch of the same compatibility workflow. Redirect: `api-contract-diff`. |
| `compound-index-query-fit` | KEEP | Predicate/order shape, plan evidence and write amplification determine a distinct database tuning decision. |
| `configuration-drift-audit` | DEEPEN | Has an executable redacted comparator; add effective-precedence and example-to-parser modes without exposing values. |
| `configuration-example-sync` | MERGE | Examples are a static comparator input against parser defaults, required and deprecated keys; preserve synthetic placeholder rule. Redirect: `configuration-drift-audit`. |
| `configuration-precedence-map` | MERGE | The same intended vs effective comparison needs declared winners and absence/empty/null before drift classification. Redirect: `configuration-drift-audit`. |
| `contact-sheet-storyline` | DEEPEN | Still-image gallery sequencing and misrepresented chronology are distinct from video pick-up planning; add a worked ordered contact sheet with anchors and truthful date/context labels. |
| `container-build-rehearsal` | KEEP | Trusted local build isolation and runnable artifact verification are separate from just examining CI logs. |
| `content-series-map` | KEEP | Dependency ordering across several content installments is distinct from one source's angles or format variants. |
| `context-window-budget` | KEEP | Context projection without losing decisive evidence or authority; different from resume checkpoint and narrative briefing. |
| `contract-clause-matrix` | KEEP | Versioned extraction of literal obligations with definitions/exhibits and reviewer escalation; no sign-or-enforceability advice. |
| `contrast-pair-audit` | KEEP | Executable offline ratio check with explicit thresholds and a distinct rendered-color sampling procedure; no generic contrast claim is accepted. |
| `contrastive-tutor` | MERGE | Minimal paired diagnostic fits retrieval kit's contrast case; preserve paired prompts that differentiate misconceptions and adaptive remediation. Redirect: `retrieval-practice-kit`. |
| `coordinate-metadata-triage` | DEEPEN | Own coordinate/overlay diagnosis; add companion provenance handoff mode that never invents CRS or certifies survey boundaries. |
| `council-review` | DEEPEN | Preserve independent lenses, honest same-session fallback, contested evidence resolution and decision accountability; add lock rubric and judge disagreement protocol. |
| `creator-angle-workbench` | DEEPEN | Own audience/payoff and supported hook selection; add separate approved-source cross-format branch. |
| `creator-repurpose-kit` | MERGE | Workbench already adapts proof by medium; preserve approved claim/quote lock, rights check and independently usable format variants. Redirect: `creator-angle-workbench`. |
| `cross-export-answer` | KEEP | Scoping authorized evidence and retaining source IDs through deduplication differ from joining data for analysis. |
| `crosstab-audit` | DEEPEN | Exact reversal detection is strong; document comparable denominators, repeated units and target-population weights with counterexamples. |
| `csv-import-preview` | KEEP | A domain-level import proposal and commit/undo contract differs from read-only structural validation. |
| `data-join-cardinality` | KEEP | Multiplicities, null semantics and estimated output grain are computationally distinct from shape checking. |
| `data-shape-preflight` | DEEPEN | Build on the value-free validator with explicit format/encoding gate and preservation cases; don't advertise unsupported automatic cleanup. |
| `deadline-backplan` | DEEPEN | Fixed-date latest-safe-start reasoning needs explicit calendars, critical path/slack and infeasibility response, not flexible roadmap buckets. |
| `decimal-policy-map` | KEEP | Executable rounding rules and boundary behavior differ from presentation precision for quantitative evidence. |
| `decision-expiry` | DEEPEN | Preserve observable reopen thresholds and safe fallback; add predecision check prioritization without automatic monitoring. |
| `defensive-finding-evidence` | DEEPEN | Add harmless evidence pointers, scope, confidence, fix validation and uncertainty rules without exploit reproduction. |
| `delegated-evidence-slice` | MERGE | Portable worker brief already pins scope, inputs, stopping and return; preserve blind independent judgment, bounded expansion and evidence labels. Redirect: `agent-brief-builder`. |
| `dependency-removal-plan` | DEEPEN | Removal graphs across build paths, configuration, and old readers merit staged proofs and a flag-retirement branch. |
| `dependency-trust-notes` | KEEP | Authorized package provenance and permission review has a distinct supply-chain decision from app default review. |
| `deploy-population-segmentation` | MERGE | Cohort selection, parity, observation window and expansion/stop criteria instantiate the release verification plan. Redirect: `release-impact-map`. |
| `design-regression-contract` | KEEP | Protects agreed visual and functional invariants across a redesign using aligned before/after fixtures; different from first-screen cue visibility or a full task replay. |
| `design-token-map` | KEEP | Maps actual visual roles to aliases, themes, and consumers, including drift and cycle checks; produces token decisions rather than aesthetic proofs. |
| `disk-growth-forecaster` | CUT | The current standalone storage inventory/reserve prompt lacks a reusable forecast method; storage headroom is an input to release/batch planning. No redirect. |
| `document-structure-proof` | KEEP | Checks real document hierarchy and rendered delivery artifact separately; not a claim or link checker. |
| `domain-identity-boundaries` | DEEPEN | Collision, alias, and rename policy have distinct persistent-data consequences; add normalization and historical migration cases. |
| `draft-fact-lock` | KEEP | Preserves source invariants while changing audience or tone; does not claim independent validation of source truth. |
| `drawing-reference-audit` | DEEPEN | Canonical package QA of revision conflicts and unresolved targets; add sheet symbol-reconciliation mode with exact locators. |
| `editorial-example-swap` | MERGE | Example substitution is a constrained edit: preserve teaching invariant while changing identifying fixtures and retest answer reachability. Redirect: `draft-fact-lock`. |
| `encoding-loss-diagnosis` | MERGE | Encoding failure is an ingestion stop case; preserve source bytes, plausible round trips and irrecoverable-loss escalation. Redirect: `data-shape-preflight`. |
| `error-to-workflow-check` | MERGE | A verified near miss is a concrete entry mode for paired improvement tests; retain cheapest observable signal, neighboring honest case and no automatic modification. Redirect: `skill-improvement-loop`. |
| `evidence-caption-writer` | MERGE | Image caption is a presentation mode for claim adjudication; preserve crop/scale/filter/simulation disclosures and stated-versus-inferred split. Redirect: `claim-source-matrix`. |
| `existing-solution-scout` | KEEP | An explicit reuse-vs-adapt-vs-build decision with required interface, negative probe and provenance is distinct. |
| `feature-flag-retirement` | MERGE | A flag is a staged consumer dependency; retain old reader, config cleanup and permanent-behavior constraints. Redirect: `dependency-removal-plan`. |
| `field-observation-brief` | MERGE | Unknown site conditions become explicit evidence requests in the terrain workflow; keep place, requested record, viewpoint and evidence limits. Redirect: `terrain-section-first`. |
| `file-format-signature-routing` | MERGE | Format routing is the earliest ingestion gate; keep bounded signature/parser confidence and reject ambiguity without execution. Redirect: `data-shape-preflight`. |
| `first-screen-evidence` | DEEPEN | Distinct initial-viewport cue/action test; add a capture protocol and fixture for zoom, consent or sticky overlays, and unmatched baselines, with an observed-versus-planned matrix. |
| `foley-material-audition` | DEEPEN | Matched recording/perceptual A/B of candidate effects against picture is distinct from cue-depth planning; add an audition scorecard and one artifact-based fixture. |
| `forced-color-resilience` | DEEPEN | Forced-color system mapping and geometry-preserved states are independent of ordinary palette contrast; add checks for boundaries, selected state, disabled state, focus and icons under actual forced-color rendering. |
| `godot-frame-budget` | DEEPEN | Add renderer/device budget and repeatable route fixtures with p50/p95 frame times, warm-versus-cold measurements and headless versus device boundaries. |
| `godot-input-context-map` | DEEPEN | Add a context ownership table and synthetic traces covering held buttons, touch cancellation, controller disconnect, pause, scene swap and a fresh press after resume. |
| `godot-lighting-language` | KEEP | Distinct lighting proof zone connects art direction to player readability and renderer fallbacks; not a frame budget or generic palette exercise. |
| `godot-map-graybox` | DEEPEN | Add a reusable measured route fixture and separate body/NavMesh/camera-sweep checks, plus turnaround and alternate route tests before detail. |
| `godot-model-pipeline` | DEEPEN | Owns asset/import and reimport boundaries; expand with modular-kit grid, pivots, sockets and seam ownership plus two assemblies proved from real gameplay camera. |
| `godot-modular-room-kit` | MERGE | An authored modular-kit branch of Godot asset modeling: both use the same player-scaled grid, pivots and visual/collision split. Keep door sockets, seam ownership, and paired assemblies in target. Redirect: `godot-model-pipeline`. |
| `godot-save-shape-review` | DEEPEN | Distinct durable game-state contract; add toy save upgrade and corrupt-save fallback, durable IDs, and backup/unrecognized-version examples on copies. |
| `godot-scene-architecture` | DEEPEN | Add a worked scene tree and lifetime table, swap/reload and free checks, plus a shared-Resource mutation counterexample and reimport-safe wrapper. |
| `graceful-shutdown-contract` | KEEP | Admission halt, draining and shutdown timeout have a distinct process ownership and lifecycle contract. |
| `handoff-checkpointer` | DEEPEN | Preserve pause/resume side-effect state and repeat prevention; add unknown outcome, action ledger and external-effect restart checks. |
| `handoff-dependency-cards` | MERGE | Input maturity/assumption gating and downstream recheck are a discipline-specific dependency map, not a worker checkpoint. Redirect: `roadmap-dependency-map`. |
| `hydration-parity-trace` | DEEPEN | Specific server versus first-client-render diagnosis; add expected server/first-render/post-effect captures and a deterministic fixture contrasting hard reload with client navigation. |
| `idea-collision-lab` | CUT | General brainstorming variation has no differentiating tool or artifact beyond distinct framing, and closest concrete creator/product workflows already ask for materially different options. No redirect. |
| `idempotent-write-contract` | DEEPEN | Distinct concurrency and durable outcome problem; add process crash cases and whole-transaction retry boundaries. |
| `illustration-continuity-board` | KEEP | Enforces stable silhouette and identifiable details across scenes while allowing pose, framing and light variation; distinct from sequencing photos or making an art direction brief. |
| `immutable-value-normalizer` | MERGE | Normalization and equality fixtures decide durable identity; retain original display, collision and rule-version policy. Redirect: `domain-identity-boundaries`. |
| `interactive-upgrade-state` | MERGE | Stage/activate/recover is an explicit guarded state machine; retain restart, previous known-good state and disk headroom example. Redirect: `state-transition-table`. |
| `interview-to-draft` | KEEP | Has transcript-native quote fidelity and narrative construction; generic claim checks cannot produce or verify a narrative quote sequence. |
| `intrinsic-space-reservation` | MERGE | Media and embed wrapper sizing is the geometry branch of the same responsive-media authoring and verification workflow. Preserve ratio sources, breakpoint behavior, and success/slow/failure layout proof, including embeds. Redirect: `responsive-image-source-selection`. |
| `keyboard-path-audit` | KEEP | Precise task replay reports actual key sequence, focus, and widget-specific mechanics rather than only enumerating UI states. |
| `layout-thrash-isolation` | DEEPEN | Trace-driven runtime geometry diagnosis, unlike responsive layout inspection or media slot reservation; add a bad trace/good trace sample, timing evidence, and correctness guard. |
| `literature-evidence-extract` | DEEPEN | Structured observational-study extraction precedes claim verdicts; add abstract/full-text evidence coverage and distinguish outcome, estimate, uncertainty and cohort overlap. |
| `live-announcement-design` | MERGE | Async status announcements are UI state behavior. Keep the silent/polite/urgent decision, coalescing and no-focus-steal guard. Redirect: `ui-state-matrix`. |
| `local-corpus-find` | KEEP | Operational local passage retrieval with precise locators, not editorial assessment. |
| `local-crm-opportunity-brief` | DEEPEN | Pipeline evidence and history precede call prep; preserve CRM snapshot workflow and add a narrow discovery-agenda branch to same evidence base. |
| `local-kpi-report-builder` | KEEP | Local reproducible source-to-metric tie-out is a distinct user deliverable, not just an arithmetic correctness gate. |
| `local-link-preflight` | KEEP | Has executable scoped path/symlink check and documented omissions; no replacement in editorial export proof. |
| `local-media-probe` | MERGE | Per-file technical export verification is the measurement branch of media delivery, with the same input and acceptance spec. Preserve a single-file entry route, the file-only ffprobe command and technical-versus-playback distinction. Redirect: `media-delivery-matrix`. |
| `logging-redaction-design` | MERGE | Log allowlists and fictional tests are the secure-by-default observability branch; preserve serialization boundary and length constraints. Redirect: `secure-defaults-review`. |
| `map-legend-reconciliation` | MERGE | Second sheet-package proof alongside callouts; preserve symbol inventory, unclassified marks and sheet-specific legend mismatch cases. Redirect: `drawing-reference-audit`. |
| `match-cut-field-plan` | MERGE | A shot list/pick-up option for transitions that depend on matched framing and motion. Preserve outgoing/incoming frame coordinates, direction and a clean alternate in the target. Redirect: `shot-list-from-script`. |
| `measurement-resolution-check` | MERGE | Reporting increment is an input qualifier to numeric comparisons; preserve the difference between resolution and accuracy. Redirect: `units-and-bases-check`. |
| `media-delivery-matrix` | DEEPEN | Support one export or many with local ffprobe evidence, false-friend checks for average versus constant frame rate, and per-target actual playback labels. |
| `migration-lock-budget` | MERGE | Add a separate engine-specific lock and phased backfill gate to rehearsal; don't conflate sandbox timing and production evidence. Redirect: `migration-rehearsal`. |
| `migration-rehearsal` | DEEPEN | Disposable upgrade/interrupt/restore checks and declared data invariants have high impact; include lock budget and restoration proof. |
| `minimal-regression-case` | DEEPEN | Add a deterministic fail-before/pass-after record, reduction log and assertion against neighboring behavior. |
| `minimum-diff-proof` | DEEPEN | Bind exact request to baseline, smallest change, behavior and non-change evidence, with a stop rule. |
| `missingness-pattern-map` | KEEP | Missing vs not-applicable vs zero and sensitivity analysis merit a distinct data-quality decision. |
| `mixed-light-shot-map` | DEEPEN | Designs photography capture under conflicting light before retouch, with a specific neutral-reference frame; add a repeatable setup comparison that distinguishes subject and background readings. |
| `module-boundary-carve` | CUT | Three generic refactoring heuristics do not establish an independently verifiable workflow; scoped design changes already have minimum-diff proof. No redirect. |
| `motif-variation-planner` | DEEPEN | Music cue adaptation is a distinct creative task with recognizable rhythm/contour; add a minimal notation fixture, variation boundary, and audible comparison against scene timings. |
| `motion-alternative-design` | DEEPEN | Interactive timing and focus equivalence under reduced motion is separate from timeline-based video design; add a concrete transition and interruption test. |
| `motion-graphics-cue-sheet` | KEEP | Time-based visual attention, text holds, fallback frame and caption-safe composition produce an animation cue sheet, not an interactive reduced-motion patch. |
| `notebook-run-audit` | KEEP | Cold-kernel order, hidden state and reconstructed outputs are a concrete execution workflow. |
| `offline-course-path` | DEEPEN | Sequences prerequisites and mastery in learner-owned materials; add session bounds and rescue routes rather than blending with publishing cadence or single drills. |
| `offline-pdf-text-triage` | KEEP | Extraction strategy and OCR/page fidelity are distinct from general text retrieval and export proof. |
| `onboarding-role-checklist` | DEEPEN | Role ramp, access approvals and delayed-access fallback are not generic task intake; add first-safe-task proof and owner boundaries. |
| `optimistic-edit-reconciliation` | DEEPEN | Three-way write conflict handling and draft preservation differ from superseded reads; add overlapping/disjoint revision cases and safely retrying a failed save. |
| `output-contract-check` | DEEPEN | Recipient-side destination/access plus actual parsing or running are broadly valuable; integrate format profiles without widening access. |
| `parametric-concept-model` | KEEP | Editable conceptual model, parameter relations and source assumptions are distinct from layout/cartographic QA. |
| `patch-review-triage` | DEEPEN | Make severity depend on observable behavior and source anchors, and distinguish verified findings from questions. |
| `permission-state-ui-contract` | MERGE | Consent, denial, revoke, retention and fallback are defensive default states; preserve capability/consent/action separation in a product profile. Redirect: `secure-defaults-review`. |
| `photo-retouch-proof` | KEEP | Protects source and documentary/product fidelity and checks matched-crop edit and actual output; not generic format routing. |
| `plugin-bundle-preflight` | KEEP | Bundle layout, scoping, portability and actual runtime discovery are specific to the deliverable. |
| `presentation-storyboard` | DEEPEN | Slide/decision-order planning differs from narrative chronology; add timing and evidence-to-slide checkpoints and distinguish storyboard from rendered deck. |
| `print-handoff-preflight` | KEEP | Vendor-specific physical trim, bleed, page box, effective resolution, font and ink checks are not generic media spec comparison or SVG compatibility. |
| `procedural-visual-study` | KEEP | Has executable seeded layout generation with reserved geometry and underfill behavior; differentiated from generic aesthetic briefing. |
| `process-runbook-capture` | DEEPEN | Operational procedure with observable checks and interrupted recovery is canonical; preserve a source-walkthrough conversion variant. |
| `product-spec-brief` | DEEPEN | Own testable writing after decisions; add spec-ready gate, out-of-scope choices, acceptance trace and examples, not a discovery interview. |
| `prompt-route-evaluator` | DEEPEN | Evaluates trigger precision/recall, not output quality; add neighbors, holdouts and false-positive costs. |
| `property-invariant-design` | DEEPEN | Oracle and counterexample approach is useful; add validity domains, reproducible seed notes and aggregate oracle. |
| `protected-crop-planner` | KEEP | Executable exact-ratio geometry decision with protected rectangles and explicit no-feasible-crop output; not a final visual or renderer proof. |
| `queue-replay-planner` | KEEP | Observed external effect and deduplication state drive a distinct operator dry-run plan, not producer architecture. |
| `reconciliation-exception-list` | KEEP | Matching ledger records and surfacing unresolved exceptions without forced posting is distinct from generic row joins. |
| `redaction-export-proof` | KEEP | Authorized final-file hidden-channel redaction proof is distinct from configuring application logs. |
| `reference-to-recipe` | MERGE | Same demonstration-to-procedure transformation; carry over source adaptation, local fallback, synthetic replay and source/authoring-proof distinction. Redirect: `process-runbook-capture`. |
| `release-impact-map` | DEEPEN | Traces behavior to consumers and rollback evidence; add cohort gating, compatibility sources and explicit stop thresholds. |
| `reproducible-demo-brief` | MERGE | The version-pinned replay is an artifact verification profile; keep setup, expected observations, and disclosure of simulated or unavailable environments. Redirect: `output-contract-check`. |
| `request-deadline-budget` | DEEPEN | Critical-path and cancellation math merit worked sequential and concurrent examples plus the retry budget branch. |
| `research-theme-synthesis` | DEEPEN | Cross-source induction with counterexamples and distinct respondent counts is not verification of a prewritten factual claim. |
| `responsive-image-source-selection` | DEEPEN | Extend responsive-media workflow to slot geometry, art-direction and density decisions, actual selected asset inspection, and stable image/embed placeholders during slow and failed loads. |
| `responsive-layout-audit` | DEEPEN | Distinct viewport/container task proof; add a fixture-by-width grid including boundary pairs, text enlargement, mobile zoom, RTL or long content and native-versus-emulation labels. |
| `retrieval-practice-kit` | DEEPEN | Drill generation has concrete recall-before-hints and transfer behavior; add misconception-disambiguating pairs plus learner error branch. |
| `reversible-file-plan` | DEEPEN | Keep narrow rename planner with destinations, case-folding, cycles and undo; prove dry-run and rollback without expanding into arbitrary modifications. |
| `roadmap-dependency-map` | DEEPEN | Priority and maturity graph for flexible horizons differs from deadline arithmetic; add design-input blocker, maturity and recheck card. |
| `rollback-compatibility-gate` | DEEPEN | Post-release writes can make code rollback unsafe even after local tests; add compatibility grid, hold/restore/forward criteria. |
| `rough-cut-diagnostic` | KEEP | Reviews existing video against actual timestamps and diagnoses comprehension and smallest edits; distinct from planning coverage before shooting. |
| `rubric-calibrator` | KEEP | Own gates, anchor levels and comparer consistency for any scoring workflow; distinct from running a review council. |
| `runtime-capability-negotiation` | MERGE | Both follow detect/classify failure → choose degradation → verify; retain denied vs unavailable vs failed as a platform branch. Redirect: `service-dependency-degradation`. |
| `sales-call-prep` | MERGE | The separate discovery agenda is a small downstream mode using CRM history/capability/unknown split; preserve supplied non-export notes as valid inputs. Redirect: `local-crm-opportunity-brief`. |
| `sampling-sanity` | KEEP | Selection frame and coverage evidence diagnose generalizability, not pooled-vs-stratum reversal. |
| `schema-drift-translator` | KEEP | Reversible schema conversion and ambiguous-row quarantine are an explicit migration mapping deliverable. |
| `scroll-position-continuity` | DEEPEN | Stable item-offset behavior during prepend or virtualization is its own geometry contract; add before/after replay for deleted anchors, late heights, and readers at the bottom. |
| `secure-defaults-review` | DEEPEN | Strengthen read-only source review with policy invariants and harmless tests for permissions and log exposure. |
| `serialization-compatibility-probe` | MERGE | Mixed-version serialization, defaults, unknown fields, and round trips supply targeted consumer fixtures to the compatibility matrix. Redirect: `api-contract-diff`. |
| `service-dependency-degradation` | DEEPEN | Add concrete required/optional dependency matrix and denied or malformed states, with truthful staleness labeling. |
| `shot-list-from-script` | DEEPEN | Preserve script-to-inventory evidence and grouped pickups; add an optional matched-action/framing transition card and fallback, keeping unlocated clips separate. |
| `silent-coverage-map` | KEEP | Mute-first causal proof for visible setup/intervention/outcome, using comparable framing and unknown-mechanism placeholders; broader shot lists do not guarantee that. |
| `skill-catalog-query` | KEEP | Bounded metadata lookup before loading candidate bodies; distinct from empirical trigger testing or selecting workflow stages. |
| `skill-chain-dispatch` | CUT | Generic stage/accept/stop advice is already ordinary task planning, and the file has no executable dispatcher or unique contract to preserve. No redirect. |
| `skill-improvement-loop` | DEEPEN | Canonical targeted paired evaluation with holdouts and optional aggregator; add near-miss-to-check case and distinguish manual grading from model execution. |
| `small-business-job-intake` | KEEP | Customer job, quote basis and change control distinguish from internal product spec; keeps acceptance and availability untouched. |
| `snapshot-delta-brief` | MERGE | Order-aware snapshot diff is a two-source timeline profile; preserve carry-forward baselines and no assumption that missing means deleted. Redirect: `timeline-reconciler`. |
| `spatial-layer-passport` | MERGE | Same coordinate/coverage/geometry inputs as overlay triage; preserve explicit measured/derived/illustrative passport and unsuitable-use tags even when no overlay is broken. Redirect: `coordinate-metadata-triage`. |
| `spec-decision-interview` | DEEPEN | Resolve scope-changing product forks before writing; add evidence ranking, suggested answer options, stop rule and handoff to spec brief. |
| `spreadsheet-formula-audit` | DEEPEN | Build an independent recalc plus edge-case fixtures and workbook-scope trace rather than trusting cached values. |
| `stable-cursor-pagination` | DEEPEN | Stable ordering, ties, and mutation semantics need a worked insert/delete and duplicate-key fixture. |
| `stakeholder-comment-disposition` | KEEP | Closure state, decision ownership and affected revision locations across review comments require traceability, not reference matching. |
| `stale-response-reconciliation` | DEEPEN | Last-intent commit rules for superseding queries differ from optimistic write conflict resolution; add scoped identities and out-of-order success/error tests. |
| `state-transition-table` | DEEPEN | An explicit guard/effects/invalid-state matrix is reusable; add archival and interruption cases with executable-style assertions. |
| `structured-export-contract` | MERGE | Make grain/nulls/versioning and Unicode/escaping round-trip a profile for the delivered structured export. Redirect: `output-contract-check`. |
| `subtitle-localization-brief` | KEEP | Locale, meaning and cue-ID-preserving rewrite distinct from technical SRT timings; explicitly limits retiming and rendered proof claims. |
| `support-reply-factcheck` | MERGE | Ticket/policy claim adjudication duplicates core matrix; retain promise-versus-estimate and expiry checks plus do-not-send and customer-facing disclosure filters. Redirect: `claim-source-matrix`. |
| `support-ticket-triage` | KEEP | Queues and deduplicates tickets with severity, scope and next diagnostic evidence; unrelated to wording a reply. |
| `symbol-family-grammar` | DEEPEN | System-level small-icon recognition is distinct from general typography or vector export; expand with an actual-size mono comparison, optical exceptions and confusable-pair rejection. |
| `synthetic-fixture-forge` | KEEP | Fixture design remains an input-building workflow across data and code, not a claim that a test ran. |
| `system-flow-explainer` | DEEPEN | Interactive single-file multimodal walkthrough with an existing example; strengthen state-transition template, route coverage and evidence boundaries. |
| `task-commitment-triage` | KEEP | Separates real obligations from proposals, waiting or contextual dates; no unauthorized reminders. |
| `telemetry-label-budget` | KEEP | Bounding cardinality while preserving operational slices has an independent calculation and tradeoff. |
| `terrain-section-first` | DEEPEN | Canonical early site comparison: sections and arrive/route checks, evidence gaps and observed-versus-assumed conditions; never sign off. |
| `test-matrix-pruner` | MERGE | Boundary and interaction coverage are choices in designing useful invariants; preserve the evidence for pruning and a coverage gap ledger. Redirect: `property-invariant-design`. |
| `theme-proof-sheet` | DEEPEN | Controlled visual comparisons using a fixed content slice; add isolated grayscale hierarchy proof and a stress fixture for text-heavy and state variation. |
| `timeline-reconciler` | DEEPEN | Canonical feasible-interval ordering without invented precision; add dependency contradictions, source conflict and publishable narrative variant. |
| `timezone-boundary-tracer` | DEEPEN | Local calendar intent and storage/display tracing warrants concrete DST, exact boundary and injected-clock fixtures. |
| `tiny-experiment-designer` | DEEPEN | Canonical bounded safe tests, outcome guardrails and attribution limits; add marketing/offer branch without account actions. |
| `trace-gap-locator` | KEEP | Parent-link/sampling forensics distinguish missing instrumentation from inaccessible spans rather than redesigning alert rules. |
| `transaction-retry-contract` | MERGE | Whole transaction retry is a layer of safe repeated-write design; preserve aborted-attempt and external-side-effect assertions. Redirect: `idempotent-write-contract`. |
| `transactional-event-handoff` | DEEPEN | Producer commit/outbox crash timeline is a distinct workflow; relate consumer retention and replay without assuming exactly-once. |
| `type-only-hierarchy-test` | MERGE | A controlled visual proof on a fixed slice with color removed instead of theme swapped. Preserve a standalone grayscale entry route for text-heavy layouts inside theme proofing. Redirect: `theme-proof-sheet`. |
| `ui-state-matrix` | DEEPEN | Owns observable transitions, recovery, focus and repeated-action behavior; add a worked async flow and test fixtures for pending, retry, stale versus current evidence and keyboard/touch paths. |
| `units-and-bases-check` | DEEPEN | Worked comparability, zero baseline, percent points, and resolution cases prevent common reporting errors. |
| `vector-export-audit` | KEEP | Examines real vector/file semantics and renderer behavior at multiple sizes without losing an editable master; vendor print and generic media delivery do not replace it. |
| `vendor-requirement-scorecard` | DEEPEN | Retain distinct quote normalization, tradeoffs and eligibility (price basis, term, scope, delivery); link scoring judgments to rubric rather than duplicating general calibration. |
| `visual-direction-brief` | DEEPEN | Strong distinct reference-to-build workflow; add editable master/role-token/variant reflow examples for local campaign output without requiring a design service. |
| `webhook-consumer-contract` | KEEP | Incoming acknowledgment, trusted integration boundary and out-of-order handling are not the producer transaction workflow. |
