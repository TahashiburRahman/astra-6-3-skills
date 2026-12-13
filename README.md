# Astra Skills Lab

A private, skills-only Codex plugin for everyday tasks where the default answer is easy to get subtly wrong. No connectors, no hooks, no telemetry. Example data is fictional.

## Use the skills

Each folder in [skills/](skills/) is a standard Codex skill. To try one in a trusted local project, copy that folder into the project's `.agents/skills/` and invoke it by name (for example, `$claim-source-matrix`). To distribute them together, use the root `plugin.json` as the plugin package. See [OpenAI's plugin packaging guide](https://developers.openai.com/plugins/build/plugins) for local marketplace setup. This repository is not published to the public Plugins Directory.

Run the scoped checks with `python tools/check_cycle.py skills/<skill-name>` (PyYAML required for the validator only). Scripted skills use the Python standard library. Structural checks and deterministic fixtures do not measure model answer quality.

## Release index

### v0.1
- [claim-source-matrix](skills/claim-source-matrix/SKILL.md) — Audit decision-relevant claims without overstating what sources prove
- [ambiguity-cartographer](skills/ambiguity-cartographer/SKILL.md) — Resolve an unclear request with a check that changes the next action
- [handoff-checkpointer](skills/handoff-checkpointer/SKILL.md) — Resume long work without repeating uncertain external actions

### v0.2
- [crosstab-audit](skills/crosstab-audit/SKILL.md) — Catch strict pooled-rate reversals on comparable strata
- [decision-expiry](skills/decision-expiry/SKILL.md) — State what would invalidate a recommendation and when to check
