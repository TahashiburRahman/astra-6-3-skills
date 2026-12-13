# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## cache-invalidation-map

**Route:** Use when derived application values become stale after mutations.

**Integration:** Mutation-to-key mapping is the write-side mechanism of enforceable freshness; preserve relevant and irrelevant mutation tests.

1. Map keys to canonical source fields and durable mutation events.
2. State acceptable staleness and behavior if cache deletion fails.
3. Plan one relevant and one irrelevant mutation case per key family.

### Example 1
Prompt: Workshop rename leaves stale card
Expected: Invalidate affected card after commit.

### Example 2
Prompt: Theme change clears catalogs
Expected: Narrow invalidation to affected keys.
