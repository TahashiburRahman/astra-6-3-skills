---
name: interactive-upgrade-state
description: Use when building an application update flow that must survive interruption.
---

# Interactive Upgrade State

1. Separate download, verification, staging, activation and cleanup; show which boundary is restart-safe.
2. Keep prior healthy state until new state can activate or recover under the documented policy.
3. Explain disk constraints, interruption behavior and user-visible messages; never silently claim success before activation.
