---
name: service-dependency-degradation
description: Use when planning what an application should do when an optional dependency fails.
---

# Service Dependency Degradation

1. Classify each call as essential, optional or safe to defer for the user task.
2. Choose fallback output, status label and recovery rule without presenting stale data as fresh.
3. Specify failure cases distinguishing slow service, unavailable service and malformed output.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `runtime-capability-negotiation`.
