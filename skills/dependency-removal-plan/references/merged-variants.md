# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## feature-flag-retirement

**Route:** Use when a temporary rollout feature flag outlives its purpose.

**Integration:** A flag is a staged consumer dependency; retain old reader, config cleanup and permanent-behavior constraints.

1. Identify permanent behavior and stale clients using the flag or its fallback.
2. Separate code reader removal from configuration cleanup so neither is removed prematurely.
3. Plan compatibility checks and revert criteria before proposing cleanup.

### Example 1
Prompt: Old clients still read the flag
Expected: Preserve compatible default until retired.

### Example 2
Prompt: Both branches are identical
Expected: Remove branch in code before cleaning flag record.
