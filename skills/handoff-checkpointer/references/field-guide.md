# Handoff checkpointer field guide

### Preserve the gap between submission and effect
Record the artifact locator, last observed time and exact observation. Separate none attempted, attempted without verification, and effect verified. For attempted writes give a read-only check on the same destination; if it cannot distinguish pending from absent, do not suggest repeating the write.

### Resume narrowly
Verify the volatile fact most likely to change the next action. If verified complete, stop or advance without repeating it. If verified absent and retry is still authorized, check that any pending first attempt cannot later complete or that the destination guarantees deduplication. Otherwise stop and report unresolved.

### Anti-pattern
Avoid a transcript dump, credentials, or advice like “continue where I left off.” The handoff states the next action and stop condition, not every action previously considered.

### Contradictions survive compression
Keep the current checkpoint in a durable location authorized for the task, and reference that location from any short handoff. When evidence conflicts, record each observation with its source revision or timestamp and what it actually proves. Example: 14:02 job receipt says accepted; 14:04 destination read shows no object; 14:06 queue poll says processing. The receipt proves submission, not delivery, and the missing object isn't proof of safe retry. Preserve this conflict under Verified state, put the read-only status check under Next safe action, and wait or mark unresolved according to Stop condition. Once new destination evidence settles it, record the resolution and stop carrying superseded theories forward.
