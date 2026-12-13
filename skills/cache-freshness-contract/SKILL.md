---
name: cache-freshness-contract
description: Use when several cache layers compound application staleness.
---

# Cache Freshness Contract

1. Map each layer's age and revalidation behavior including error fallbacks.
2. Determine whether stale windows compound and mark unverified assumptions.
3. Specify read-after-write exceptions and limits for outage fallback.
