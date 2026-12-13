---
name: rollback-compatibility-gate
description: Use when a previous software build may not understand current persistent state.
---

# Rollback Compatibility Gate

1. Inventory fields, events and flags introduced since the rollback target.
2. Compare previous readers and writers against representative new records and document destructive normalization risks.
3. Define rollback blockers and when forward recovery is safer.
