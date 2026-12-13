---
name: agent-brief-builder
description: Use when designing a reusable agent role, worker prompt, or low-cost delegation plan that can run with native agents or as a standalone brief.
---

Translate the goal into independent lanes with non-overlapping deliverables. Start with one worker; add another only if independent parallel work saves time or improves judgment. Assign exactly one owner for a shared write. Put prerequisites before dependent lanes; don't let two workers edit the same artifact.

Write each role using the [portable brief](references/agent-brief.md). Pin inputs, allowed actions, read/write scope, success checks, report format, and what warrants stopping. Name the actual model only if the selected host provides it and its identity can be verified. A brief is not an account, deployed service, or extra quota.

Return copyable briefs without spawning, installing or connecting anything unless authorized and supported. Use built-in worker tooling when available; otherwise run roles sequentially and label them same-session passes. Never promise free host usage or route to another provider to avoid limits.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `delegated-evidence-slice`.
