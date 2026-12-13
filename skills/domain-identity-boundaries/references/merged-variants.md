# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## immutable-value-normalizer

**Route:** Use when handling application values that need a canonical form for comparison.

**Integration:** Normalization and equality fixtures decide durable identity; retain original display, collision and rule-version policy.

1. List examples that should compare equal and examples that must remain distinct before selecting rules.
2. Normalize only within the domain, preserve originals for display, and version rules if they affect persistent identity.
3. Handle collisions explicitly and define behavior for unsupported characters or unknown units.

### Example 1
Prompt: SKU casing is vendor-significant
Expected: Do not lower-case blindly.

### Example 2
Prompt: Tags ignore surrounding spaces by design
Expected: Normalize for matching while preserving chosen display label.
