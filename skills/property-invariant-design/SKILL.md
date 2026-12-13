---
name: property-invariant-design
description: Use when growing a functional test suite beyond hand-picked examples with invariants that should hold across many valid inputs.
---

Write one invariant and the domain where it applies. Generate only valid input families unless testing explicit rejection. Include size boundaries, duplicates, and empty cases as relevant; fix and record seeds and retain a minimal counterexample.

Use an oracle or a metamorphic relation that does not merely reimplement the same logic. Check that a deliberately broken baseline fails if authorized. Avoid making randomized coverage sound exhaustive. For security weaknesses prefer defensive source review and harmless invariants, not exploit reproduction.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `aggregate-invariant-tests`, `test-matrix-pruner`.
