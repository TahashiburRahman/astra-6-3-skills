---
name: decision-expiry
description: Use when today's recommendation depends on a volatile assumption and needs a measurable reopen trigger or validity limit.
---

Write a compact decision receipt: **Choose X now | Because Y | Reopen if Z | Cheapest check | Safe fallback**.

A reopen trigger is an observable change that would flip the recommendation, not a concern or a vague date. Where a threshold is derivable, calculate it; where it is not, name the missing input instead of inventing precision. Note the time or version of facts that may expire. If the decision is irreversible, surface the critical trigger before the commitment rather than promising to revisit afterward.

If a date only bounds when the evidence is valid, distinguish an automatic review date from a true expiry. Do not set a monitor or make an external change unless separately authorized.

Show which observed condition would move the decision and the cheapest reliable way to check it. Distinguish the date supporting evidence stops being fresh from a threshold that actually makes another option better. See the [field guide](references/field-guide.md) for branch rules and the [worked examples](examples.md) for checks.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `assumption-auction`.
