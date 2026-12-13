---
name: migration-rehearsal
description: Use when rehearsing a schema or data change on a disposable copy before a live rollout.
---

Pin source/destination versions, real entry point and synthetic fixture. Declare row, ID, reference, version-compatibility and retention invariants. Test first pass, repeat or guarded refusal, one interrupted path, and verified restoration into a separate target. Report evidence, unresolved production differences, and operational gates without changing or reading production.

See [field guide](references/field-guide.md) for decision rules and failure modes.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `migration-lock-budget`.
