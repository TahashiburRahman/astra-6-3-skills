---
name: rollup-measure-receipt
description: Use when reconciling totals, ratio measures, unique counts, and closing balances across report buckets. Not for resampling source timestamps or matching ledger entries.
---

Compare the same report scope first: units, source filter, period convention,
cutoff, and child-to-parent mapping. A child overlapping another time period
cannot be prorated into the parent without event contributions or an explicit
allocation rule. Overlap in *identity* is expected for distinct measures.

Make a table of measure algebra before sampling rows:

| Measure | Sufficient evidence at the child grain | Roll up to parent |
| --- | --- | --- |
| Additive activity | Exact amount or count, disjoint contributions | Sum |
| Ratio | Unrounded numerator and denominator, disjoint contributions | Sum components then divide; retain both |
| Distinct identities | Actual canonical identity sets or an authorized compatible sketch | Union then count; counts alone cannot prove exact value |
| Closing inventory | Timestamped balances by subject within boundary | Latest value per subject, then sum across subjects; never sum time |

Pin the closing evidence rule: an absent day is not zero. Use the latest
observation no later than cutoff only when carry-forward is part of the
contract. Reject contradictory values at the latest timestamp rather than
picking a source by input order. Treat a zero ratio denominator as undefined
unless a different rule is explicit. Round only when formatting presentation.

For bounded synthetic or supplied evidence matching the helper schema, run
`python scripts/receipt.py INPUT.json`. It checks declared disjoint child
membership, expected leaf coverage, denominator and evidence availability,
and integer UTC tick cutoff. It trusts the supplied leaf mapping and cannot
prove original record disjointness or calendar semantics.

Return parent, observed value, recomputed value or unresolved reason, and
evidence: ratio components, distinct set union, closing source per subject.
Keep unexplained discrepancies separate from missing inputs. See
[the field guide](references/field-guide.md).
