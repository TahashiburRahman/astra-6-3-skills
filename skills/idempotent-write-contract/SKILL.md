---
name: idempotent-write-contract
description: Use when designing retry behavior for an application write endpoint.
---

# Idempotent Write Contract

1. Define key scope, retention and normalized request identity; same key with changed input is not a retry.
2. Keep final response and operation outcome durably related to the write, and state pending behavior under concurrency.
3. Write examples for duplicate in flight, retry after success, and stale key without relying on client timing.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `transaction-retry-contract`.
