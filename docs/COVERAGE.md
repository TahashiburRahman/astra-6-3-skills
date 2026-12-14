# Historical coverage map: Astra 6.3 Skills v3.0.0

This page records the development and v3 coverage history. For current V4 availability and recommendations, use the [live catalog](../CATALOG.md) and [start guide](START-HERE.md).

v3.0.0 inventory: 150 distinct skills and 13 themed packs, plus the all-in-one bundle. Remastered consolidates related workflows and deepens retained skills. See [retired names](SKILL-REDIRECTS.md) and the [audit](AUDIT.md). The development sections below record earlier coverage snapshots.

This compares workflow families, not every third-party skill. It is not a claim of being the largest catalog or having complete coverage. The historical v3.0.0 coverage notes concern independently written workflows. The later QR helper bundles an MIT-licensed encoder with [upstream attribution](../skills/offline-qr-asset-forge/references/manifest.md). See the [current catalog](../CATALOG.md) for Version 4 inventory.

## Public references for coverage research

- [OpenAI Codex Skills Catalog](https://github.com/openai/skills): examples of native skill packaging and practical workflows.
- [Anthropic public skills catalog](https://github.com/anthropics/skills): comparable high-level examples across office, creative, and development work.
- [Agent Council](https://github.com/team-attention/agent-council): one parallel-review pattern, implemented here without external agent CLIs.

## Coverage at development v0.20

| Family | Original workflows present | Good gaps to fill |
|---|---|---|
| Programming and tests | Functional regression, patch triage, migration rehearsal | API contracts, release impact, test matrix |
| Defensive engineering | Secure default review, redacted config drift, dependency trust | Secure logging practices, defensive records, backup proof |
| Front-end and accessibility | UI transition matrix, responsive layout audit | Keyboard navigation audit, contrast calculator |
| Graphic and print | Responsive crop geometry, design brief, print proof, illustration continuity | Vector handoff, design tokens |
| Video, photo and audio | Rough-cut review, caption timing, retouch, dialogue and motion | Color handoff, asset export delivery |
| Creator and writing | Angles, repurposing, fact preservation, asset provenance | Content series, interview-to-draft |
| Data and office | Crosstab, data shape, formula review, document proof and presentation storyboard | PDF redaction verification, chart choice, joins |
| Research and decisions | Claim evidence, timelines, ambiguity, expiring decisions | Search plan, decision constraints, source conflict |
| Learning | Contrastive tutoring | Retrieval practice, code reading |
| Agent workflows | Council, agent briefs, handoff, error checks, candidate skill testing | Independence audits, routing conflict triage |
| Delivery and packaging | Output contract, benchmark labels, reproducible demo, plugin preflight | Platform test matrix, evidence archive |

**Cost boundary:** Every package is skills-only and needs no separate API key or paid add-on. Some optional steps use local software and an AI host's normal access or usage limits. No requirement to install or use third-party agents.

- **Development v0.21:** Added color contrast math, keyboard-only audit, and design-token mapping. Full accessibility conformance and assistive-technology behavior require separate validation.

- **Development v0.22:** Added context-specific text alternatives, offline API compatibility checks and creator learning sequences.

- **Development v0.23:** Added offline corpus search, PDF text triage and local media probing. Public source references identify optional engines; no third-party code was copied.

- **Development v0.24:** Added vector export checks, defensive redaction proof, and offline Markdown local-link preflight.

- **Development v0.25–v0.26:** Added release risk mapping, test coverage reduction, artifact receipts, interview and production planning, and a sixth editorial/research plugin pack.

## Open-catalog gap pass

[Anthropic's marketplace manifest](https://github.com/anthropics/skills/blob/main/.claude-plugin/marketplace.json) calls out browser testing, procedural art, theme styling and office/media workflows. Use these as family-level prompts only. Development v0.27 adds an original local browser-flow counterpart and separate CI log and container-build checks. No hosted connector needed for these workflows.

Development v0.28 adds original counterparts for procedural art, notebook replay and theme proofing. Concrete offline benefits: seeded artwork with tested geometry and honest underfill; clean-kernel and dependency boundaries; constant-content theme comparisons. These are scoped design advantages, not benchmarks against upstream skills.

## Game development

Development v0.29 adds a Godot 4 skills-only plugin definition for 3D models, map layout, and scene structure. It separates asset proof, traversal proof, and scene-lifetime proof. Official Godot import and navigation docs inform the reference sheets. Owner requested skill and plugin development first; no Godot project, playable scene, engine test, or gameplay benchmark was run for this batch.

Development v0.30 extends the Godot pack with level lighting language and a frame-time measurement protocol. No engine/device tests were requested for this phase.

## Business-workspace gap pass

Development v0.31–v0.32 adds original local-first counterparts for product specs, interview evidence synthesis, operations runbooks, sales discovery, ticket triage, and support reply verification. Two themed packs are defined. Integrations with a CRM, ticketing app, or email are out of scope; working from supplied files is the benefit and the limitation.

Development v0.33 adds campaign evidence planning, bookkeeping exception lists, and contract clause matrices. The latter two support human review, not legal/accounting decisions or posting. No external accounts or paid APIs.

Development v0.34 adds role onboarding, capacity planning, and small-business job intake. No employee ranking, access changes, staffing actions, or customer commitments are automated.

### Owner-supplied business categories: development v0.35

| Family | Local-first work now represented | Deliberate boundary / remaining gap |
|---|---|---|
| Sales | Discovery and call prep | No CRM, automatic outreach or full forecasting |
| Marketing | Campaign framing, measurable evidence, creator repurposing | No ad account, SEO crawl or campaign scheduling |
| Product | Feature specs and research themes | No external backlog or customer study |
| Legal | Clause extraction and qualified review questions | No legal opinion, negotiation or signing |
| Finance | Reconciliation exceptions, spreadsheet formula audit | No accounting decisions, postings, tax or advising |
| Support | Ticket priority and reply fact-check | No ticket actions or sends |
| People | Role onboarding | No employment decisions or ranking |
| Operations | Runbooks and capacity scenarios | No vendor contact or deployment |
| Productivity | Commitment triage, deadlines and handoffs | No unrequested automation or memory changes |
| Enterprise search | Cross-export and local text search | No live connector access |
| Small business | Job intake and local business bundle | No commitments, pricing authorization or payments |
| Research | Evidence extraction for safe observational studies | No genomics engineering, target selection or clinical advice |

This is first-pass workflow coverage, not parity with proprietary products. These authoring milestones were not exercised on real business data or external services.

## Astra 6.3-only target

[affaan-m/ECC](https://github.com/affaan-m/ecc) documents research-first development, strategic context compaction, and iterative retrieval among its workflow families. Development v0.36 adds independently written, prompt-driven counterparts for local option scouting, context budgeting, and delegating evidence slices. No ECC hooks, installation, model switching, copied implementation, or compatibility promise for other platforms.

### GitHub topic scan

- [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) highlights local catalog discovery. Our authored counterpart searches the local ledger plus skill-path metadata, shows bounded results, and makes no automatic invocation or installation.
- [DeadInternetStudios/100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill) highlights property-based verification. Our counterpart is a scoped functional invariant workflow, not a formal verification suite.
- [Microsoft Resource2Skill](https://github.com/microsoft/Resource2Skill) highlights reuse of walkthroughs. Our counterpart is a simple, original authoring recipe, not a trained framework or replay engine.

These were found through [GitHub's skill-library topic](https://github.com/topics/skill-library). Discovery did not filter on a model name; output targets Astra 6.3 only.

Development v0.38 adds focused data-join, synthetic fixture, and chart selection workflows. The milestone reached 100 distinct on-disk skill entrypoints; packaging and runtime validation are separate.

Development v0.39 adds product sequencing, vendor evidence comparison, and active retrieval practice. All three are preparation workflows with no remote account actions.

### Built environment
`astra-built-environment`: editable concept CAD, site massing from terrain sections, and drawing callout/revision coordination. No permit, compliance, construction, or engineering signoff claims. Pack definition authored; installation and runtime tests deferred.

### Pack membership
All 150 skill folders are included in at least one of the 13 themed packs. The pack suite checks the whole inventory for orphaned skills and dangling references.
