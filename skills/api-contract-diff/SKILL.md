---
name: api-contract-diff
description: Use when reviewing an API boundary change for compatibility across consumers, error formats, adapters, stored payloads or mixed-version deployments.
---

Identify the contract versions, consumer direction, and allowed compatibility policy. Compare the behavior at the boundary, not formatting: required/optional fields, defaults, accepted inputs, output types, error shape, pagination, and ordering where promised. Separate runtime behavior from schema descriptions.

Classify changes as **compatible under stated assumptions**, **breaking**, or **uncertain**. Adding a response field may break strict consumers; loosening accepted input doesn't prove old consumers still work. For each significant change cite a pointer and one synthetic consumer fixture that checks it.

Don't call a service, mutate state, or reproduce vulnerabilities. Mark any server or live consumer behavior unverified until an authorized test exercises it.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `adapter-contract-fixtures`, `api-error-envelope`, `compatibility-version-ladder`, `serialization-compatibility-probe`.
