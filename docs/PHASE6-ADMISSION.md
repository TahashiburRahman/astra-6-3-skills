# Candidate admission for Remastered

A new skill must solve a repeatable task, be non-duplicative, and outperform generic verification guidance on a concrete task. Drafting does not count as admission. The 150 retained entries were kept unless an improvement fit an existing skill.

## Office candidates: attempted, not admitted

Two separate agent sessions received the same [four synthetic artifact tasks](../benchmarks/office/PROMPTS.md). Both could use the same installed local Python tools and the same read-only inputs. One received only “be careful, verify, state what you did not test”; one received four original draft guides. Both saved actual Office/PDF files. A separate file-property grader checked the two sets, accounting for equivalent OOXML packaging (such as alternate valid chart part paths).

| Candidate | Generic | Candidate | Scope and decision |
| --- | ---: | ---: | --- |
| Word builder | 100 | 100 | Tested title, heading, table, reviewer metadata and true accept/reject text. Tie; no admission. |
| Spreadsheet builder | 100 | 100 | Tested formulas and values separately, cached results, and editable chart range. Tie; no admission. |
| Slide builder | 100 | 100 | Tested wide layout metadata, editable titles, title placeholders and notes. Visual rendering and text overflow were not scored. Tie; no admission. |
| PDF toolkit | 100 | 100 | Tested reordered pages, editable populated field and stored widget appearance. No OCR or broad PDF interoperability claim. Tie; no admission. |

The archived JSONs contain the [generic results](../benchmarks/office/generic-results.json) and [candidate results](../benchmarks/office/candidate-results.json). This was one local artifact per condition per candidate, not a suite of Office compatibility tests. Recreate synthetic inputs with `python benchmarks/office/score_office.py prepare ./fixtures` (requires python-docx and reportlab) and score a completed arm with `python benchmarks/office/score_office.py score ./output` (requires pypdf). Keep the answer checks separate from runners when reproducing. The format builders are genuinely distinct from the existing audit/planning skills, but no winner was measured.

## Disposition of other suggestions

| Suggestion | Decision |
| --- | --- |
| Plan-first TDD; coding guardrails | Deepen Minimum Diff Proof with assumptions, narrow patch, and stop gates; preserve test boundaries in Minimal Regression Case. |
| Systematic debugging | Deepen Minimal Regression Case for falsifiable hypotheses and consistent failure signatures. |
| MCP server builder | Defer as a distinct local-development candidate. No connector or server is bundled, and no admission benchmark was run. |
| Frontend design direction; brand guidelines | Deepen Visual Direction Brief for applying supplied design choices across real formats instead of installing another theme skill. |
| OWASP/ASVS checklist | Deepen Secure Defaults Review with a supplied, versioned control list and authorized evidence. No compliance or complete-standard coverage claimed. |
| Static-analysis triage | Deepen Defensive Finding Evidence for local, supplied scanner results only. No probes, exploits, or automatic execution. |
| Internal communications | Deepen Draft Fact Lock for audience, action, approved facts, and authority boundaries. |
| Long-document coauthoring; paper search/grounding | Existing Document Structure Proof, Claim Source Matrix, and Literature Evidence Extract cover portions. Defer any distinct collaborative loop or external source retrieval until it has a tested offline scope. |
| Git worktree isolation | Treat as a distinct possible addition, not a synonym for checkpointing. No admission test run. |
| File-output organizer; repo handoff brief | Existing Reversible File Plan, Artifact Digest Ledger and Handoff Checkpointer cover enough of the requested workflows to avoid a duplicate for now. |
| Code-review severity; diff risk | Deepen Patch Review Triage. Severity and uncertainty are kept distinct. |
| Webapp testing | Deepen Browser Flow Proof with stable control references, evidence, bounded reruns and session reset. |
| Skill authoring guide | Deepen Skill Improvement Loop for triggers, neighbor and execution tests, and versioned evidence. |
| Persistent notes; terse output | Deepen Handoff Checkpointer and Context Window Budget with contradiction handling and measured rather than assumed size savings. |
| CSV summary | Deepen Data Shape Preflight with bounded descriptive analysis after validation; no causal claims from correlation. |
| Existing design audit | Deepen First Screen Evidence and UI State Matrix with read-only checks against fixed criteria. |
| Generative art, print posters, short animations | Existing Procedural Visual Study, Print Handoff Preflight and motion/media skills overlap. No separate tool-specific skill admitted. |
| Scientific-method pack | Defer. No expert-reviewed examples or sufficient safety scope for new domain-specific workflows. Existing literature review remains non-operational. |

The v3 hard-comparison suite also saturated. For that reason no speculative new skill was promoted merely to fill a category.
