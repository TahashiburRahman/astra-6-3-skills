---
name: cache-invalidation-map
description: Use when derived application values become stale after mutations.
---

# Cache Invalidation Map

1. Map keys to canonical source fields and durable mutation events.
2. State acceptable staleness and behavior if cache deletion fails.
3. Plan one relevant and one irrelevant mutation case per key family.
