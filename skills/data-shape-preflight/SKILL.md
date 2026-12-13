---
name: data-shape-preflight
description: Use when checking a CSV or TSV shape before import, join, or analysis.
---

From this folder run `python scripts/preflight.py INPUT.csv`; pass `--delimiter tab` or `--delimiter semicolon` when intended. Tool reads UTF-8 with optional BOM and reports counts and up to 10 affected logical record numbers without printing cells or headings. Treat parse errors, width mismatches, and header collisions as blockers. Preserve leading zeros and empties pending schema agreement. No auto-repair or onward transfer.

See [field guide](references/field-guide.md) for decision rules and failure modes.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `encoding-loss-diagnosis`, `file-format-signature-routing`.

For an authorized quick descriptive scan after shape checks, use the bounded profiling branch in the [field guide](references/field-guide.md#bounded-descriptive-branch).
