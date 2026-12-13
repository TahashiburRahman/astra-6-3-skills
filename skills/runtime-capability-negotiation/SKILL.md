---
name: runtime-capability-negotiation
description: Use when supporting optional platform features across different software environments.
---

# Runtime Capability Negotiation

1. Model required versus optional capabilities and detect the feature rather than assuming OS or version implies support.
2. Separate unavailable, denied and temporarily failed states with distinct fallback behavior.
3. Return a capability matrix and examples with no false claims about supported devices.
