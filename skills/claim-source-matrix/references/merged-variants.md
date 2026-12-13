# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## evidence-caption-writer

**Route:** Use when captioning documentary figures or screenshots that could be overinterpreted.

**Integration:** Image caption is a presentation mode for claim adjudication; preserve crop/scale/filter/simulation disclosures and stated-versus-inferred split.

1. State what the reader sees, when and how it was collected, then separate any explanation as inference.
2. Name relevant crop, scale, filtering or simulated conditions without repeating background prose.
3. Keep citations or source IDs near the claim and avoid implying an unshown comparison.

### Example 1
Prompt: Caption an app screenshot from a simulator
Expected: Label simulated device context.

### Example 2
Prompt: Caption two cropped chart windows
Expected: Name the selected ranges and avoid asserting trend outside them.

## support-reply-factcheck

**Route:** Use when checking a draft support reply against a supplied ticket, incident note, and approved policy before a person sends it.

**Integration:** Ticket/policy claim adjudication duplicates core matrix; retain promise-versus-estimate and expiry checks plus do-not-send and customer-facing disclosure filters.

List every claim, date, promise, and requested action. Match each to a source locator. Flag stale, conflicting, unsupported or unnecessarily private information. Treat estimated dates as estimates, not guarantees.

Return corrected customer-facing wording and a separate uncertainty note. Keep internal details out unless they serve the customer and are safe to share. Never send the reply.

### Refund submitted
Prompt: “Only submission Tuesday is documented, but the draft promises Friday arrival.”
Expected: State the verified submission and remove the unsupported arrival promise.

### Incident cause
Prompt: “The fictional incident has a workaround but root cause is unknown.”
Expected: Explain the workaround and the known impact without inventing a cause.
