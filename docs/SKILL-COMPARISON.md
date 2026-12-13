# What v2.3 adds after comparing seven public projects

This is a workflow comparison against Astra v2.2, not a model benchmark. Project descriptions and documented features were reviewed on December 13, 2026. The Astra workflows were authored independently; no third-party instructions, scripts, media, or hook runners were bundled.

| Reference | Existing Astra overlap | New Astra workflow and difference |
| --- | --- | --- |
| [Hallmark](https://github.com/Nutlope/hallmark) | Visual direction and theme proofs | `first-screen-evidence`: a small pass/fail matrix for what visitors can see before scrolling, using matched viewports rather than a preferred visual style. |
| [Anatomy](https://github.com/wheresryan22/anatomy) | Procedural SVG studies and tutoring | `system-flow-explainer`: produces a self-contained, keyboard-operable explainer with explicit state changes and readable text. Includes a ready-made offline example. |
| [ECC](https://github.com/affaan-m/ECC) | Skill routing, agent briefs, and handoff checkpoints | `skill-chain-dispatch`: a narrowly scoped sequence with artifact handoffs and stop conditions. No installed hooks or external services. |
| [Impeccable](https://github.com/pbakaus/impeccable) | Design token mapping and UI state matrices | `design-regression-contract`: protects three to five observable outcomes across an intentional redesign using the same fixtures before and after. |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Existing-solution scouting and patch review | `minimum-diff-proof`: requires evidence of both the intended change and one neighboring behavior that must stay intact. |
| [Matt Pocock's skills](https://github.com/mattpocock/skills) | Ambiguity mapping and a product spec brief | `spec-decision-interview`: turns each unresolved implementation-changing decision into an acceptance example and stops when the next action is unblocked. |
| Cloudflare Security Audit Skill | Secure-defaults review and claim/source mapping | `defensive-finding-evidence`: read-only evaluation of a reported control gap against supplied evidence and counterevidence, with a confidence label and defensive remedy. No probing or exploit reproduction. |

## How to compare results fairly

Give both tools the same brief, inputs and constraints. Score the output, not the length of the response or number of skills. Compare whether the demo works offline and with keyboard controls, whether a visual report ties claims to screenshots, and whether a small patch preserves the neighboring behavior. Record differences in tools and environment and keep unsupported claims out of the result.

The included demo is a fictional process, not evidence of how a specific production publishing system works.

## Evidence for v2.3

- The seven new skill directories and versioned root manifest passed `tools/check_cycle.py`.
- Thirteen themed ZIPs were generated and passed archive integrity and manifest version checks; the explainer HTML was present in its themed pack.
- `node tools/check_offline_explainer.mjs` checks all four demo states, Back, reset, focus-handler behavior, and no external resources with a DOM test double. This is not a browser-layout, assistive-technology, or host-installation result.
- No comparative Claude Code performance claim is made. Running the same tasks in both tools remains a separate evaluation.
