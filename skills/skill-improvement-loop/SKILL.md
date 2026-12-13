---
name: skill-improvement-loop
description: Use when a measured skill defect justifies comparing a targeted candidate with a pinned baseline before adoption.
---

1. Pin the current version. Write one observed defect, an observable pass condition, and protected behavior that cannot regress. Set aside unseen prompts that weren't used to write the candidate; include no-action and failure cases.
2. Make one targeted change on a copy. Compare baseline and candidate on paired prompts with matching model, tool permissions, and context. Record the exact model only when verified. A council can judge independently if available; blind reviewers to version labels and resolve material disagreements against the rubric.
3. Use pass/fail/unknown for each predeclared criterion. Treat timeout or missing output as unknown. Block any regression or critical failure. If holdouts informed edits, retire them and use new unseen cases. Averages cannot compensate for a failed constraint.
4. Optionally run `python scripts/compare.py GRADED_PAIRS.json` to summarize externally graded cases; it does not call a model or grade responses. See [examples](examples.md). Present the patch, paired results, evidence limits, and rollback target. Never modify or install a live skill without separate authorization.

Before scoring, agree on the primary defect, hard guardrails, and who decides. Save prompt and output pairs without hidden labels for graders. If the target defect does not improve or a critical item is unknown, keep the baseline; do not confuse successful summary-script execution with evidence of a better skill. See the [field guide](references/field-guide.md) for branch rules and the [worked examples](examples.md) for checks.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `benchmark-truth-label`, `error-to-workflow-check`.
