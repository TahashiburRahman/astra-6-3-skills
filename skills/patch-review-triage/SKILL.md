---
name: patch-review-triage
description: Use when reviewing a proposed patch for merge-relevant correctness, compatibility, or data risks.
---

Read the changed source and the minimum caller/contract context. Trace reachable normal, fallback and mixed-version paths. Report severity, file:line, trigger, impact, and smallest check or fix. Distinguish confirmed findings, hypotheses, and optional cleanup. For security work stay at defensive review and safe invariants.

See [field guide](references/field-guide.md) for decision rules and failure modes.
