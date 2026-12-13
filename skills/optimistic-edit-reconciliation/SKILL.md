---
name: optimistic-edit-reconciliation
description: Use when building edit forms where concurrent changes may overwrite user work.
---

# Optimistic Edit Reconciliation

1. Keep original state, draft and latest server state distinct using a revision marker.
2. Detect overlapping field edits; auto-merge disjoint changes only if rules permit it.
3. Show conflicts and preserve draft when saving fails; document reset and retry behaviors.
