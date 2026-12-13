---
name: timezone-boundary-tracer
description: Use when debugging scheduled events or dates that shift across time zones.
---

# Timezone Boundary Tracer

1. List raw input, zone, stored representation and displayed date; distinguish missing zone from UTC.
2. Decide whether the intended recurrence follows wall clock or elapsed time; include ambiguous and nonexistent local hours.
3. Return a timeline and a minimal expected-case matrix spanning midnight and applicable offset changes.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `clock-seam-tests`.
