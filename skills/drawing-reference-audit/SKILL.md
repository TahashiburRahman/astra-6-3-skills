---
name: drawing-reference-audit
description: Use when checking callouts, revisions or map legend consistency across supplied drawings.
---

# Drawing Reference Audit

1. Inventory issued sheets by title block identifier, revision, sheet date, and package date. Treat filenames as hints, not authority. Note illegible fields and contradictory revisions.
2. For each material callout, record originating sheet and grid or page location, referenced sheet, and detail ID. Resolve against the supplied package. Use matched, missing from package, ambiguous, or revision conflict.
3. Prioritize conflicts that leave a referenced detail indeterminate, then group repeat callouts by the same unresolved target. Quote only the minimum evidence needed and propose a clarification, never an inferred replacement detail.
4. Return the issue list and coverage limits. Leave drawings unchanged; this is document coordination, not engineering design review or signoff.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `map-legend-reconciliation`.
