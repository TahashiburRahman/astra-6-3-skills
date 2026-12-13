---
name: ui-state-matrix
description: Use when covering interactive behavior a happy-path mockup omits.
---

# UI State Matrix

1. Pick one outcome and write the relevant transitions as start | input | visible response and focus | recovery | evidence. Include applicable pending, failure, retry, cancellation, empty and confirmed states.
2. Walk keyboard, touch without hover, meaningful reduced-motion behavior, and status announcements where supported. Check return focus and obscured controls when an overlay or keyboard opens.
3. Audit the current UI read-only. Verify duplicate activation, failure and stale responses only in a supplied safe fixture where they can be exercised without real side effects. Lead with the earliest blocking transition and its reproduction. Distinguish observed, prototype-only and untested; a visible confirmation cannot prove backend deduplication. Use the [audit protocol](references/audit-protocol.md) for a consistent rubric and matched before/after captures only if an actual change is requested.

See [field guide](references/field-guide.md) for decision rules and a worked example.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `live-announcement-design`.
