# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## migration-lock-budget

**Route:** Use when reviewing a proposed database schema change with limited downtime.

**Integration:** Add a separate engine-specific lock and phased backfill gate to rehearsal; don't conflate sandbox timing and production evidence.

1. Identify engine and version, operation type, and documented or measured lock assumptions; label missing evidence.
2. Separate metadata changes, index work and backfill phases; define traffic impact and a stop threshold for each.
3. Return a staging and rollback plan, not an execution command or a zero-downtime guarantee.

### Example 1
Prompt: Add a new nullable column then populate historical values
Expected: Separate schema change and bounded backfill.

### Example 2
Prompt: Daytime index rebuild has unknown lock duration
Expected: Flag for staging measurement and defer until a window is approved.
