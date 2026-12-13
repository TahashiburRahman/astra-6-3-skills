# Field guide: patch-review-triage

Prioritize reachable breaches of established contracts. Before: omitted nickname skips assignment. Proposed: missing nickname defaults to empty, so existing nickname Bee disappears on a routine display-name edit. Preserve omission versus explicit clear and check both. If reachability needs a rollout flag you cannot observe, mark the finding conditional. Avoid duplicating one root cause at all callers or mistaking a runner setup failure for a defect.

### Assign severity by consequence and reachability
- **Blocker:** a normal supported path can cause durable data loss, broadly disable a required flow, or break a required compatibility boundary. Name that path and the evidence; don't call a large hypothetical blast radius confirmed.
- **Fix before merge:** a supported but narrower path violates a contract and leaves users with wrong output or failed work, even if they can recover. The routine nickname example belongs here if ordinary editing is enough.
- **Advisory:** demonstrated behavior is unchanged; the recommendation only reduces maintenance cost. Keep it out of required changes.

Give confidence independently from severity. If the failure requires an unverified condition (such as a rollout flag or an unproven default), say “conditional if …” and identify the smallest read or defensive contract check that resolves it. A blocked check is not a defect. Deduplicate by root cause and give the shortest actionable citation.
