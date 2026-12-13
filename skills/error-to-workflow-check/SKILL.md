---
name: error-to-workflow-check
description: Use when a verified assistant mistake or near miss should become a compact reusable guardrail rather than a broad new rule.
---

Separate the observed failure from the proposed cause. Write the chain **input condition → mistaken choice → observable failure → cheapest deciding signal**. Remove identifying details; use a synthetic example preserving the mechanism.

Put one conditional check where it can prevent the mistake. Test it on both a recurrence and a neighboring honest case that should not be blocked. Distinguish expected behavior from a verified run. Narrow the safeguard if it blocks safe cases or misses the failure.

Deliver the suggested check, examples, and where to apply it. Never automatically modify user memory, live prompts, installed skills, or model behavior.
