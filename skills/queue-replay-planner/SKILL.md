---
name: queue-replay-planner
description: Use when preparing a controlled replay of failed authorized background jobs.
---

# Queue Replay Planner

1. Group failures by stage and preserve job IDs, dependencies and observed completed effects.
2. Record deduplication key and evidence needed before replaying each group; hold uncertain external effects.
3. Return a dry-run order with stop conditions and manual review gates; do not replay by default.
