---
name: data-join-cardinality
description: Use before joining data tables when repeated keys, mixed row grain, or unreviewed matches could multiply records or totals.
---

Define the output row grain and intended one-to-one, many-to-one, or one-to-many relationship. Build left/right key multiplicities, with composite keys and explicit engine rules for nulls, case, and equality. Estimate inner rows as the sum of L(k) × R(k) over matching keys; report duplicate and unmatched keys separately.

If either side has multiple rows at the same intended grain, do not join first and fix totals later. Consider aggregation, stronger keys, or a separate analysis. Check synthetic matched and unmatched cases and confirm sample matches; equal row counts alone do not prove correctness.
