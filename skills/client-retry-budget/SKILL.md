---
name: client-retry-budget
description: Use when implementing retries for a normal application client dependency.
---

# Client Retry Budget

1. Start from total caller deadline, then assign per-attempt budget with capped backoff and cancellation.
2. Retry only documented transient classes when the operation is safe to repeat; respect server guidance if present.
3. Make the last error visible and write traces for deadline, retry success and disabled retry.
