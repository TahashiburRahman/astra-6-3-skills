---
name: domain-identity-boundaries
description: Use when persistent records use the same label or ID for unrelated concepts.
---

# Domain Identity Boundaries

1. Trace creation and ownership for each identifier and determine where equality is meaningful.
2. Separate mutable labels, internal IDs and external aliases; represent new mappings explicitly.
3. Plan collision handling, rename behavior and historical compatibility.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `immutable-value-normalizer`.
