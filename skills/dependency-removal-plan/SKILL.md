---
name: dependency-removal-plan
description: Use when retiring an application or build dependency from an authorized codebase.
---

# Dependency Removal Plan

1. Inventory direct imports, generated code, build hooks and optional paths before suggesting a replacement.
2. Group obligations by behavior and scope; find one representative assessment for each high-risk dependency role.
3. Propose a staged transition and rollback criterion; do not claim absence based only on source imports.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `feature-flag-retirement`.
