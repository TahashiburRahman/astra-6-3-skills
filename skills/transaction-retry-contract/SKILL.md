---
name: transaction-retry-contract
description: Use when database contention can restart a unit of work.
---

# Transaction Retry Contract

1. Map transaction scope and application effects beyond the database.
2. Classify documented retryable failures and require bounded retries around the whole unit.
3. Specify assertions for committed state and effects after one aborted attempt.
