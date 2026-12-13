---
name: trace-gap-locator
description: Use when a supplied distributed trace loses continuity across a handoff.
---

# Trace Gap Locator

1. Order supplied spans by parent relation and note their sampling and completeness limits.
2. Compare observed parent links with expected service handoffs.
3. Separate missing propagation from inaccessible or sampled data and request the smallest extra evidence.
