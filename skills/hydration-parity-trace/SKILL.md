---
name: hydration-parity-trace
description: Use when server output and the first client render disagree.
---

# Hydration Parity Trace

1. Compare server HTML with first client values in the smallest affected subtree.
2. Isolate client-only reads, time, randomness and invalid markup.
3. Make initial output deterministic, then plan hard reload and client navigation checks.
