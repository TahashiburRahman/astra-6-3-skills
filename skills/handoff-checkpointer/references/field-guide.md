# Handoff checkpointer field guide

### Preserve the gap between submission and effect
Record the artifact locator, last observed time and exact observation. Separate none attempted, attempted without verification, and effect verified. For attempted writes give a read-only check on the same destination; if it cannot distinguish pending from absent, do not suggest repeating the write.

### Resume narrowly
Verify the volatile fact most likely to change the next action. If verified complete, stop or advance without repeating it. If verified absent and retry is still authorized, check that any pending first attempt cannot later complete or that the destination guarantees deduplication. Otherwise stop and report unresolved.

### Anti-pattern
Avoid a transcript dump, credentials, or advice like “continue where I left off.” The handoff states the next action and stop condition, not every action previously considered.
