---
name: cache-freshness-contract
description: Use when stale data or cache layers need an explicit freshness and invalidation policy.
---

# Cache Freshness Contract

1. Map each layer's age and revalidation behavior including error fallbacks.
2. Determine whether stale windows compound and mark unverified assumptions.
3. Specify read-after-write exceptions and limits for outage fallback.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `cache-invalidation-map`.
