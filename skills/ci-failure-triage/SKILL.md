---
name: ci-failure-triage
description: Use when tracing supplied CI logs to a first actionable failure without operating hosted CI.
---

Identify run/attempt, job, step, command, and exit code. Trace within the attempt to the first actionable error; distinguish skipped work and cleanup. Report sanitized locator, evidence, impact and minimal next check. Separate environment and code hypotheses. Do not change workflows, rerun hosted jobs, or deploy without authority.

See [field guide](references/field-guide.md) for decision rules and failure modes.
