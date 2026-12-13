# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## client-retry-budget

**Route:** Use when implementing retries for a normal application client dependency.

**Integration:** Per-attempt backoff/cancellation allocates the same single caller budget; preserve repeat-safety and final error behavior.

1. Start from total caller deadline, then assign per-attempt budget with capped backoff and cancellation.
2. Retry only documented transient classes when the operation is safe to repeat; respect server guidance if present.
3. Make the last error visible and write traces for deadline, retry success and disabled retry.

### Example 1
Prompt: Read times out under a user deadline
Expected: Use bounded retries within remaining time.

### Example 2
Prompt: A create request has no idempotency guarantee
Expected: Do not automatically retry after an ambiguous outcome.
