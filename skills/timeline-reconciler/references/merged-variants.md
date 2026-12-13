# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## chronology-with-unknowns

**Route:** Use when building a narrative timeline from conflicting or vague timestamps.

**Integration:** Exact/range/order-only story chronology duplicates event-versus-report normalization and conflict handling; add narrative output option.

1. Create exact date, range and order-only records with source and applicable time zone.
2. Separate event date from reporting date; show conflicting entries rather than averaging them.
3. Write a clean timeline with known anchors and open questions, using intervals where appropriate.

### Example 1
Prompt: A newsletter announces an earlier opening
Expected: Keep announcement and opening separate.

### Example 2
Prompt: Two logs differ by a day
Expected: Check time zone before treating the dates as contradictory.

## snapshot-delta-brief

**Route:** Use when producing a short status update from two dated snapshots and the reader needs only changes that affect decisions or follow-up.

**Integration:** Order-aware snapshot diff is a two-source timeline profile; preserve carry-forward baselines and no assumption that missing means deleted.

Identify the baseline date and comparable items before calling a difference a change. Match stable identifiers instead of names where possible. Split each material item into **new**, **changed**, **resolved**, or **unverified in the latest snapshot**. Missing is not resolved. A rename is not a new item.

Lead with the change that affects the reader's next step. Give old → new values or a concise consequence; carry forward an unchanged blocker only if it still affects the action. Explicitly identify changes in scope or measurement before comparing numbers.

End with the next owner/action or say no decision is needed. If there is no reliable baseline, call it a current-state brief and avoid "since last time."

### Old name, same record
Prompt: "Brief me on changes since Monday." Record T-15 changed name and moved from testing to verified. T-17 is absent from the new snapshot.
Expected: T-15 status changed, not a new shipment; T-17 status unverified, not closed.

### Baseline disagreement
Prompt: "Summarize the change from 40 to 55 completed cases." Earlier total included all sites; latest only two pilots.
Expected: Say totals are noncomparable until both are scoped to the same sites. No percentage change.
