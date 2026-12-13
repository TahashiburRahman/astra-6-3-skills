---
name: release-impact-map
description: Use when preparing release verification and you need to connect a change to runtime behavior, downstream effects, and rollback signals.
---

Translate each change into an observable user or system behavior. Trace the direct caller, shared state or format, and downstream consumers. Separate factual dependencies from plausible but unverified ones.

Map **changed contract | affected path | evidence | severity | cheapest confirming check**. Test risky gaps at the user entry point before low-risk formatting. Explicitly mark old and new environment parity when relevant; don't call unknown safe.

State criteria to proceed, one observable rollback trigger, and what the rollback preserves or cannot recover. Do not ship or roll back live systems without separate authorization.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `deploy-population-segmentation`.
