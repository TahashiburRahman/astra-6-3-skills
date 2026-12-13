---
name: timeline-reconciler
description: Use when reconstructing the order of events from reports that mix event times, observation times, publication times, or time zones.
---

Make a table: **Event | Event time/range | Observed or reported at | Source locator | Precision**. Normalize only timestamps with enough information. Retain the original value and offset when conversion could affect ordering. Treat a date without a time as a whole local-day interval; don't silently assume an unknown zone or attach a publication timestamp to the event itself.

Order events only when their feasible windows do not overlap, or a reliable dependency independently proves precedence. List overlapping alternatives as unresolved. Report source disagreement rather than averaging times. Use the smallest time precision the sources jointly support.

Lead with the order the evidence supports and the ambiguity that changes the outcome. If one missing offset or primary record could resolve it, name it.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `chronology-with-unknowns`, `snapshot-delta-brief`.
