---
name: handoff-checkpointer
description: Use when pausing, transferring, or resuming work where stale state or a repeated action could have side effects.
---

Make the handoff executable, not chronological. Use five fields: **Goal and authority**, **Verified state**, **Open decision or blocker**, **Next safe action**, **Stop condition**. Record stable artifact identifiers and timestamps, not secrets, full transcripts, or guesses.

Classify consequential steps as **verified**, **attempted but unverified**, or **not started**. A submitted request is not the same as a finished action. For an attempted write, record a receipt or locator, a read-only verification, and the exact condition under which retry is safe. If the result cannot be established, mark it unresolved before deciding on a retry.

On resume, read the checkpoint once, verify the smallest potentially stale piece, then take the next safe action. Keep superseded theories out unless they explain why a retry would be unsafe.

Give explicit authority for the next worker's action, not just a task title. Use direct destination evidence for consequential steps; if a receipt only shows submission, preserve the unknown result and avoid automatic replay. See the [field guide](references/field-guide.md) for branch rules and the [worked examples](examples.md) for checks.
