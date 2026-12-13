# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## configuration-example-sync

**Route:** Use when keeping template and default configuration examples aligned with an implementation.

**Integration:** Examples are a static comparator input against parser defaults, required and deprecated keys; preserve synthetic placeholder rule.

1. Map documented keys to parser definitions and classify default, required, deprecated and example-only values.
2. Use fictional placeholders, not copied live configs; distinguish file literals from rendered templates.
3. Return mismatches and an update approach with explicit ownership of source defaults.

### Example 1
Prompt: Docs claim timeout 30 but code defaults to 10
Expected: Show the conflict and update from the owning definition.

### Example 2
Prompt: Example includes an unused option
Expected: Remove or explain compatibility before shipping.

## configuration-precedence-map

**Route:** Use when explaining why sanitized configuration sources disagree about effective behavior.

**Integration:** The same intended vs effective comparison needs declared winners and absence/empty/null before drift classification.

1. List sources, scope and declared precedence, including empty versus missing values.
2. Compute each named key in order and cite the winning override or unresolved rule.
3. Request only redacted metadata to confirm unknowns; never ask for tokens or full private environment files.

### Example 1
Prompt: Flag overrides a file value
Expected: Show the final value and source order.

### Example 2
Prompt: Blank locale defeats fallback
Expected: Distinguish explicit empty from unset and mark upstream fix.
