# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## handoff-dependency-cards

**Route:** Use when coordinating cross-discipline design inputs that mature at different times.

**Integration:** Input maturity/assumption gating and downstream recheck are a discipline-specific dependency map, not a worker checkpoint.

1. Record consumer, required input, maturity and dependency reason.
2. Split hard blockers from assumptions suitable for concept-only work.
3. Give each card an upstream change trigger and a downstream recheck list.

### Example 1
Prompt: Landscape concept awaits a fence line
Expected: Allow zones but hold edge details.

### Example 2
Prompt: Entrance shifts
Expected: Flag circulation diagrams, deliveries and wayfinding.
