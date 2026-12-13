---
name: minimum-diff-proof
description: Use when implementing a behavior change while preserving neighboring behavior and avoiding unrelated cleanup.
---

# Minimum Diff Proof

1. State one expected behavior change and a neighboring behavior that must not change; locate the existing seam. Prefer reuse, but do not remove validation or guardrails for a smaller diff.
2. Implement the narrowest complete change. Record why each changed file is needed; leave unrelated rewriting, new abstractions and cleanup out.
3. Check the requested behavior and the neighbor at the right entry point if permitted. Show evidence or say what remains unverified. Judge by correctness and blast radius, not line count.
