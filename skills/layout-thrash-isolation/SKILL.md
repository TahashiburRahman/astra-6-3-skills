---
name: layout-thrash-isolation
description: Use when interaction stutters due to repeated DOM measurements and writes.
---

# Layout Thrash Isolation

1. Use a supplied trace or plan one interaction under controlled conditions.
2. Isolate repeated invalidation; batch reads before writes or simplify visual-only updates.
3. Plan matching before and after measurements with correctness checks for geometry.
