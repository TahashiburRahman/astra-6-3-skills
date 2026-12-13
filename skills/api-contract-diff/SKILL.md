---
name: api-contract-diff
description: Use when comparing two API schemas or response contracts locally to identify consumer-facing compatibility changes without calling a server.
---

Identify the contract versions, consumer direction, and allowed compatibility policy. Compare the behavior at the boundary, not formatting: required/optional fields, defaults, accepted inputs, output types, error shape, pagination, and ordering where promised. Separate runtime behavior from schema descriptions.

Classify changes as **compatible under stated assumptions**, **breaking**, or **uncertain**. Adding a response field may break strict consumers; loosening accepted input doesn't prove old consumers still work. For each significant change cite a pointer and one synthetic consumer fixture that checks it.

Don't call a service, mutate state, or reproduce vulnerabilities. Mark any server or live consumer behavior unverified until an authorized test exercises it.
