---
name: request-deadline-budget
description: Use when a request orchestrates work across multiple software dependencies.
---

# Request Deadline Budget

1. Trace sequential versus parallel work and reserve response and cleanup time.
2. Pass remaining deadline rather than restarting a full timeout at each hop.
3. Define aggregate cancellation behavior and decide whether partial output is allowed.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `client-retry-budget`.
