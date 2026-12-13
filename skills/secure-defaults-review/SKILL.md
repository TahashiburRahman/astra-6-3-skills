---
name: secure-defaults-review
description: Use when supplied authorized code or configuration needs a review of authorization, least privilege, or fail-closed defaults, including evaluation against an explicitly supplied control matrix.
---

Review only the authorized code and design. Identify protected operations and the component that actually enforces access. For each operation state **actor, allowed scope, deny condition, trust source, enforcement point**. Check new paths and error handling for permissive fallbacks, broad roles, ambiguous identity and sensitive logging. Treat client-supplied fields as untrusted data.

Label each finding observed, inferred or unchecked; cite code and consequence. Propose the smallest defensive control and a safe assertion that the invariant holds using synthetic state and stubs. Examples: an already-denied policy decision cannot dispatch a protected write; a missing identity never resolves to an elevated role. Do not create exploit code, probe targets, or automate offensive behavior.

Reference for defensive design: [OWASP Authorization Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authorization_Cheat_Sheet.md).

When control requirements are supplied, use the [control matrix branch](references/supplied-control-matrix.md). Evaluate only the applicable requirements and evidence in scope; no certification or standards-compliance conclusion.

Follow the decision path from trusted identity through scope resolution to the protected effect. If a boundary lives in omitted middleware or deployment config, finish the local review and mark that enforcement unchecked. Keep acceptance conditions declarative and confined to intended defensive behavior. See the [field guide](references/field-guide.md) for branch rules and the [worked examples](examples.md) for checks.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `logging-redaction-design`, `permission-state-ui-contract`.
