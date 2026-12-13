---
name: migration-lock-budget
description: Use when reviewing a proposed database schema change with limited downtime.
---

# Migration Lock Budget

1. Identify engine and version, operation type, and documented or measured lock assumptions; label missing evidence.
2. Separate metadata changes, index work and backfill phases; define traffic impact and a stop threshold for each.
3. Return a staging and rollback plan, not an execution command or a zero-downtime guarantee.
