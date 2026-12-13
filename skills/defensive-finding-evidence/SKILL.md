---
name: defensive-finding-evidence
description: Use when confirming, narrowing, or rejecting a defensive control claim against supplied authorized evidence.
---

# Defensive Finding Evidence

1. State the expected control and named scope. Work read-only from supplied authorized source, configuration excerpts, documentation or an offline scanner export. Do not probe live systems, create exploit material, or reproduce a vulnerability.
2. Cite precise source locations and check counterevidence such as a documented shared control. Label the claim confirmed in supplied scope, conditional, contradicted, or insufficient evidence. Keep confidence distinct from potential impact.
3. Give a defensive remediation and an acceptance condition for the intended safe behavior. Name the smallest missing redacted artifact if evidence is incomplete. Do not state that a whole application is secure.

Use the [offline scanner triage branch](references/offline-scanner-triage.md) to distinguish tool claims from corroborating evidence. Never execute scanner output, replay embedded requests or initiate new scans.

Keep a claim narrow enough to falsify. Separate what the supplied artifact says from what the deployment is known to enforce. When textual sources conflict, show both and identify which source of precedence or deployment scope is missing. See the [field guide](references/field-guide.md) for branch rules and the [worked examples](examples.md) for checks.
