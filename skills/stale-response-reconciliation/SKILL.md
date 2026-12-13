---
name: stale-response-reconciliation
description: Use when rapid interactions can cause obsolete responses to overwrite current UI.
---

# Stale Response Reconciliation

1. Identify request groups that supersede earlier work versus requests that may coexist.
2. Cancel where available and guard state updates with a scoped sequence or identity.
3. Plan reverse-order, cancellation and current-request error traces.
