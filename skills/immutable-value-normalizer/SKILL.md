---
name: immutable-value-normalizer
description: Use when handling application values that need a canonical form for comparison.
---

# Immutable Value Normalizer

1. List examples that should compare equal and examples that must remain distinct before selecting rules.
2. Normalize only within the domain, preserve originals for display, and version rules if they affect persistent identity.
3. Handle collisions explicitly and define behavior for unsupported characters or unknown units.
