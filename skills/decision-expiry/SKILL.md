---
name: decision-expiry
description: Use when recommending an option that is good now but depends on a changing price, capacity, rule, or assumption that could invalidate it.
---

Write a compact decision receipt: **Choose X now | Because Y | Reopen if Z | Cheapest check | Safe fallback**.

A reopen trigger is an observable change that would flip the recommendation, not a concern or a vague date. Where a threshold is derivable, calculate it; where it is not, name the missing input instead of inventing precision. Note the time or version of facts that may expire. If the decision is irreversible, surface the critical trigger before the commitment rather than promising to revisit afterward.

If a date only bounds when the evidence is valid, distinguish an automatic review date from a true expiry. Do not set a monitor or make an external change unless separately authorized.
