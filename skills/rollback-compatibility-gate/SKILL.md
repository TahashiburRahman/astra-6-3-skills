---
name: rollback-compatibility-gate
description: Use when deciding whether a previous build can safely operate on state already written by a newer build.
---

Pin rollback target and inventory new fields, flags, events, and representations that may already be persisted. Exercise older read and write paths on representative disposable state; check preservation after read/write round-trip and newer readers afterward. Declare blockers, gated recovery options and unknowns. Never run live rollback without authority.

See [field guide](references/field-guide.md) for decision rules and failure modes.
